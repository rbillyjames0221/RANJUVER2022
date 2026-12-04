# RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp — part 6

[Back to file index](GLCharactorReq.cpp.md)

- [L4236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4236) **call_expression** `SkillReaction ( sTID, DXKEY_UP, false, bMove, vMoveTo )`
- [L4240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4240) **if_statement** `if ( bMove )`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4242) **binary_expression** `vMoveTo+D3DXVECTOR3(0,+5,0)`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4242) **binary_expression** `vMoveTo+D3DXVECTOR3(0,-5,0)`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4242) **call_expression** `ActionMoveTo ( 0.0f, vMoveTo+D3DXVECTOR3(0,+5,0), vMoveTo+D3DXVECTOR3(0,-5,0), FALSE, TRUE )`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4242) **call_expression** `D3DXVECTOR3(0,+5,0)`
- [L4242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4242) **call_expression** `D3DXVECTOR3(0,-5,0)`


### GLCharacter::ReqQuestStart — [L4246–4307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4246-L4307)

`HRESULT GLCharacter::ReqQuestStart ( DWORD dwNpcID, DWORD dwTalkID, DWORD dwQUESTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4250) **call_expression** `GLQuestMan::GetInstance()`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4250) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4250) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4251) **if_statement** `if ( !pQUEST )`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4251) **unary_expression** `!pQUEST`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4253) **call_expression** `CInnerInterface::GetInstance()`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4253) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4253) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4254) **return_statement** `return S_FALSE;`
- [L4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4258) **call_expression** `m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4258) **init_declarator** `* pQUEST_PROG = m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4259) **if_statement** `if ( pQUEST_PROG )`
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4261) **call_expression** `CInnerInterface::GetInstance()`
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4261) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4261) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4262) **return_statement** `return S_FALSE;`
- [L4266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4266) **call_expression** `m_cQuestPlay.FindEnd ( dwQUESTID )`
- [L4266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4266) **init_declarator** `* pQUEST_END = m_cQuestPlay.FindEnd ( dwQUESTID )`
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4267) **if_statement** `if ( pQUEST_END )`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4269) **if_statement** `if ( !pQUEST_END->m_bCOMPLETE )`
- [L4269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4269) **unary_expression** `!pQUEST_END->m_bCOMPLETE`
- [L4272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4272) **call_expression** `pQUEST->IsAGAIN()`
- [L4272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4272) **if_statement** `if ( !pQUEST->IsAGAIN() )`
- [L4272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4272) **unary_expression** `!pQUEST->IsAGAIN()`
- [L4274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4274) **call_expression** `CInnerInterface::GetInstance()`
- [L4274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4274) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4274) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4275) **return_statement** `return S_FALSE;`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4281) **call_expression** `pQUEST->IsREPEAT()`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4281) **if_statement** `if ( !pQUEST->IsREPEAT() )`
- [L4281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4281) **unary_expression** `!pQUEST->IsREPEAT()`
- [L4283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4283) **call_expression** `CInnerInterface::GetInstance()`
- [L4283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4283) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4283) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4284) **return_statement** `return S_FALSE;`
- [L4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4289) **binary_expression** `m_lnMoney < pQUEST->m_dwBeginMoney`
- [L4289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4289) **if_statement** `if ( m_lnMoney < pQUEST->m_dwBeginMoney )`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4291) **call_expression** `CInnerInterface::GetInstance()`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4291) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4291) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4292) **return_statement** `return S_FALSE;`
- [L4300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4300) **assignment_expression** `NetMsg.dwNpcID = dwNpcID`
- [L4301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4301) **assignment_expression** `NetMsg.dwTalkID = dwTalkID`
- [L4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4302) **assignment_expression** `NetMsg.dwQuestID = dwQUESTID`
- [L4304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4304) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4306) **return_statement** `return S_OK;`


### GLCharacter::ReqQuestStepNpcTalk — [L4309–4338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4309-L4338)

`HRESULT GLCharacter::ReqQuestStepNpcTalk ( DWORD dwNpcID, DWORD dwTalkID, DWORD dwQUESTID, DWORD dwQUESTSTEP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4313) **call_expression** `GLQuestMan::GetInstance()`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4313) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4313) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4314) **if_statement** `if ( !pQUEST )`
- [L4314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4314) **unary_expression** `!pQUEST`
- [L4316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4316) **call_expression** `CInnerInterface::GetInstance()`
- [L4316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4316) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4316) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4317) **return_statement** `return S_FALSE;`
- [L4321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4321) **call_expression** `m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4321) **init_declarator** `* pQUEST_PROG = m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4322) **if_statement** `if ( !pQUEST_PROG )`
- [L4322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4322) **unary_expression** `!pQUEST_PROG`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4324) **call_expression** `CInnerInterface::GetInstance()`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4324) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4324) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4325) **return_statement** `return S_FALSE;`
- [L4331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4331) **assignment_expression** `NetMsg.dwNpcID = dwNpcID`
- [L4332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4332) **assignment_expression** `NetMsg.dwTalkID = dwTalkID`
- [L4333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4333) **assignment_expression** `NetMsg.dwQUESTID = dwQUESTID`
- [L4335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4335) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4337) **return_statement** `return S_OK;`


### GLCharacter::ReqQuestGiveUp — [L4340–4361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4340-L4361)

`HRESULT GLCharacter::ReqQuestGiveUp ( DWORD dwQUESTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4344) **call_expression** `GLQuestMan::GetInstance()`
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4344) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4344) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4345) **if_statement** `if ( !pQUEST )`
- [L4345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4345) **return_statement** `return S_FALSE;`
- [L4345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4345) **unary_expression** `!pQUEST`
- [L4348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4348) **call_expression** `m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4348) **init_declarator** `* pQUEST_PROG = m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4349) **if_statement** `if ( !pQUEST_PROG )`
- [L4349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4349) **return_statement** `return S_FALSE;`
- [L4349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4349) **unary_expression** `!pQUEST_PROG`
- [L4351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4351) **call_expression** `pQUEST->IsGIVEUP()`
- [L4351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4351) **if_statement** `if ( !pQUEST->IsGIVEUP() )`
- [L4351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4351) **return_statement** `return S_FALSE;`
- [L4351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4351) **unary_expression** `!pQUEST->IsGIVEUP()`
- [L4356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4356) **assignment_expression** `NetMsg.dwQUESTID = dwQUESTID`
- [L4358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4358) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4360) **return_statement** `return S_OK;`


### GLCharacter::ReqQuestREADINGReset — [L4363–4385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4363-L4385)

`HRESULT GLCharacter::ReqQuestREADINGReset ( DWORD dwQUESTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4367) **call_expression** `GLQuestMan::GetInstance()`
- [L4367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4367) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4367) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4368) **if_statement** `if ( !pQUEST )`
- [L4368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4368) **return_statement** `return S_FALSE;`
- [L4368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4368) **unary_expression** `!pQUEST`
- [L4371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4371) **call_expression** `m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4371) **init_declarator** `* pQUEST_PROG = m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4372) **if_statement** `if ( !pQUEST_PROG )`
- [L4372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4372) **return_statement** `return S_FALSE;`
- [L4372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4372) **unary_expression** `!pQUEST_PROG`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4374) **call_expression** `pQUEST_PROG->IsReqREADING()`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4374) **if_statement** `if ( !pQUEST_PROG->IsReqREADING() )`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4374) **return_statement** `return S_FALSE;`
- [L4374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4374) **unary_expression** `!pQUEST_PROG->IsReqREADING()`
- [L4375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4375) **call_expression** `pQUEST_PROG->ResetReqREADING ()`
- [L4380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4380) **assignment_expression** `NetMsg.dwQID = dwQUESTID`
- [L4382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4382) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4384) **return_statement** `return S_OK;`


### GLCharacter::ReqQuestComplete — [L4387–4408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4387-L4408)

`HRESULT GLCharacter::ReqQuestComplete ( DWORD dwQUESTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4391) **call_expression** `GLQuestMan::GetInstance()`
- [L4391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4391) **call_expression** `GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4391) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find ( dwQUESTID )`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4392) **if_statement** `if ( !pQUEST )`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4392) **return_statement** `return S_FALSE;`
- [L4392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4392) **unary_expression** `!pQUEST`
- [L4395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4395) **call_expression** `m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4395) **init_declarator** `* pQUEST_PROG = m_cQuestPlay.FindProc ( dwQUESTID )`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4396) **if_statement** `if ( !pQUEST_PROG )`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4396) **return_statement** `return S_FALSE;`
- [L4396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4396) **unary_expression** `!pQUEST_PROG`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4398) **call_expression** `pQUEST_PROG->CheckCOMPLETE()`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4398) **if_statement** `if ( !pQUEST_PROG->CheckCOMPLETE() )`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4398) **return_statement** `return S_FALSE;`
- [L4398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4398) **unary_expression** `!pQUEST_PROG->CheckCOMPLETE()`
- [L4403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4403) **assignment_expression** `NetMsg.dwQID = dwQUESTID`
- [L4405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4405) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4407) **return_statement** `return S_OK;`


### GLCharacter::ReqBusStation — [L4410–4594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4410-L4594)

`HRESULT GLCharacter::ReqBusStation ( DWORD dwNpcID, DWORD dwSTATION )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4412) **call_expression** `GLGaeaClient::GetInstance()`
- [L4412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4412) **call_expression** `GLGaeaClient::GetInstance().GetActiveMap ()`
- [L4412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4412) **init_declarator** `pLandMan = GLGaeaClient::GetInstance().GetActiveMap ()`
- [L4413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4413) **call_expression** `pLandMan->GetCrow ( dwNpcID )`
- [L4413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4413) **init_declarator** `pCrow = pLandMan->GetCrow ( dwNpcID )`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4415) **if_statement** `if ( !pCrow )`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4415) **return_statement** `return S_OK;`
- [L4415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4415) **unary_expression** `!pCrow`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4416) **binary_expression** `pCrow->GETCROW() != CROW_NPC`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4416) **call_expression** `pCrow->GETCROW()`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4416) **if_statement** `if ( pCrow->GETCROW() != CROW_NPC )`
- [L4416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4416) **return_statement** `return S_OK;`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4420) **call_expression** `GLBusStation::GetInstance()`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4420) **call_expression** `GLBusStation::GetInstance().GetStation ( dwSTATION )`
- [L4420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4420) **init_declarator** `* pSTATION = GLBusStation::GetInstance().GetStation ( dwSTATION )`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4421) **if_statement** `if ( !pSTATION )`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4421) **return_statement** `return S_OK;`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4421) **unary_expression** `!pSTATION`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4423) **call_expression** `GLGaeaClient::GetInstance()`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4423) **call_expression** `GLGaeaClient::GetInstance().FindMapNode(SNATIVEID(pSTATION->dwMAPID))`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4423) **call_expression** `SNATIVEID(pSTATION->dwMAPID)`
- [L4423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4423) **init_declarator** `*pNODE = GLGaeaClient::GetInstance().FindMapNode(SNATIVEID(pSTATION->dwMAPID))`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4424) **if_statement** `if ( !pNODE )`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4424) **return_statement** `return S_OK;`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4424) **unary_expression** `!pNODE`
- [L4438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4438) **call_expression** `cLevelFile.LoadFile ( pNODE->strFile.c_str(), TRUE, NULL )`
- [L4438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4438) **call_expression** `pNODE->strFile.c_str()`
- [L4438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4438) **init_declarator** `bOk = cLevelFile.LoadFile ( pNODE->strFile.c_str(), TRUE, NULL )`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4439) **if_statement** `if ( !bOk )`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4439) **return_statement** `return S_OK;`
- [L4439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4439) **unary_expression** `!bOk`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4441) **call_expression** `cLevelFile.GetLevelRequire ()`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4441) **init_declarator** `* pRequire = cLevelFile.GetLevelRequire ()`
- [L4442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4442) **assignment_expression** `emReqFail = pRequire->ISCOMPLETE ( this )`
- [L4442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4442) **call_expression** `pRequire->ISCOMPLETE ( this )`
- [L4443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4443) **binary_expression** `emReqFail != EMREQUIRE_COMPLETE`
- [L4443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4443) **if_statement** `if ( emReqFail != EMREQUIRE_COMPLETE )`
- [L4445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4445) **call_expression** `CInnerInterface::GetInstance()`
- [L4445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4445) **init_declarator** `&cINTERFACE = CInnerInterface::GetInstance()`
- [L4446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4446) **switch_statement** `switch ( emReqFail )`
- [L4448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4448) **case_statement** `case EMREQUIRE_LEVEL`
- [L4450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4450) **binary_expression** `pRequire->m_signLevel == EMSIGN_FROMTO`
- [L4450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4450) **if_statement** `if( pRequire->m_signLevel == EMSIGN_FROMTO )`
- [L4452–4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4452-L4455) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_wLevel, pRequire->m_wLevel2 )`
- [L4453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4453) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4457) **call_expression** `COMMENT::CDT_SIGN_ID[pRequire->m_signLevel].c_str()`
- [L4457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4457) **call_expression** `ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLevel].c_str())`
- [L4457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4457) **init_declarator** `strSIGN = ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLevel].c_str())`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4459) **binary_expression** `RANPARAM::emSERVICE_TYPE == EMSERVICE_THAILAND`
- [L4459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4459) **if_statement** `if( RANPARAM::emSERVICE_TYPE == EMSERVICE_THAILAND )`
- [L4461–4464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4461-L4464) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), strSIGN.c_str(), pRequire->m_wLevel )`
- [L4462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4462) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4463) **call_expression** `strSIGN.c_str()`
- [L4468–4471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4468-L4471) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_wLevel, strSIGN.c_str() )`
- [L4469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4469) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4471) **call_expression** `strSIGN.c_str()`
- [L4475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4475) **break_statement** `break;`
- [L4477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4477) **case_statement** `case EMREQUIRE_ITEM`
- [L4479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4479) **call_expression** `GLItemMan::GetInstance()`
- [L4479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4479) **call_expression** `GLItemMan::GetInstance().GetItem ( pRequire->m_sItemID )`
- [L4479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4479) **init_declarator** `*pItem = GLItemMan::GetInstance().GetItem ( pRequire->m_sItemID )`
- [L4480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4480) **if_statement** `if ( pItem )`
- [L4482–4487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4482-L4487) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pItem->GetName() )`
- [L4485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4485) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4486) **call_expression** `pItem->GetName()`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4490) **break_statement** `break;`
- [L4492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4492) **case_statement** `case EMREQUIRE_SKILL`
- [L4494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4494) **call_expression** `GLSkillMan::GetInstance()`
- [L4494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4494) **call_expression** `GLSkillMan::GetInstance().GetData ( pRequire->m_sSkillID )`
- [L4494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4494) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( pRequire->m_sSkillID )`
- [L4495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4495) **if_statement** `if ( pSkill )`
- [L4497–4502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4497-L4502) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pSkill->GetName() )`
- [L4500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4500) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4501) **call_expression** `pSkill->GetName()`
- [L4505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4505) **break_statement** `break;`
- [L4507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4507) **case_statement** `case EMREQUIRE_LIVING`
- [L4509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4509) **call_expression** `COMMENT::CDT_SIGN_ID[pRequire->m_signLiving].c_str()`
- [L4509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4509) **call_expression** `ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLiving].c_str())`
- [L4509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4509) **init_declarator** `strSIGN = ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLiving].c_str())`
- [L4510–4516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4510-L4516) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_nLiving, strSIGN.c_str() )`
- [L4513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4513) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4515) **call_expression** `strSIGN.c_str()`
- [L4518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4518) **break_statement** `break;`
- [L4520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4520) **case_statement** `case EMREQUIRE_BRIGHT`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4522) **call_expression** `COMMENT::CDT_SIGN_ID[pRequire->m_signBright].c_str()`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4522) **call_expression** `ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signBright].c_str())`
- [L4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4522) **init_declarator** `strSIGN = ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signBright].c_str())`
- [L4523–4529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4523-L4529) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_nBright, strSIGN.c_str() )`
- [L4526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4526) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4528) **call_expression** `strSIGN.c_str()`
- [L4531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4531) **break_statement** `break;`
- [L4533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4533) **case_statement** `case EMREQUIRE_QUEST_COM`
- [L4535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4535) **init_declarator** `strQUEST = "<string>"`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4536) **call_expression** `GLQuestMan::GetInstance()`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4536) **call_expression** `GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4536) **init_declarator** `*pQUEST = GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4537) **assignment_expression** `strQUEST = pQUEST->GetTITLE()`
- [L4537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4537) **call_expression** `pQUEST->GetTITLE()`
- [L4537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4537) **if_statement** `if ( pQUEST )`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4539) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4539) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), strQUEST.GetString() )`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4539) **call_expression** `strQUEST.GetString()`
- [L4541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4541) **break_statement** `break;`
- [L4543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4543) **case_statement** `case EMREQUIRE_QUEST_ACT`
- [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4545) **init_declarator** `strQUEST = "<string>"`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4546) **call_expression** `GLQuestMan::GetInstance()`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4546) **call_expression** `GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4546) **init_declarator** `*pQUEST = GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4547) **assignment_expression** `strQUEST = pQUEST->GetTITLE()`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4547) **call_expression** `pQUEST->GetTITLE()`
- [L4547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4547) **if_statement** `if ( pQUEST )`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4549) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4549) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), strQUEST.GetString() )`
- [L4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4549) **call_expression** `strQUEST.GetString()`
- [L4551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4551) **break_statement** `break;`
- [L4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4554) **case_statement** `case EMREQUIRE_ACTIVITY_POINT`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4556) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4556) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_dwActivityPoint )`
- [L4557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4557) **break_statement** `break;`
- [L4560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4560) **case_statement** `case EMREQUIRE_CONTRIBUTION_POINT`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4562) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4562) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_dwContributionPoint )`
- [L4563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4563) **break_statement** `break;`
- [L4565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4565) **case_statement** `default`
- [L4566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4566) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4566) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4567) **break_statement** `break;`
- [L4572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4572) **binary_expression** `m_dwUserLvl < USER_GM3`
- [L4572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4572) **if_statement** `if ( m_dwUserLvl < USER_GM3 )`
- [L4572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4572) **return_statement** `return S_OK;`
- [L4577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4577) **call_expression** `m_cInventory.FindItem ( ITEM_TICKET )`
- [L4577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4577) **init_declarator** `* pITEM_TICKET = m_cInventory.FindItem ( ITEM_TICKET )`
- [L4578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4578) **if_statement** `if ( !pITEM_TICKET )`
- [L4578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4578) **unary_expression** `!pITEM_TICKET`
- [L4580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4580) **call_expression** `CInnerInterface::GetInstance()`
- [L4580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4580) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4580) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4581) **return_statement** `return S_OK;`
- [L4587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4587) **assignment_expression** `NetMsg.wPosX = pITEM_TICKET->wPosX`
- [L4588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4588) **assignment_expression** `NetMsg.wPosY = pITEM_TICKET->wPosY`
- [L4589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4589) **assignment_expression** `NetMsg.dwNPC_ID = dwNpcID`
- [L4590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4590) **assignment_expression** `NetMsg.dwSTATION_ID = dwSTATION`
- [L4591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4591) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4593) **return_statement** `return S_OK;`


### GLCharacter::ReqTaxiStation — [L4597–4803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4597-L4803)

`HRESULT GLCharacter::ReqTaxiStation ( WORD wPosX, WORD wPosY, int nSelectMap, int nSelectStop )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4601) **call_expression** `GLTaxiStation::GetInstance()`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4601) **call_expression** `GLTaxiStation::GetInstance().GetTaxiMap ( nSelectMap )`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4601) **init_declarator** `* pTaxiMap = GLTaxiStation::GetInstance().GetTaxiMap ( nSelectMap )`
- [L4602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4602) **if_statement** `if ( !pTaxiMap )`
- [L4602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4602) **unary_expression** `!pTaxiMap`
- [L4604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4604) **call_expression** `CInnerInterface::GetInstance()`
- [L4604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4604) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4604) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4605) **return_statement** `return S_OK;`
- [L4608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4608) **call_expression** `pTaxiMap->GetStation( nSelectStop )`
- [L4608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4608) **init_declarator** `* pStation = pTaxiMap->GetStation( nSelectStop )`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4609) **if_statement** `if ( !pStation )`
- [L4609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4609) **unary_expression** `!pStation`
- [L4611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4611) **call_expression** `CInnerInterface::GetInstance()`
- [L4611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4611) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4611) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4612) **return_statement** `return S_OK;`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4615) **call_expression** `GLGaeaClient::GetInstance()`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4615) **call_expression** `GLGaeaClient::GetInstance().FindMapNode(SNATIVEID(pStation->dwMAPID))`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4615) **call_expression** `SNATIVEID(pStation->dwMAPID)`
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4615) **init_declarator** `*pNODE = GLGaeaClient::GetInstance().FindMapNode(SNATIVEID(pStation->dwMAPID))`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4616) **if_statement** `if ( !pNODE )`
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4616) **unary_expression** `!pNODE`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4618) **call_expression** `CInnerInterface::GetInstance()`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4618) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4618) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4619) **return_statement** `return S_OK;`
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4623) **if_statement** `if ( pNODE->bBlockTaxi )`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4625) **call_expression** `CInnerInterface::GetInstance()`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4625) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4625) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4626) **return_statement** `return S_OK;`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4632) **call_expression** `cLevelFile.LoadFile ( pNODE->strFile.c_str(), TRUE, NULL )`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4632) **call_expression** `pNODE->strFile.c_str()`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4632) **init_declarator** `bOk = cLevelFile.LoadFile ( pNODE->strFile.c_str(), TRUE, NULL )`
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4633) **if_statement** `if ( !bOk )`
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4633) **return_statement** `return S_OK;`
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4633) **unary_expression** `!bOk`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4635) **call_expression** `cLevelFile.GetLevelRequire ()`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4635) **init_declarator** `* pRequire = cLevelFile.GetLevelRequire ()`
- [L4636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4636) **assignment_expression** `emReqFail = pRequire->ISCOMPLETE ( this )`
- [L4636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4636) **call_expression** `pRequire->ISCOMPLETE ( this )`
- [L4637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4637) **binary_expression** `emReqFail != EMREQUIRE_COMPLETE`
- [L4637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4637) **if_statement** `if ( emReqFail != EMREQUIRE_COMPLETE )`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4639) **call_expression** `CInnerInterface::GetInstance()`
- [L4639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4639) **init_declarator** `&cINTERFACE = CInnerInterface::GetInstance()`
- [L4640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4640) **switch_statement** `switch ( emReqFail )`
- [L4642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4642) **case_statement** `case EMREQUIRE_LEVEL`
- [L4644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4644) **binary_expression** `pRequire->m_signLevel == EMSIGN_FROMTO`
- [L4644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4644) **if_statement** `if( pRequire->m_signLevel == EMSIGN_FROMTO )`
- [L4646–4649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4646-L4649) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_wLevel, pRequire->m_wLevel2 )`
- [L4647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4647) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4651) **call_expression** `COMMENT::CDT_SIGN_ID[pRequire->m_signLevel].c_str()`
- [L4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4651) **call_expression** `ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLevel].c_str())`
- [L4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4651) **init_declarator** `strSIGN = ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLevel].c_str())`
- [L4653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4653) **binary_expression** `RANPARAM::emSERVICE_TYPE == EMSERVICE_THAILAND`
- [L4653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4653) **if_statement** `if( RANPARAM::emSERVICE_TYPE == EMSERVICE_THAILAND )`
- [L4655–4658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4655-L4658) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), strSIGN.c_str(), pRequire->m_wLevel )`
- [L4656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4656) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4657) **call_expression** `strSIGN.c_str()`
- [L4662–4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4662-L4665) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_wLevel, strSIGN.c_str() )`
- [L4663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4663) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4665) **call_expression** `strSIGN.c_str()`
- [L4669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4669) **break_statement** `break;`
- [L4671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4671) **case_statement** `case EMREQUIRE_ITEM`
- [L4673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4673) **call_expression** `GLItemMan::GetInstance()`
- [L4673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4673) **call_expression** `GLItemMan::GetInstance().GetItem ( pRequire->m_sItemID )`
- [L4673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4673) **init_declarator** `*pItem = GLItemMan::GetInstance().GetItem ( pRequire->m_sItemID )`
- [L4674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4674) **if_statement** `if ( pItem )`
- [L4676–4681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4676-L4681) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pItem->GetName() )`
- [L4679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4679) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4680) **call_expression** `pItem->GetName()`
- [L4684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4684) **break_statement** `break;`
- [L4686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4686) **case_statement** `case EMREQUIRE_SKILL`
- [L4688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4688) **call_expression** `GLSkillMan::GetInstance()`
- [L4688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4688) **call_expression** `GLSkillMan::GetInstance().GetData ( pRequire->m_sSkillID )`
- [L4688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4688) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( pRequire->m_sSkillID )`
- [L4689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4689) **if_statement** `if ( pSkill )`
- [L4691–4696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4691-L4696) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pSkill->GetName() )`
- [L4694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4694) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4695) **call_expression** `pSkill->GetName()`
- [L4699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4699) **break_statement** `break;`
- [L4701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4701) **case_statement** `case EMREQUIRE_LIVING`
- [L4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4703) **call_expression** `COMMENT::CDT_SIGN_ID[pRequire->m_signLiving].c_str()`
- [L4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4703) **call_expression** `ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLiving].c_str())`
- [L4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4703) **init_declarator** `strSIGN = ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signLiving].c_str())`
- [L4704–4710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4704-L4710) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_nLiving, strSIGN.c_str() )`
- [L4707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4707) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4709) **call_expression** `strSIGN.c_str()`
- [L4712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4712) **break_statement** `break;`
- [L4714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4714) **case_statement** `case EMREQUIRE_BRIGHT`
- [L4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4716) **call_expression** `COMMENT::CDT_SIGN_ID[pRequire->m_signBright].c_str()`
- [L4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4716) **call_expression** `ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signBright].c_str())`
- [L4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4716) **init_declarator** `strSIGN = ID2GAMEINTEXT(COMMENT::CDT_SIGN_ID[pRequire->m_signBright].c_str())`
- [L4717–4723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4717-L4723) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_nBright, strSIGN.c_str() )`
- [L4720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4720) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4722) **call_expression** `strSIGN.c_str()`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4725) **break_statement** `break;`
- [L4727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4727) **case_statement** `case EMREQUIRE_QUEST_COM`
- [L4729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4729) **init_declarator** `strQUEST = "<string>"`
- [L4730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4730) **call_expression** `GLQuestMan::GetInstance()`
- [L4730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4730) **call_expression** `GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4730) **init_declarator** `*pQUEST = GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4731) **assignment_expression** `strQUEST = pQUEST->GetTITLE()`
- [L4731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4731) **call_expression** `pQUEST->GetTITLE()`
- [L4731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4731) **if_statement** `if ( pQUEST )`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4733) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4733) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), strQUEST.GetString() )`
- [L4733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4733) **call_expression** `strQUEST.GetString()`
- [L4735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4735) **break_statement** `break;`
- [L4737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4737) **case_statement** `case EMREQUIRE_QUEST_ACT`
- [L4739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4739) **init_declarator** `strQUEST = "<string>"`
- [L4740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4740) **call_expression** `GLQuestMan::GetInstance()`
- [L4740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4740) **call_expression** `GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4740) **init_declarator** `*pQUEST = GLQuestMan::GetInstance().Find ( pRequire->m_sComQuestID.dwID )`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4741) **assignment_expression** `strQUEST = pQUEST->GetTITLE()`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4741) **call_expression** `pQUEST->GetTITLE()`
- [L4741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4741) **if_statement** `if ( pQUEST )`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4743) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4743) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), strQUEST.GetString() )`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4743) **call_expression** `strQUEST.GetString()`
- [L4745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4745) **break_statement** `break;`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4748) **case_statement** `case EMREQUIRE_ACTIVITY_POINT`
- [L4750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4750) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4750) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_dwActivityPoint )`
- [L4751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4751) **break_statement** `break;`
- [L4754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4754) **case_statement** `case EMREQUIRE_CONTRIBUTION_POINT`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4756) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4756) **call_expression** `cINTERFACE.PrintMsgTextDlg( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>"), pRequire->m_dwContributionPoint )`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4757) **break_statement** `break;`
- [L4759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4759) **case_statement** `default`
- [L4760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4760) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4760) **call_expression** `cINTERFACE.PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4761) **break_statement** `break;`
- [L4766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4766) **binary_expression** `m_dwUserLvl < USER_GM3`
- [L4766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4766) **if_statement** `if ( m_dwUserLvl < USER_GM3 )`
- [L4766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4766) **return_statement** `return S_OK;`
- [L4771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4771) **call_expression** `m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L4771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4771) **init_declarator** `* pInvenItem = m_cInventory.FindPosItem ( wPosX, wPosY )`
- [L4772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4772) **if_statement** `if ( !pInvenItem )`
- [L4772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4772) **return_statement** `return E_FAIL;`
- [L4772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4772) **unary_expression** `!pInvenItem`
- [L4774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4774) **assignment_expression** `wPosX = pInvenItem->wPosX`
- [L4775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4775) **assignment_expression** `wPosY = pInvenItem->wPosY`
- [L4777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4777) **call_expression** `GLItemMan::GetInstance()`
- [L4777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4777) **call_expression** `GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L4777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4777) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( pInvenItem->sItemCustom.sNativeID )`
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4778) **binary_expression** `!pItem \|\| pItem->sBasicOp.emItemType != ITEM_TAXI_CARD`
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4778) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_TAXI_CARD`
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4778) **if_statement** `if ( !pItem \|\| pItem->sBasicOp.emItemType != ITEM_TAXI_CARD )`
- [L4778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4778) **unary_expression** `!pItem`
- [L4780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4780) **call_expression** `CInnerInterface::GetInstance()`
- [L4780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4780) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4780) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4781) **return_statement** `return E_FAIL;`
- [L4784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4784) **call_expression** `GetCalcTaxiCharge( nSelectMap, nSelectStop )`
- [L4784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4784) **init_declarator** `lnCharge = GetCalcTaxiCharge( nSelectMap, nSelectStop )`
- [L4786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4786) **binary_expression** `m_lnMoney < lnCharge`
- [L4786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4786) **if_statement** `if ( m_lnMoney < lnCharge )`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4788) **call_expression** `CInnerInterface::GetInstance()`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4788) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4788) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4789) **return_statement** `return S_FALSE;`
- [L4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4795) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L4796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4796) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L4797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4797) **assignment_expression** `NetMsg.dwSelectMap = nSelectMap`
- [L4798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4798) **assignment_expression** `NetMsg.dwSelectStop = nSelectStop`
- [L4799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4799) **assignment_expression** `NetMsg.dwGaeaID = m_dwGaeaID`
- [L4800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4800) **call_expression** `NETSEND ( &NetMsg )`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4802) **return_statement** `return S_OK;`


### GLCharacter::ReqLoudSpeaker — [L4806–4851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4806-L4851)

`HRESULT GLCharacter::ReqLoudSpeaker ( const char* szChat, SITEMLINK* pItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4808) **init_declarator** `wPosX(0)`
- [L4808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4808) **init_declarator** `wPosY(0)`
- [L4810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4810) **binary_expression** `m_dwUserLvl < USER_GM3`
- [L4810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4810) **if_statement** `if ( m_dwUserLvl < USER_GM3 )`
- [L4812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4812) **call_expression** `m_cInventory.FindItem ( ITEM_LOUDSPEAKER )`
- [L4812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4812) **init_declarator** `* pINVENITEM = m_cInventory.FindItem ( ITEM_LOUDSPEAKER )`
- [L4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4813) **if_statement** `if ( !pINVENITEM )`
- [L4813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4813) **unary_expression** `!pINVENITEM`
- [L4816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4816) **call_expression** `CInnerInterface::GetInstance()`
- [L4816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4816) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4816) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4817) **return_statement** `return S_OK;`
- [L4820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4820) **call_expression** `m_sPMarket.IsOpen()`
- [L4820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4820) **if_statement** `if ( m_sPMarket.IsOpen() )`
- [L4822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4822) **call_expression** `m_cInventory.CountTurnItem( pINVENITEM->sItemCustom.sNativeID )`
- [L4822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4822) **init_declarator** `wTurn = m_cInventory.CountTurnItem( pINVENITEM->sItemCustom.sNativeID )`
- [L4823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4823) **call_expression** `m_sPMarket.GetItemTurnNum( pINVENITEM->sItemCustom.sNativeID )`
- [L4823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4823) **init_declarator** `wMarketTurn = m_sPMarket.GetItemTurnNum( pINVENITEM->sItemCustom.sNativeID )`
- [L4825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4825) **binary_expression** `wTurn <= wMarketTurn`
- [L4825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4825) **if_statement** `if ( wTurn <= wMarketTurn )`
- [L4828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4828) **call_expression** `CInnerInterface::GetInstance()`
- [L4828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4828) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::DISABLE, ID2GAMEINTEXT("<string>") )`
- [L4828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4828) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4829) **return_statement** `return S_OK;`
- [L4833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4833) **assignment_expression** `wPosX = pINVENITEM->wPosX`
- [L4834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4834) **assignment_expression** `wPosY = pINVENITEM->wPosY`
- [L4840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4840) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L4841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4841) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L4842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4842) **binary_expression** `CHAT_MSG_SIZE+1`
- [L4842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4842) **call_expression** `StringCchCopy ( NetMsg.szMSG, CHAT_MSG_SIZE+1, szChat )`
- [L4845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4845) **if_statement** `if ( pItemLink )`
- [L4846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4846) **assignment_expression** `NetMsg.sItemLink = *pItemLink`
- [L4848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4848) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4850) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketTitle — [L4853–4867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4853-L4867)

`HRESULT GLCharacter::ReqPMarketTitle ( const char* szTitle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4855) **call_expression** `m_sPMarket.IsOpen()`
- [L4855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4855) **if_statement** `if ( m_sPMarket.IsOpen() )`
- [L4855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4855) **return_statement** `return S_FALSE;`
- [L4858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4858) **call_expression** `m_sPMarket.DoMarketClose()`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4863) **binary_expression** `CHAT_MSG_SIZE+1`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4863) **call_expression** `StringCchCopy ( NetMsg.szPMarketTitle, CHAT_MSG_SIZE+1, szTitle )`
- [L4864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4864) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4866) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketRegItem — [L4869–4960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4869-L4960)

`HRESULT GLCharacter::ReqPMarketRegItem ( WORD wPosX, WORD wPosY, LONGLONG llMoney, DWORD dwNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4871) **call_expression** `m_sPMarket.IsOpen()`
- [L4871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4871) **if_statement** `if ( m_sPMarket.IsOpen() )`
- [L4871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4871) **return_statement** `return S_FALSE;`
- [L4873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4873) **call_expression** `m_cInventory.GetItem ( wPosX, wPosY )`
- [L4873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4873) **init_declarator** `*pINVENITEM = m_cInventory.GetItem ( wPosX, wPosY )`
- [L4874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4874) **if_statement** `if ( !pINVENITEM )`
- [L4874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4874) **return_statement** `return S_FALSE;`
- [L4874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4874) **unary_expression** `!pINVENITEM`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4877) **binary_expression** `m_sPMarket.GetItemNum() >= GLPrivateMarket::EMMAX_SALE_NUM`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4877) **call_expression** `m_sPMarket.GetItemNum()`
- [L4877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4877) **if_statement** `if ( m_sPMarket.GetItemNum() >= GLPrivateMarket::EMMAX_SALE_NUM )`
- [L4879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4879) **call_expression** `CInnerInterface::GetInstance()`
- [L4879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4879) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L4879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4879) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4880) **return_statement** `return S_FALSE;`
- [L4883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4883) **init_declarator** `nidITEM = pINVENITEM->sItemCustom.sNativeID`
- [L4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4885) **call_expression** `GLItemMan::GetInstance()`
- [L4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4885) **call_expression** `GLItemMan::GetInstance().GetItem ( nidITEM )`
- [L4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4885) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( nidITEM )`
- [L4886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4886) **if_statement** `if ( !pITEM )`
- [L4886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4886) **return_statement** `return S_FALSE;`
- [L4886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4886) **unary_expression** `!pITEM`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4890) **binary_expression** `!pITEM->sBasicOp.IsEXCHANGE() && pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4890) **binary_expression** `pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4890) **call_expression** `pITEM->sBasicOp.IsEXCHANGE()`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4890) **if_statement** `if ( !pITEM->sBasicOp.IsEXCHANGE() && pITEM->sBasicOp.emItemType != ITEM_WRAPPER_BOX )`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4890) **unary_expression** `!pITEM->sBasicOp.IsEXCHANGE()`
- [L4892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4892) **call_expression** `CInnerInterface::GetInstance()`
- [L4892–4893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4892-L4893) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L4893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4893) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4894) **return_statement** `return S_FALSE;`
- [L4898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4898) **binary_expression** `pITEM->sBasicOp.emItemType == ITEM_PET_CARD`
- [L4898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4898) **if_statement** `if ( pITEM->sBasicOp.emItemType == ITEM_PET_CARD )`
- [L4901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4901) **call_expression** `GLGaeaClient::GetInstance()`
- [L4901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4901) **call_expression** `GLGaeaClient::GetInstance().GetPetClient ()`
- [L4901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4901) **init_declarator** `* pMyPet = GLGaeaClient::GetInstance().GetPetClient ()`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4902) **binary_expression** `pINVENITEM->sItemCustom.dwPetID == pMyPet->m_dwPetID`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4902) **binary_expression** `pMyPet->IsVALID () && pINVENITEM->sItemCustom.dwPetID == pMyPet->m_dwPetID`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4902) **call_expression** `pMyPet->IsVALID ()`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4902) **if_statement** `if ( pMyPet->IsVALID () && pINVENITEM->sItemCustom.dwPetID == pMyPet->m_dwPetID )`
- [L4904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4904) **return_statement** `return E_FAIL;`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4908) **binary_expression** `pINVENITEM->sItemCustom.dwVehicleID != 0`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4908) **binary_expression** `pITEM->sBasicOp.emItemType == ITEM_VEHICLE`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4908) **binary_expression** `pITEM->sBasicOp.emItemType == ITEM_VEHICLE && pINVENITEM->sItemCustom.dwVehicleID != 0`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4908) **if_statement** `if ( pITEM->sBasicOp.emItemType == ITEM_VEHICLE && pINVENITEM->sItemCustom.dwVehicleID != 0 )`
- [L4910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4910) **return_statement** `return E_FAIL;`
- [L4914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4914) **call_expression** `SNATIVEID(wPosX,wPosY)`
- [L4914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4914) **call_expression** `m_sPMarket.IsRegInvenPos ( SNATIVEID(wPosX,wPosY) )`
- [L4914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4914) **init_declarator** `bREGPOS = m_sPMarket.IsRegInvenPos ( SNATIVEID(wPosX,wPosY) )`
- [L4915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4915) **if_statement** `if ( bREGPOS )`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4917) **call_expression** `CInnerInterface::GetInstance()`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4917) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L4917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4917) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4918) **return_statement** `return S_FALSE;`
- [L4922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4922) **call_expression** `pITEM->ISPILE()`
- [L4922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4922) **if_statement** `if ( pITEM->ISPILE() )`
- [L4924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4924) **call_expression** `m_sPMarket.IsRegItem ( nidITEM )`
- [L4924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4924) **init_declarator** `bREG = m_sPMarket.IsRegItem ( nidITEM )`
- [L4925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4925) **if_statement** `if ( bREG )`
- [L4927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4927) **call_expression** `CInnerInterface::GetInstance()`
- [L4927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4927) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L4927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4927) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4928) **return_statement** `return S_FALSE;`
- [L4932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4932) **call_expression** `m_cInventory.CountTurnItem ( nidITEM )`
- [L4932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4932) **init_declarator** `dwTURN = m_cInventory.CountTurnItem ( nidITEM )`
- [L4933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4933) **binary_expression** `dwNum >= dwTURN`
- [L4933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4933) **if_statement** `if ( dwNum >= dwTURN )`
- [L4935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4935) **assignment_expression** `dwNum = dwTURN`
- [L4939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4939) **call_expression** `pITEM->ISPILE()`
- [L4939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4939) **if_statement** `if ( !pITEM->ISPILE() )`
- [L4939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4939) **unary_expression** `!pITEM->ISPILE()`
- [L4941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4941) **assignment_expression** `dwNum = 1`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4945) **call_expression** `m_sPMarket.FindInsertPos ( nidITEM, sSALEPOS )`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4945) **init_declarator** `bPOS = m_sPMarket.FindInsertPos ( nidITEM, sSALEPOS )`
- [L4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4946) **if_statement** `if ( !bPOS )`
- [L4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4946) **unary_expression** `!bPOS`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4948) **call_expression** `CInnerInterface::GetInstance()`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4948) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4948) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4949) **return_statement** `return S_FALSE;`
- [L4953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4953) **assignment_expression** `NetMsg.wPosX = wPosX`
- [L4954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4954) **assignment_expression** `NetMsg.wPosY = wPosY`
- [L4955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4955) **assignment_expression** `NetMsg.llMoney = llMoney`
- [L4956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4956) **assignment_expression** `NetMsg.dwNum = dwNum`
- [L4957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4957) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4959) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketDisItem — [L4962–4975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4962-L4975)

`HRESULT GLCharacter::ReqPMarketDisItem ( WORD wPosX, WORD wPosY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4964) **call_expression** `m_sPMarket.IsOpen()`
- [L4964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4964) **if_statement** `if ( m_sPMarket.IsOpen() )`
- [L4964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4964) **return_statement** `return S_FALSE;`
- [L4967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4967) **call_expression** `m_sPMarket.GetItem ( sSALEPOS )`
- [L4967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4967) **init_declarator** `* pSALEITEM = m_sPMarket.GetItem ( sSALEPOS )`
- [L4968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4968) **if_statement** `if ( !pSALEITEM )`
- [L4968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4968) **return_statement** `return S_FALSE;`
- [L4968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4968) **unary_expression** `!pSALEITEM`
- [L4971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4971) **assignment_expression** `NetMsg.sSALEPOS = sSALEPOS`
- [L4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4972) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4974) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketOpen — [L4977–5001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4977-L5001)

`HRESULT GLCharacter::ReqPMarketOpen ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L4979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4979) **call_expression** `m_sPMarket.IsOpen()`
- [L4979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4979) **if_statement** `if ( m_sPMarket.IsOpen() )`
- [L4979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4979) **return_statement** `return S_FALSE;`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4982) **binary_expression** `m_sPMarket.GetItemNum() == 0`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4982) **call_expression** `m_sPMarket.GetItemNum()`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4982) **if_statement** `if ( m_sPMarket.GetItemNum() == 0 )`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4984) **call_expression** `CInnerInterface::GetInstance()`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4984) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4984) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L4985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4985) **return_statement** `return S_FALSE;`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4988) **binary_expression** `m_wPMPosX==USHRT_MAX`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4988) **if_statement** `if ( m_wPMPosX==USHRT_MAX )`
- [L4988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4988) **return_statement** `return S_FALSE;`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4989) **binary_expression** `m_wPMPosY==USHRT_MAX`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4989) **if_statement** `if ( m_wPMPosY==USHRT_MAX )`
- [L4989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4989) **return_statement** `return S_FALSE;`
- [L4993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4993) **assignment_expression** `NetMsg.wPosX = m_wPMPosX`
- [L4994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4994) **assignment_expression** `NetMsg.wPosY = m_wPMPosY`
- [L4995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4995) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L4997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4997) **assignment_expression** `m_wPMPosX = (USHRT_MAX)`
- [L4998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L4998) **assignment_expression** `m_wPMPosY = (USHRT_MAX)`
- [L5000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5000) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketClose — [L5003–5013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5003-L5013)

`HRESULT GLCharacter::ReqPMarketClose ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5005) **call_expression** `m_sPMarket.IsOpen()`
- [L5005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5005) **if_statement** `if ( !m_sPMarket.IsOpen() )`
- [L5005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5005) **return_statement** `return S_FALSE;`
- [L5005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5005) **unary_expression** `!m_sPMarket.IsOpen()`
- [L5007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5007) **call_expression** `m_sPMarket.DoMarketClose()`
- [L5010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5010) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L5012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5012) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketInfo — [L5015–5035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5015-L5035)

`HRESULT GLCharacter::ReqPMarketInfo ( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5017) **call_expression** `GLGaeaClient::GetInstance()`
- [L5017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5017) **call_expression** `GLGaeaClient::GetInstance().GetChar ( dwGaeaID )`
- [L5017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5017) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar ( dwGaeaID )`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5018) **if_statement** `if ( !pCLIENT )`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5018) **return_statement** `return S_FALSE;`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5018) **unary_expression** `!pCLIENT`
- [L5020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5020) **call_expression** `pCLIENT->m_sPMarket.IsOpen()`
- [L5020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5020) **init_declarator** `bOPEN = pCLIENT->m_sPMarket.IsOpen()`
- [L5021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5021) **if_statement** `if ( !bOPEN )`
- [L5021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5021) **unary_expression** `!bOPEN`
- [L5023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5023) **return_statement** `return S_FALSE;`
- [L5027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5027) **call_expression** `pCLIENT->m_sPMarket.DoMarketInfoRelease()`
- [L5031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5031) **assignment_expression** `NetMsg.dwGaeaID = dwGaeaID`
- [L5032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5032) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L5034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5034) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketInfoRelease — [L5037–5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5037-L5049)

`HRESULT GLCharacter::ReqPMarketInfoRelease ( DWORD dwGaeaID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5039) **call_expression** `GLGaeaClient::GetInstance()`
- [L5039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5039) **call_expression** `GLGaeaClient::GetInstance().GetChar ( dwGaeaID )`
- [L5039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5039) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar ( dwGaeaID )`
- [L5040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5040) **if_statement** `if ( !pCLIENT )`
- [L5040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5040) **return_statement** `return S_FALSE;`
- [L5040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5040) **unary_expression** `!pCLIENT`
- [L5042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5042) **call_expression** `pCLIENT->m_sPMarket.DoMarketInfoRelease()`
- [L5045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5045) **call_expression** `m_mapPETCardInfoTemp.clear()`
- [L5046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5046) **call_expression** `m_mapVEHICLEItemInfoTemp.clear()`
- [L5048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5048) **return_statement** `return S_OK;`


### GLCharacter::ReqPMarketBuy — [L5051–5118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5051-L5118)

`HRESULT GLCharacter::ReqPMarketBuy ( DWORD dwGaeaID, WORD wPosX, WORD wPosY, DWORD dwNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5053) **call_expression** `GLGaeaClient::GetInstance()`
- [L5053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5053) **call_expression** `GLGaeaClient::GetInstance().GetChar ( dwGaeaID )`
- [L5053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5053) **init_declarator** `pCLIENT = GLGaeaClient::GetInstance().GetChar ( dwGaeaID )`
- [L5054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5054) **if_statement** `if ( !pCLIENT )`
- [L5054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5054) **return_statement** `return S_FALSE;`
- [L5054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5054) **unary_expression** `!pCLIENT`
- [L5058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5058) **call_expression** `pCLIENT->m_sPMarket.GetItem ( sSALEPOS )`
- [L5058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5058) **init_declarator** `* pSALEITEM = pCLIENT->m_sPMarket.GetItem ( sSALEPOS )`
- [L5059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5059) **if_statement** `if ( !pSALEITEM )`
- [L5059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5059) **return_statement** `return S_FALSE;`
- [L5059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5059) **unary_expression** `!pSALEITEM`
- [L5061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5061) **call_expression** `GLItemMan::GetInstance()`
- [L5061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5061) **call_expression** `GLItemMan::GetInstance().GetItem ( pSALEITEM->sITEMCUSTOM.sNativeID )`
- [L5061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5061) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( pSALEITEM->sITEMCUSTOM.sNativeID )`
- [L5062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5062) **if_statement** `if ( !pITEM )`
- [L5062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5062) **return_statement** `return S_FALSE;`
- [L5062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5062) **unary_expression** `!pITEM`
- [L5064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5064) **if_statement** `if ( pSALEITEM->bSOLD )`
- [L5066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5066) **call_expression** `CInnerInterface::GetInstance()`
- [L5066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5066) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5066) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5067) **return_statement** `return S_FALSE;`
- [L5070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5070) **call_expression** `pITEM->ISPILE()`
- [L5070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5070) **if_statement** `if ( !pITEM->ISPILE() )`
- [L5070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5070) **unary_expression** `!pITEM->ISPILE()`
- [L5072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5072) **assignment_expression** `dwNum = 1`
- [L5075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5075) **binary_expression** `pSALEITEM->dwNUMBER < dwNum`
- [L5075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5075) **if_statement** `if ( pSALEITEM->dwNUMBER < dwNum )`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5077) **call_expression** `CInnerInterface::GetInstance()`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5077) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5077) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5078) **return_statement** `return S_FALSE;`
- [L5081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5081) **binary_expression** `dwNum*pSALEITEM->llPRICE`
- [L5081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5081) **binary_expression** `m_lnMoney < (dwNum*pSALEITEM->llPRICE)`
- [L5081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5081) **if_statement** `if ( m_lnMoney < (dwNum*pSALEITEM->llPRICE) )`
- [L5083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5083) **call_expression** `CInnerInterface::GetInstance()`
- [L5083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5083) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5083) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5084) **return_statement** `return S_FALSE;`
- [L5087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5087) **init_declarator** `wINVENX = pITEM->sBasicOp.wInvenSizeX`
- [L5088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5088) **init_declarator** `wINVENY = pITEM->sBasicOp.wInvenSizeY`
- [L5090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5090) **init_declarator** `bITEM_SPACE(FALSE)`
- [L5091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5091) **call_expression** `pITEM->ISPILE()`
- [L5091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5091) **if_statement** `if ( pITEM->ISPILE() )`
- [L5093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5093) **init_declarator** `wPILENUM = pITEM->sDrugOp.wPileNum`
- [L5094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5094) **init_declarator** `sNID = pITEM->sBasicOp.sNativeID`
- [L5095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5095) **cast_expression** `(WORD) dwNum`
- [L5095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5095) **init_declarator** `wREQINSRTNUM = (WORD) dwNum`
- [L5097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5097) **assignment_expression** `bITEM_SPACE = m_cInventory.ValidPileInsrt ( wREQINSRTNUM, sNID, wPILENUM, wINVENX, wINVENY )`
- [L5097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5097) **call_expression** `m_cInventory.ValidPileInsrt ( wREQINSRTNUM, sNID, wPILENUM, wINVENX, wINVENY )`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5101) **init_declarator** `wPosX(0)`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5101) **init_declarator** `wPosY(0)`
- [L5102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5102) **assignment_expression** `bITEM_SPACE = m_cInventory.FindInsrtable ( wINVENX, wINVENY, wPosX, wPosY )`
- [L5102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5102) **call_expression** `m_cInventory.FindInsrtable ( wINVENX, wINVENY, wPosX, wPosY )`
- [L5105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5105) **if_statement** `if ( !bITEM_SPACE )`
- [L5105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5105) **unary_expression** `!bITEM_SPACE`
- [L5107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5107) **call_expression** `CInnerInterface::GetInstance()`
- [L5107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5107) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5107) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5108) **return_statement** `return E_FAIL;`
- [L5112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5112) **assignment_expression** `NetMsg.dwGaeaID = dwGaeaID`
- [L5113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5113) **assignment_expression** `NetMsg.dwNum = dwNum`
- [L5114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5114) **assignment_expression** `NetMsg.sSALEPOS = sSALEPOS`
- [L5115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5115) **call_expression** `NETSENDTOFIELD ( &NetMsg )`
- [L5117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5117) **return_statement** `return S_OK;`


### GLCharacter::ReqClubNew — [L5120–5205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5120-L5205)

`HRESULT GLCharacter::ReqClubNew ( DWORD dwNpcID, const char* szClubName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5122) **binary_expression** `szClubName==NULL`
- [L5122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5122) **if_statement** `if ( szClubName==NULL )`
- [L5122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5122) **return_statement** `return S_FALSE;`
- [L5124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5124) **binary_expression** `m_dwGuild!=CLUB_NULL`
- [L5124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5124) **if_statement** `if ( m_dwGuild!=CLUB_NULL )`
- [L5126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5126) **call_expression** `CInnerInterface::GetInstance()`
- [L5126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5126) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5126) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5127) **return_statement** `return S_FALSE;`
- [L5130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5130) **call_expression** `GLPartyClient::GetInstance()`
- [L5130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5130) **call_expression** `GLPartyClient::GetInstance().GetMaster()`
- [L5130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5130) **if_statement** `if ( !GLPartyClient::GetInstance().GetMaster() )`
- [L5130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5130) **unary_expression** `!GLPartyClient::GetInstance().GetMaster()`
- [L5132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5132) **call_expression** `CInnerInterface::GetInstance()`
- [L5132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5132) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5132) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5133) **return_statement** `return S_FALSE;`
- [L5136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5136) **binary_expression** `GLPartyClient::GetInstance().GetMemberNum() < GLCONST_CHAR::dwCLUB_PARTYNUM`
- [L5136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5136) **call_expression** `GLPartyClient::GetInstance()`
- [L5136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5136) **call_expression** `GLPartyClient::GetInstance().GetMemberNum()`
- [L5136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5136) **if_statement** `if ( GLPartyClient::GetInstance().GetMemberNum() < GLCONST_CHAR::dwCLUB_PARTYNUM )`
- [L5138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5138) **call_expression** `CInnerInterface::GetInstance()`
- [L5138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5138) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"), GLCONST_CHAR::dwCLUB_PARTYNUM )`
- [L5138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5138) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5139) **return_statement** `return S_FALSE;`
- [L5142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5142) **binary_expression** `!szClubName \|\| (strlen(szClubName) == 0)`
- [L5142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5142) **binary_expression** `strlen(szClubName) == 0`
- [L5142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5142) **call_expression** `strlen(szClubName)`
- [L5142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5142) **if_statement** `if ( !szClubName \|\| (strlen(szClubName) == 0) )`
- [L5142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5142) **unary_expression** `!szClubName`
- [L5144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5144) **call_expression** `CInnerInterface::GetInstance()`
- [L5144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5144) **call_expression** `CInnerInterface::GetInstance().PrintMsgText ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>") )`
- [L5144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5144) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5145) **return_statement** `return S_FALSE;`
- [L5148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5148) **binary_expression** `m_wLevel < GLCONST_CHAR::sCLUBRANK[0].m_dwMasterLvl`
- [L5148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5148) **if_statement** `if ( m_wLevel < GLCONST_CHAR::sCLUBRANK[0].m_dwMasterLvl )`
- [L5150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5150) **call_expression** `CInnerInterface::GetInstance()`
- [L5150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5150) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"), GLCONST_CHAR::sCLUBRANK[0].m_dwMasterLvl )`
- [L5150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5150) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5151) **return_statement** `return S_FALSE;`
- [L5154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5154) **binary_expression** `m_nLiving < int ( GLCONST_CHAR::sCLUBRANK[0].m_dwLivingPoint )`
- [L5154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5154) **call_expression** `int ( GLCONST_CHAR::sCLUBRANK[0].m_dwLivingPoint )`
- [L5154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5154) **if_statement** `if ( m_nLiving < int ( GLCONST_CHAR::sCLUBRANK[0].m_dwLivingPoint ) )`
- [L5156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5156) **call_expression** `CInnerInterface::GetInstance()`
- [L5156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5156) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"), GLCONST_CHAR::sCLUBRANK[0].m_dwLivingPoint )`
- [L5156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5156) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5157) **return_statement** `return S_FALSE;`
- [L5160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5160) **binary_expression** `m_lnMoney < GLCONST_CHAR::sCLUBRANK[0].m_dwPay`
- [L5160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5160) **if_statement** `if ( m_lnMoney < GLCONST_CHAR::sCLUBRANK[0].m_dwPay )`
- [L5162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5162) **call_expression** `CInnerInterface::GetInstance()`
- [L5162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5162) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg ( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"), GLCONST_CHAR::sCLUBRANK[0].m_dwPay )`
- [L5162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5162) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5163) **return_statement** `return S_FALSE;`
- [L5172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5172) **if_statement** `if ( !m_pCheckString )`
- [L5172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5172) **return_statement** `return S_FALSE;`
- [L5172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5172) **unary_expression** `!m_pCheckString`
- [L5174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5174) **call_expression** `m_pCheckString(strTEMP)`
- [L5174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5174) **if_statement** `if ( !m_pCheckString(strTEMP) )`
- [L5174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5174) **unary_expression** `!m_pCheckString(strTEMP)`
- [L5176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5176) **call_expression** `CInnerInterface::GetInstance()`
- [L5176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5176) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"))`
- [L5176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5176) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5177) **return_statement** `return S_FALSE;`
- [L5183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5183) **call_expression** `STRUTIL::CheckVietnamString( strTEMP )`
- [L5183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5183) **if_statement** `if( STRUTIL::CheckVietnamString( strTEMP ) )`
- [L5185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5185) **call_expression** `CInnerInterface::GetInstance()`
- [L5185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5185) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"))`
- [L5185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5185) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5186) **return_statement** `return S_FALSE;`
- [L5191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5191) **call_expression** `STRUTIL::CheckString( strTEMP )`
- [L5191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5191) **init_declarator** `bFILTER0 = STRUTIL::CheckString( strTEMP )`
- [L5192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5192) **call_expression** `CRanFilter::GetInstance()`
- [L5192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5192) **call_expression** `CRanFilter::GetInstance().NameFilter ( szClubName )`
- [L5192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5192) **init_declarator** `bFILTER1 = CRanFilter::GetInstance().NameFilter ( szClubName )`
- [L5193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5193) **binary_expression** `bFILTER0 \|\| bFILTER1`
- [L5193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5193) **binary_expression** `bFILTER0 \|\| bFILTER1 \|\| ( strTEMP != szClubName )`
- [L5193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5193) **binary_expression** `strTEMP != szClubName`
- [L5193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5193) **if_statement** `if( bFILTER0 \|\| bFILTER1 \|\| ( strTEMP != szClubName ) )`
- [L5195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5195) **call_expression** `CInnerInterface::GetInstance()`
- [L5195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5195) **call_expression** `CInnerInterface::GetInstance().PrintMsgTextDlg( NS_UITEXTCOLOR::NEGATIVE, ID2GAMEINTEXT("<string>"), szClubName )`
- [L5195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5195) **call_expression** `ID2GAMEINTEXT("<string>")`
- [L5196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5196) **return_statement** `return S_FALSE;`
- [L5200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5200) **assignment_expression** `NetMsg.dwNpcID = dwNpcID`
- [L5201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5201) **call_expression** `StringCchCopy ( NetMsg.szClubName, CHAR_SZNAME, szClubName )`
- [L5202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5202) **call_expression** `NETSENDTOFIELD(&NetMsg)`
- [L5204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5204) **return_statement** `return S_OK;`


### GLCharacter::ReqClubRank — [L5207–5250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5207-L5250)

`HRESULT GLCharacter::ReqClubRank ( DWORD dwNpcID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5209) **binary_expression** `m_dwGuild==CLUB_NULL`
- [L5209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5209) **if_statement** `if ( m_dwGuild==CLUB_NULL )`
- [L5211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5211) **return_statement** `return S_FALSE;`
- [L5214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5214) **call_expression** `m_sCLUB.IsMaster(m_dwCharID)`
- [L5214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5214) **if_statement** `if ( !m_sCLUB.IsMaster(m_dwCharID) )`
- [L5214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharactorReq.cpp#L5214) **unary_expression** `!m_sCLUB.IsMaster(m_dwCharID)`
