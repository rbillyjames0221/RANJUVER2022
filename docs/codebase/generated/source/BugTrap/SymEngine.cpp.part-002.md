# RanSource/BugTrap/SymEngine.cpp — part 2

[Back to file index](SymEngine.cpp.md)

- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L623) **assignment_expression** `bstrHelpFile = NULL`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L626) **init_declarator** `bstrSource = NULL`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L627) **assignment_expression** `hRes = m_pErrorInfo->GetSource(&bstrSource)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L627) **call_expression** `m_pErrorInfo->GetSource(&bstrSource)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L628) **binary_expression** `SUCCEEDED(hRes) && bstrSource`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L628) **call_expression** `SUCCEEDED(hRes)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L628) **if_statement** `if (SUCCEEDED(hRes) && bstrSource)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L630) **if_statement** `if (*bstrSource)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L631) **assignment_expression** `rErrorInfo.m_strSource = bstrSource`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L632) **call_expression** `SysFreeString(bstrSource)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L633) **assignment_expression** `bstrSource = NULL`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L637) **assignment_expression** `hRes = m_pErrorInfo->GetGUID(&guid)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L637) **call_expression** `m_pErrorInfo->GetGUID(&guid)`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L638) **call_expression** `SUCCEEDED(hRes)`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L638) **if_statement** `if (SUCCEEDED(hRes))`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L641) **assignment_expression** `hRes = StringFromGUID2(guid, szGuid, countof(szGuid))`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L641) **call_expression** `StringFromGUID2(guid, szGuid, countof(szGuid))`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L641) **call_expression** `countof(szGuid)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L642) **call_expression** `SUCCEEDED(hRes)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L642) **if_statement** `if (SUCCEEDED(hRes))`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L643) **assignment_expression** `rErrorInfo.m_strGuid = szGuid`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L646) **return_statement** `return TRUE;`


### CSymEngine::GetComErrorString — [L652–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L652-L702)

`void CSymEngine::GetComErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L655) **call_expression** `GetComErrorInfo(ErrorInfo)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L655) **if_statement** `if (! GetComErrorInfo(ErrorInfo))`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L655) **unary_expression** `! GetComErrorInfo(ErrorInfo)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L656) **return_statement** `return;`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L658) **init_declarator** `szNewLine[] = "<string>"`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L659) **init_declarator** `szDescriptionMsg[] = "<string>"`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L660) **init_declarator** `szHelpFileMsg[] = "<string>"`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L661) **init_declarator** `szSourceMsg[] = "<string>"`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L662) **init_declarator** `szGuidMsg[] = "<string>"`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L664) **init_declarator** `bNotEmpty = FALSE`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L666) **call_expression** `ErrorInfo.m_strDescription.IsEmpty()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L666) **if_statement** `if (! ErrorInfo.m_strDescription.IsEmpty())`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L666) **unary_expression** `! ErrorInfo.m_strDescription.IsEmpty()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L668) **assignment_expression** `bNotEmpty = TRUE`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L669) **call_expression** `rEncStream.WriteAscii(szDescriptionMsg)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L670) **call_expression** `rEncStream.WriteUTF8Bin(ErrorInfo.m_strDescription)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L673) **call_expression** `ErrorInfo.m_strHelpFile.IsEmpty()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L673) **if_statement** `if (! ErrorInfo.m_strHelpFile.IsEmpty())`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L673) **unary_expression** `! ErrorInfo.m_strHelpFile.IsEmpty()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L675) **if_statement** `if (bNotEmpty)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L676) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L678) **assignment_expression** `bNotEmpty = TRUE`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L679) **call_expression** `rEncStream.WriteAscii(szHelpFileMsg)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L680) **call_expression** `rEncStream.WriteUTF8Bin(ErrorInfo.m_strHelpFile)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L683) **call_expression** `ErrorInfo.m_strSource.IsEmpty()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L683) **if_statement** `if (! ErrorInfo.m_strSource.IsEmpty())`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L683) **unary_expression** `! ErrorInfo.m_strSource.IsEmpty()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L685) **if_statement** `if (bNotEmpty)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L686) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L688) **assignment_expression** `bNotEmpty = TRUE`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L689) **call_expression** `rEncStream.WriteAscii(szSourceMsg)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L690) **call_expression** `rEncStream.WriteUTF8Bin(ErrorInfo.m_strSource)`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L693) **call_expression** `ErrorInfo.m_strGuid.IsEmpty()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L693) **if_statement** `if (! ErrorInfo.m_strGuid.IsEmpty())`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L693) **unary_expression** `! ErrorInfo.m_strGuid.IsEmpty()`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L695) **if_statement** `if (bNotEmpty)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L696) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L698) **assignment_expression** `bNotEmpty = TRUE`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L699) **call_expression** `rEncStream.WriteAscii(szGuidMsg)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L700) **call_expression** `rEncStream.WriteUTF8Bin(ErrorInfo.m_strGuid)`


### CSymEngine::GetErrorInfo — [L708–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L708-L737)

`BOOL CSymEngine::GetErrorInfo(CErrorInfo& rErrorInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L710) **binary_expression** `m_eExceptionType == NO_EXCEPTION`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L710) **binary_expression** `m_hDbgHelpDll == NULL`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L710) **binary_expression** `m_hDbgHelpDll == NULL \|\| m_eExceptionType == NO_EXCEPTION`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L710) **if_statement** `if (m_hDbgHelpDll == NULL \|\| m_eExceptionType == NO_EXCEPTION)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L711) **return_statement** `return FALSE;`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L712) **call_expression** `GetModuleFileName(NULL, rErrorInfo.m_szProcessName, countof(rErrorInfo.m_szProcessName))`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L712) **call_expression** `countof(rErrorInfo.m_szProcessName)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L713) **call_expression** `PathFindFileName(rErrorInfo.m_szProcessName)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L713) **init_declarator** `pszProcessName = PathFindFileName(rErrorInfo.m_szProcessName)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L714) **call_expression** `_tcslen(pszProcessName)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L714) **init_declarator** `nProcessNameLength = _tcslen(pszProcessName)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L715) **binary_expression** `(nProcessNameLength + 1) * sizeof(TCHAR)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L715) **binary_expression** `nProcessNameLength + 1`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L715) **call_expression** `MoveMemory(rErrorInfo.m_szProcessName, pszProcessName, (nProcessNameLength + 1) * sizeof(TCHAR))`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L715) **sizeof_expression** `sizeof(TCHAR)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L716) **call_expression** `GetCurrentProcessId()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L716) **call_expression** `_ultot_s(GetCurrentProcessId(), rErrorInfo.m_szProcessID, countof(rErrorInfo.m_szProcessID), 10)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L716) **call_expression** `countof(rErrorInfo.m_szProcessID)`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L718) **switch_statement** `switch (m_eExceptionType)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L720) **case_statement** `case WIN32_EXCEPTION`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L721) **assignment_expression** `dwException = m_pExceptionPointers != NULL ? m_pExceptionPointers->ExceptionRecord->ExceptionCode : 0`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L721) **binary_expression** `m_pExceptionPointers != NULL`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L721) **conditional_expression** `m_pExceptionPointers != NULL ? m_pExceptionPointers->ExceptionRecord->ExceptionCode : 0`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L722) **assignment_expression** `rErrorInfo.m_pszWhat = ConvertExceptionCodeToString(dwException)`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L722) **call_expression** `ConvertExceptionCodeToString(dwException)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L723) **binary_expression** `rErrorInfo.m_pszWhat == NULL`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L723) **if_statement** `if (rErrorInfo.m_pszWhat == NULL)`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L724) **assignment_expression** `rErrorInfo.m_pszWhat = _T("<string>")`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L724) **call_expression** `_T("<string>")`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L725) **break_statement** `break;`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L726) **case_statement** `case CPP_EXCEPTION`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L727) **assignment_expression** `rErrorInfo.m_pszWhat = _T("<string>")`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L727) **call_expression** `_T("<string>")`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L728) **break_statement** `break;`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L730) **case_statement** `case NET_EXCEPTION`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L731) **assignment_expression** `rErrorInfo.m_pszWhat = _T("<string>")`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L731) **call_expression** `_T("<string>")`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L732) **break_statement** `break;`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L735) **call_expression** `GetFirstStackTraceEntry(rErrorInfo)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L736) **return_statement** `return TRUE;`


### CSymEngine::GetWin32ErrorString — [L743–786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L743-L786)

`BOOL CSymEngine::GetWin32ErrorString(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L746) **call_expression** `GetErrorInfo(ErrorInfo)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L746) **if_statement** `if (! GetErrorInfo(ErrorInfo))`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L746) **unary_expression** `! GetErrorInfo(ErrorInfo)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L747) **return_statement** `return FALSE;`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L749) **binary_expression** `rStream << ErrorInfo.m_szProcessName`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L750) **binary_expression** `rStream << _T("<string>")`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L750) **call_expression** `_T("<string>")`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L751) **binary_expression** `rStream << ErrorInfo.m_pszWhat`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L753) **if_statement** `if (*ErrorInfo.m_szModule)`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L755) **binary_expression** `rStream << _T("<string>")`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L755) **call_expression** `_T("<string>")`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L756) **binary_expression** `rStream << ErrorInfo.m_szModule`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L757) **binary_expression** `rStream << _T("<string>")`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L757) **call_expression** `_T("<string>")`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L760) **if_statement** `if (*ErrorInfo.m_szAddress)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L762) **binary_expression** `rStream << _T("<string>")`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L762) **call_expression** `_T("<string>")`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L763) **binary_expression** `rStream << ErrorInfo.m_szAddress`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L766) **if_statement** `if (*ErrorInfo.m_szFunctionInfo)`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L768) **binary_expression** `rStream << _T("<string>")`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L768) **call_expression** `_T("<string>")`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L769) **binary_expression** `rStream << ErrorInfo.m_szFunctionInfo`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L772) **if_statement** `if (*ErrorInfo.m_szSourceFile)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L774) **binary_expression** `rStream << _T("<string>")`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L774) **call_expression** `_T("<string>")`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L775) **binary_expression** `rStream << ErrorInfo.m_szSourceFile`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L776) **binary_expression** `rStream << _T("<string>")`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L776) **call_expression** `_T("<string>")`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L778) **if_statement** `if (*ErrorInfo.m_szLineInfo)`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L780) **binary_expression** `rStream << _T("<string>")`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L780) **call_expression** `_T("<string>")`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L781) **binary_expression** `rStream << ErrorInfo.m_szLineInfo`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L785) **return_statement** `return TRUE;`


### CSymEngine::GetWin32ErrorString — [L792–798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L792-L798)

`BOOL CSymEngine::GetWin32ErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L794) **init_declarator** `Stream(1024)`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L795) **call_expression** `GetWin32ErrorString(Stream)`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L795) **init_declarator** `bResult = GetWin32ErrorString(Stream)`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L796) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L797) **return_statement** `return bResult;`


### CSymEngine::GetNetErrorString — [L806–812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L806-L812)

`BOOL CSymEngine::GetNetErrorString(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L808) **call_expression** `IsNetException()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L808) **if_statement** `if (IsNetException())`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L809) **call_expression** `m_pNetStackTrace->GetErrorString(rStream)`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L809) **return_statement** `return m_pNetStackTrace->GetErrorString(rStream);`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L810) **call_expression** `rStream.Free()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L811) **return_statement** `return FALSE;`


### CSymEngine::GetNetErrorString — [L818–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L818-L824)

`BOOL CSymEngine::GetNetErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L820) **init_declarator** `Stream(1024)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L821) **call_expression** `GetNetErrorString(Stream)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L821) **init_declarator** `bResult = GetNetErrorString(Stream)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L822) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L823) **return_statement** `return bResult;`


### CSymEngine::GetNetErrorStringEx — [L830–854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L830-L854)

`BOOL CSymEngine::GetNetErrorStringEx(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L832) **call_expression** `GetNetErrorString(rStream)`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L832) **if_statement** `if (! GetNetErrorString(rStream))`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L832) **unary_expression** `! GetNetErrorString(rStream)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L833) **return_statement** `return FALSE;`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L834) **binary_expression** `Exception^`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L834) **call_expression** `NetThunks::GetNetException()`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L834) **init_declarator** `exception = NetThunks::GetNetException()`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L835) **call_expression** `NetThunks::IsNull(exception)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L835) **if_statement** `if (! NetThunks::IsNull(exception))`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L835) **unary_expression** `! NetThunks::IsNull(exception)`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L837) **binary_expression** `dwNestedErrorLevel < MAX_INNER_ERROR_COUNT`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L837) **for_statement** `for (DWORD dwNestedErrorLevel = 1; dwNestedErrorLevel < MAX_INNER_ERROR_COUNT; ++dwNestedErrorLevel)`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L837) **init_declarator** `dwNestedErrorLevel = 1`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L837) **update_expression** `++dwNestedErrorLevel`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L839) **assignment_expression** `exception = NetThunks::GetInnerException(exception)`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L839) **call_expression** `NetThunks::GetInnerException(exception)`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L840) **call_expression** `NetThunks::IsNull(exception)`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L840) **if_statement** `if (NetThunks::IsNull(exception))`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L841) **break_statement** `break;`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L843) **init_declarator** `TempStream(1024)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L844) **call_expression** `NetStackTrace.GetErrorString(TempStream)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L844) **if_statement** `if (! NetStackTrace.GetErrorString(TempStream))`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L844) **unary_expression** `! NetStackTrace.GetErrorString(TempStream)`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L845) **break_statement** `break;`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L846) **binary_expression** `rStream << _T("<string>")`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L846) **call_expression** `_T("<string>")`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L847) **binary_expression** `dwSpaceCounter < dwNestedErrorLevel`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L847) **for_statement** `for (DWORD dwSpaceCounter = 0; dwSpaceCounter < dwNestedErrorLevel; ++dwSpaceCounter)`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L847) **init_declarator** `dwSpaceCounter = 0`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L847) **update_expression** `++dwSpaceCounter`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L848) **binary_expression** `rStream << _T("<string>")`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L848) **call_expression** `_T("<string>")`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L849) **binary_expression** `rStream << TempStream`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L853) **return_statement** `return true;`


### CSymEngine::GetNetErrorStringEx — [L860–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L860-L866)

`BOOL CSymEngine::GetNetErrorStringEx(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L862) **init_declarator** `Stream(1024)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L863) **call_expression** `GetNetErrorStringEx(Stream)`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L863) **init_declarator** `bResult = GetNetErrorStringEx(Stream)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L864) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L865) **return_statement** `return bResult;`


### CSymEngine::GetErrorString — [L872–880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L872-L880)

`BOOL CSymEngine::GetErrorString(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L874) **call_expression** `IsNetException()`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L874) **if_statement** `if (IsNetException())`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L875) **call_expression** `GetNetErrorStringEx(rStream)`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L875) **return_statement** `return GetNetErrorStringEx(rStream);`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L876) **binary_expression** `m_pExceptionPointers != NULL`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L876) **if_statement** `if (m_pExceptionPointers != NULL)`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L877) **call_expression** `GetWin32ErrorString(rStream)`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L877) **return_statement** `return GetWin32ErrorString(rStream);`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L879) **return_statement** `return FALSE;`


### CSymEngine::GetErrorString — [L886–892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L886-L892)

`BOOL CSymEngine::GetErrorString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L888) **init_declarator** `Stream(1024)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L889) **call_expression** `GetErrorString(Stream)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L889) **init_declarator** `bResult = GetErrorString(Stream)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L890) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L891) **return_statement** `return bResult;`


### CSymEngine::GetRegistersValues — [L899–947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L899-L947)

`void CSymEngine::GetRegistersValues(CRegistersValues& rRegVals)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L901) **binary_expression** `m_pExceptionPointers != NULL`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L901) **call_expression** `_ASSERTE(m_pExceptionPointers != NULL)`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L902) **binary_expression** `m_pExceptionPointers == NULL`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L902) **if_statement** `if (m_pExceptionPointers == NULL)`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L903) **return_statement** `return;`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L909) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Eax, 8)`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L910) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Ebx, 8)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L911) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Ecx, 8)`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L912) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Edx, 8)`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L913) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Esi, 8)`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L914) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Edi, 8)`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L915) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Esp, 8)`
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L916) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Ebp, 8)`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L917) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Eip, 8)`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L918) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegCs, 4)`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L919) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegDs, 4)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L920) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegSs, 4)`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L921) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegEs, 4)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L922) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegFs, 4)`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L923) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegGs, 4)`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L924) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(EFlags, 8)`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L926) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rax, 16)`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L927) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rbx, 16)`
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L928) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rcx, 16)`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L929) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rdx, 16)`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L930) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rsi, 16)`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L931) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rdi, 16)`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L932) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rsp, 16)`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L933) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rbp, 16)`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L934) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(Rip, 16)`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L935) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegCs, 4)`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L936) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegDs, 4)`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L937) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegSs, 4)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L938) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegEs, 4)`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L939) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegFs, 4)`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L940) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(SegGs, 4)`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L941) **call_expression** `CONVERT_REGISTER_VALUE_TO_STRING(EFlags, 8)`


### CSymEngine::GetRegistersString — [L953–1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L953-L1017)

`void CSymEngine::GetRegistersString(PTSTR pszRegString, DWORD dwRegStringSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L955) **binary_expression** `m_pExceptionPointers == NULL`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L955) **if_statement** `if ( m_pExceptionPointers == NULL )`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L957) **assignment_expression** `*pszRegString = _T("<string>")`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L957) **call_expression** `_T("<string>")`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L958) **return_statement** `return;`
- [L961–985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L961-L985) **call_expression** `_stprintf_s(pszRegString, dwRegStringSize, _T("<string>") _T("<string>") _T("<string>") _T("<string>"), m_pExceptionPointers->ContextRecord->Eax, m_pExceptionPointers->ContextRecord->Ebx, m_pExceptionPointers->ContextRecord->Ecx, m_pExceptionPointers->ContextRecord->Edx, m_pExceptionPointers->ContextRecord->Esi, m_pExceptionPointers->ContextRecord->Edi, m_pExceptionPointers->ContextRecord->EFlags, m_pExceptionPointers->ContextRecord->Ebp, m_pExceptionPointers->ContextRecord->Esp, m_pExceptionPointers->ContextRecord->Eip, m_pExceptionPointers->ContextRecord->SegCs, m_pExceptionPointers->ContextRecord->SegDs, m_pExceptionPointers->ContextRecord->SegSs, m_pExceptionPointers->ContextRecord->SegEs, m_pExceptionPointers->ContextRecord->SegFs, m_pExceptionPointers->ContextRecord->SegGs)`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L962) **call_expression** `_T("<string>")`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L963) **call_expression** `_T("<string>")`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L964) **call_expression** `_T("<string>")`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L965) **call_expression** `_T("<string>")`
- [L987–1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L987-L1013) **call_expression** `_stprintf_s(pszRegString, dwRegStringSize, _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>"), m_pExceptionPointers->ContextRecord->Rax, m_pExceptionPointers->ContextRecord->Rbx, m_pExceptionPointers->ContextRecord->Rcx, m_pExceptionPointers->ContextRecord->Rdx, m_pExceptionPointers->ContextRecord->Rsi, m_pExceptionPointers->ContextRecord->Rdi, m_pExceptionPointers->ContextRecord->EFlags, m_pExceptionPointers->ContextRecord->Rbp, m_pExceptionPointers->ContextRecord->Rsp, m_pExceptionPointers->ContextRecord->Rip, m_pExceptionPointers->ContextRecord->SegCs, m_pExceptionPointers->ContextRecord->SegDs, m_pExceptionPointers->ContextRecord->SegSs, m_pExceptionPointers->ContextRecord->SegEs, m_pExceptionPointers->ContextRecord->SegFs, m_pExceptionPointers->ContextRecord->SegGs)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L988) **call_expression** `_T("<string>")`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L989) **call_expression** `_T("<string>")`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L990) **call_expression** `_T("<string>")`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L991) **call_expression** `_T("<string>")`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L992) **call_expression** `_T("<string>")`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L993) **call_expression** `_T("<string>")`


### CSymEngine::GetRegistersString — [L1022–1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1022-L1033)

`void CSymEngine::GetRegistersString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1031) **call_expression** `GetRegistersString(szRegString, countof(szRegString))`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1031) **call_expression** `countof(szRegString)`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1032) **call_expression** `rEncStream.WriteUTF8Bin(szRegString)`


### CSymEngine::GetCpusInfo — [L1038–1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1038-L1064)

`void CSymEngine::GetCpusInfo(CCpusInfo& rCpusInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1040) **call_expression** `_T("<string>")`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1040) **init_declarator** `szIntel[] = _T("<string>")`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1041) **call_expression** `_T("<string>")`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1041) **init_declarator** `szIA64[] = _T("<string>")`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1042) **call_expression** `_T("<string>")`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1042) **init_declarator** `szAMD64[] = _T("<string>")`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1043) **call_expression** `_T("<string>")`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1043) **init_declarator** `szUnknown[] = _T("<string>")`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1045) **assignment_expression** `rCpusInfo.m_pszCpuArch = szUnknown`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1047) **call_expression** `GetSystemInfo(&si)`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1048) **switch_statement** `switch (si.wProcessorArchitecture)`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1050) **case_statement** `case PROCESSOR_ARCHITECTURE_INTEL`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1051) **assignment_expression** `rCpusInfo.m_pszCpuArch = szIntel`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1052) **break_statement** `break;`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1053) **case_statement** `case PROCESSOR_ARCHITECTURE_IA64`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1054) **assignment_expression** `rCpusInfo.m_pszCpuArch = szIA64`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1055) **break_statement** `break;`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1056) **case_statement** `case PROCESSOR_ARCHITECTURE_AMD64`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1057) **assignment_expression** `rCpusInfo.m_pszCpuArch = szAMD64`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1058) **break_statement** `break;`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1059) **case_statement** `default`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1060) **assignment_expression** `rCpusInfo.m_pszCpuArch = szUnknown`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1061) **break_statement** `break;`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1063) **assignment_expression** `rCpusInfo.m_dwNumCpus = si.dwNumberOfProcessors`


### CSymEngine::GetCpuInfo — [L1071–1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1071-L1108)

`BOOL CSymEngine::GetCpuInfo(DWORD dwCpuNum, CCpuInfo& rCpuInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1073) **call_expression** `_T("<string>")`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1073) **init_declarator** `szQuestion[] = _T("<string>")`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1074) **call_expression** `_T("<string>")`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1074) **init_declarator** `szUnknown[] = _T("<string>")`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1076) **call_expression** `_tcscpy_s(rCpuInfo.m_szCpuId, countof(rCpuInfo.m_szCpuId), szUnknown)`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1076) **call_expression** `countof(rCpuInfo.m_szCpuId)`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1077) **call_expression** `_tcscpy_s(rCpuInfo.m_szCpuSpeed, countof(rCpuInfo.m_szCpuSpeed), szQuestion)`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1077) **call_expression** `countof(rCpuInfo.m_szCpuSpeed)`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1078) **call_expression** `_tcscpy_s(rCpuInfo.m_szCpuDescription, countof(rCpuInfo.m_szCpuId), szUnknown)`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1078) **call_expression** `countof(rCpuInfo.m_szCpuId)`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1080) **init_declarator** `bResult = TRUE`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1082) **call_expression** `_T( "<string>" )`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1082) **call_expression** `_stprintf_s( szCentralProcessorPath, countof( szCentralProcessorPath ), _T( "<string>" ), dwCpuNum )`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1082) **call_expression** `countof( szCentralProcessorPath )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1084) **binary_expression** `RegOpenKeyEx( HKEY_LOCAL_MACHINE, szCentralProcessorPath, 0l, KEY_READ, &hKey ) == ERROR_SUCCESS`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1084) **call_expression** `RegOpenKeyEx( HKEY_LOCAL_MACHINE, szCentralProcessorPath, 0l, KEY_READ, &hKey )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1084) **if_statement** `if ( RegOpenKeyEx( HKEY_LOCAL_MACHINE, szCentralProcessorPath, 0l, KEY_READ, &hKey ) == ERROR_SUCCESS )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1087) **assignment_expression** `dwValueSize = sizeof( dwValue )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1087) **sizeof_expression** `sizeof( dwValue )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **binary_expression** `(PBYTE)&dwValue`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **binary_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)&dwValue, &dwValueSize ) == ERROR_SUCCESS`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **binary_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)&dwValue, &dwValueSize ) == ERROR_SUCCESS && dwValueType == REG_DWORD`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **binary_expression** `dwValueType == REG_DWORD`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **call_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)&dwValue, &dwValueSize )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **call_expression** `_T( "<string>" )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1088) **if_statement** `if ( RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)&dwValue, &dwValueSize ) == ERROR_SUCCESS && dwValueType == REG_DWORD )`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1089) **call_expression** `_ultot_s( dwValue, rCpuInfo.m_szCpuSpeed, countof( rCpuInfo.m_szCpuSpeed ), 10 )`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1089) **call_expression** `countof( rCpuInfo.m_szCpuSpeed )`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1091) **assignment_expression** `*rCpuInfo.m_szCpuSpeed = _T( "<string>" )`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1091) **call_expression** `_T( "<string>" )`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1092) **assignment_expression** `dwValueSize = sizeof( rCpuInfo.m_szCpuDescription )`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1092) **sizeof_expression** `sizeof( rCpuInfo.m_szCpuDescription )`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **binary_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuDescription, &dwValueSize ) == ERROR_SUCCESS`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **binary_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuDescription, &dwValueSize ) == ERROR_SUCCESS && dwValueType == REG_SZ`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **binary_expression** `dwValueType == REG_SZ`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **call_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuDescription, &dwValueSize )`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **call_expression** `_T( "<string>" )`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **cast_expression** `(PBYTE)rCpuInfo.m_szCpuDescription`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1093) **if_statement** `if ( RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuDescription, &dwValueSize ) == ERROR_SUCCESS && dwValueType == REG_SZ )`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1094) **call_expression** `TrimSpaces( rCpuInfo.m_szCpuDescription )`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1096) **assignment_expression** `*rCpuInfo.m_szCpuDescription = _T( "<string>" )`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1096) **call_expression** `_T( "<string>" )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1097) **assignment_expression** `dwValueSize = sizeof( rCpuInfo.m_szCpuId )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1097) **sizeof_expression** `sizeof( rCpuInfo.m_szCpuId )`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **binary_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuId, &dwValueSize ) == ERROR_SUCCESS`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **binary_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuId, &dwValueSize ) == ERROR_SUCCESS && dwValueType == REG_SZ`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **binary_expression** `dwValueType == REG_SZ`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **call_expression** `RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuId, &dwValueSize )`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **call_expression** `_T( "<string>" )`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **cast_expression** `(PBYTE)rCpuInfo.m_szCpuId`
- [L1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1098) **if_statement** `if ( RegQueryValueEx( hKey, _T( "<string>" ), NULL, &dwValueType, (PBYTE)rCpuInfo.m_szCpuId, &dwValueSize ) == ERROR_SUCCESS && dwValueType == REG_SZ )`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1099) **call_expression** `TrimSpaces( rCpuInfo.m_szCpuId )`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1101) **assignment_expression** `*rCpuInfo.m_szCpuId = _T( "<string>" )`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1101) **call_expression** `_T( "<string>" )`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1102) **call_expression** `RegCloseKey( hKey )`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1105) **assignment_expression** `bResult = FALSE`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1107) **return_statement** `return bResult;`


### CSymEngine::GetCpuString — [L1113–1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1113-L1136)

`void CSymEngine::GetCpuString(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1116) **call_expression** `GetCpusInfo(CpusInfo)`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1117) **binary_expression** `rStream << _T("<string>")`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1117) **call_expression** `_T("<string>")`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1118) **binary_expression** `rStream << CpusInfo.m_pszCpuArch`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1119) **binary_expression** `rStream << _T("<string>")`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1119) **call_expression** `_T("<string>")`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1121) **call_expression** `_ultot_s(CpusInfo.m_dwNumCpus, szTempBuf, countof(szTempBuf), 10)`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1121) **call_expression** `countof(szTempBuf)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1122) **binary_expression** `rStream << szTempBuf`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1123) **binary_expression** `rStream << _T("<string>")`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1123) **call_expression** `_T("<string>")`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1124) **binary_expression** `dwCpuNum < CpusInfo.m_dwNumCpus`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1124) **for_statement** `for (DWORD dwCpuNum = 0; dwCpuNum < CpusInfo.m_dwNumCpus; ++dwCpuNum)`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1124) **init_declarator** `dwCpuNum = 0`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1124) **update_expression** `++dwCpuNum`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1127) **call_expression** `GetCpuInfo(dwCpuNum, CpuInfo)`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1127) **if_statement** `if (GetCpuInfo(dwCpuNum, CpuInfo))`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1129) **binary_expression** `rStream << _T("<string>")`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1129) **call_expression** `_T("<string>")`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1130) **binary_expression** `dwCpuNum + 1`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1130) **call_expression** `_ultot_s(dwCpuNum + 1, szTempBuf, countof(szTempBuf), 10)`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1130) **call_expression** `countof(szTempBuf)`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1131) **binary_expression** `rStream << szTempBuf`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1132) **binary_expression** `rStream << _T("<string>")`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1132) **call_expression** `_T("<string>")`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1133) **binary_expression** `rStream << CpuInfo.m_szCpuDescription`


### CSymEngine::GetCpuString — [L1141–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1141-L1146)

`void CSymEngine::GetCpuString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1143) **init_declarator** `Stream(1024)`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1144) **call_expression** `GetCpuString(Stream)`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1145) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`


### CSymEngine::GetOsInfo — [L1151–1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1151-L1322)

`void CSymEngine::GetOsInfo(COsInfo& rOsInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1153) **call_expression** `_T("<string>")`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1153) **init_declarator** `szUnknown[] = _T("<string>")`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1154) **call_expression** `_T("<string>")`
- [L1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1154) **init_declarator** `szWindowsNT351[] = _T("<string>")`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1155) **call_expression** `_T("<string>")`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1155) **init_declarator** `szWindowsNT40[] = _T("<string>")`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1156) **call_expression** `_T("<string>")`
- [L1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1156) **init_declarator** `szWindows95[] = _T("<string>")`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1157) **call_expression** `_T("<string>")`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1157) **init_declarator** `szWindows98[] = _T("<string>")`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1158) **call_expression** `_T("<string>")`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1158) **init_declarator** `szWindowsMe[] = _T("<string>")`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1159) **call_expression** `_T("<string>")`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1159) **init_declarator** `szWindows2000[] = _T("<string>")`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1160) **call_expression** `_T("<string>")`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1160) **init_declarator** `szWindowsXP[] = _T("<string>")`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1161) **call_expression** `_T("<string>")`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1161) **init_declarator** `szWindowsXPProX64[] = _T("<string>")`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1162) **call_expression** `_T("<string>")`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1162) **init_declarator** `szWindowsVista[] = _T("<string>")`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1163) **call_expression** `_T("<string>")`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1163) **init_declarator** `szWindows7[] = _T("<string>")`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1164) **call_expression** `_T("<string>")`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1164) **init_declarator** `szWindows8[] = _T("<string>")`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1165) **call_expression** `_T("<string>")`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1165) **init_declarator** `szWindows81[] = _T("<string>")`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1166) **call_expression** `_T("<string>")`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1166) **init_declarator** `szWindows10[] = _T("<string>")`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1167) **call_expression** `_T("<string>")`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1167) **init_declarator** `szWindowsServer2003[] = _T("<string>")`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1168) **call_expression** `_T("<string>")`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1168) **init_declarator** `szWindowsHomeServer[] = _T("<string>")`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1169) **call_expression** `_T("<string>")`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1169) **init_declarator** `szWindowsServer2003R2[] = _T("<string>")`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1170) **call_expression** `_T("<string>")`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1170) **init_declarator** `szWindowsServer2008[] = _T("<string>")`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1171) **call_expression** `_T("<string>")`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1171) **init_declarator** `szWindowsServer2008R2[] = _T("<string>")`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1172) **call_expression** `_T("<string>")`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1172) **init_declarator** `szWindowsServer2012[] = _T("<string>")`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1173) **call_expression** `_T("<string>")`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1173) **init_declarator** `szWindowsServer2012R2[] = _T("<string>")`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1174) **call_expression** `_T("<string>")`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1174) **init_declarator** `szWindowsServer2016[] = _T("<string>")`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1176) **init_declarator** `osvi = { sizeof( OSVERSIONINFOEX ) }`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1176) **sizeof_expression** `sizeof( OSVERSIONINFOEX )`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1177) **call_expression** `GetVersionEx((OSVERSIONINFO*)&osvi)`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1177) **cast_expression** `(OSVERSIONINFO*)&osvi`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1179) **init_declarator** `sysi = {}`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1180) **call_expression** `GetSystemInfo(&sysi)`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1182) **assignment_expression** `rOsInfo.m_pszWinVersion = szUnknown`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1184) **switch_statement** `switch (osvi.dwMajorVersion)`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1186) **case_statement** `case 3`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1187) **binary_expression** `osvi.dwMinorVersion == 51`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1187) **binary_expression** `osvi.dwMinorVersion == 51 && osvi.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1187) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1187) **if_statement** `if (osvi.dwMinorVersion == 51 && osvi.dwPlatformId == VER_PLATFORM_WIN32_NT)`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1188) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsNT351`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1189) **break_statement** `break;`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1190) **case_statement** `case 4`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1191) **switch_statement** `switch (osvi.dwMinorVersion)`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1193) **case_statement** `case 0`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1194) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1194) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_NT)`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1195) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsNT40`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1196) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1196) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS)`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1197) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows95`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1198) **break_statement** `break;`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1199) **case_statement** `case 10`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1200) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1200) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS)`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1201) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows98`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1202) **break_statement** `break;`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1203) **case_statement** `case 90`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1204) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1204) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_WINDOWS)`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1205) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsMe`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1206) **break_statement** `break;`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1208) **break_statement** `break;`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1209) **case_statement** `case 5`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1210) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1210) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_NT)`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1212) **switch_statement** `switch (osvi.dwMinorVersion)`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1214) **case_statement** `case 0`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1215) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows2000`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1216) **break_statement** `break;`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1217) **case_statement** `case 1`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1218) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsXP`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1219) **break_statement** `break;`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1220) **case_statement** `case 2`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1221) **binary_expression** `osvi.wProductType == VER_NT_WORKSTATION`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1221) **binary_expression** `osvi.wProductType == VER_NT_WORKSTATION && sysi.wProcessorArchitecture == PROCESSOR_ARCHITECTURE_AMD64`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1221) **binary_expression** `sysi.wProcessorArchitecture == PROCESSOR_ARCHITECTURE_AMD64`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1221) **if_statement** `if (osvi.wProductType == VER_NT_WORKSTATION && sysi.wProcessorArchitecture == PROCESSOR_ARCHITECTURE_AMD64)`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1222) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsXPProX64`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1223) **binary_expression** `osvi.wSuiteMask & VER_SUITE_WH_SERVER`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1223) **if_statement** `if (osvi.wSuiteMask & VER_SUITE_WH_SERVER)`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1224) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsHomeServer`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1225) **binary_expression** `GetSystemMetrics(SM_SERVERR2) == 0`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1225) **call_expression** `GetSystemMetrics(SM_SERVERR2)`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1225) **if_statement** `if (GetSystemMetrics(SM_SERVERR2) == 0)`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1226) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2003`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1228) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2003R2`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1229) **break_statement** `break;`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1232) **break_statement** `break;`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1233) **case_statement** `case 6`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1234) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1234) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_NT)`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1236) **switch_statement** `switch (osvi.dwMinorVersion)`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1238) **case_statement** `case 0`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1239) **switch_statement** `switch (osvi.wProductType)`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1241) **case_statement** `case VER_NT_WORKSTATION`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1242) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsVista`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1243) **break_statement** `break;`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1246) **case_statement** `default`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1247) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2008`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1248) **break_statement** `break;`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1250) **break_statement** `break;`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1251) **case_statement** `case 1`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1252) **switch_statement** `switch (osvi.wProductType)`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1254) **case_statement** `case VER_NT_WORKSTATION`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1255) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows7`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1256) **break_statement** `break;`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1259) **case_statement** `default`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1260) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2008R2`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1261) **break_statement** `break;`
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1263) **break_statement** `break;`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1264) **case_statement** `case 2`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1265) **switch_statement** `switch (osvi.wProductType)`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1267) **case_statement** `case VER_NT_WORKSTATION`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1268) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows8`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1269) **break_statement** `break;`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1272) **case_statement** `default`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1273) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2012`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1274) **break_statement** `break;`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1276) **break_statement** `break;`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1277) **case_statement** `case 3`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1278) **switch_statement** `switch (osvi.wProductType)`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1280) **case_statement** `case VER_NT_WORKSTATION`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1281) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows81`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1282) **break_statement** `break;`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1285) **case_statement** `default`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1286) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2012R2`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1287) **break_statement** `break;`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1289) **break_statement** `break;`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1292) **break_statement** `break;`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1293) **case_statement** `case 10`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1294) **binary_expression** `osvi.dwPlatformId == VER_PLATFORM_WIN32_NT`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1294) **if_statement** `if (osvi.dwPlatformId == VER_PLATFORM_WIN32_NT)`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1296) **switch_statement** `switch (osvi.dwMinorVersion)`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1298) **case_statement** `case 0`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1299) **switch_statement** `switch (osvi.wProductType)`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1301) **case_statement** `case VER_NT_WORKSTATION`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1302) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindows10`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1303) **break_statement** `break;`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1306) **case_statement** `default`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1307) **assignment_expression** `rOsInfo.m_pszWinVersion = szWindowsServer2016`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1308) **break_statement** `break;`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1310) **break_statement** `break;`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1313) **break_statement** `break;`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1316) **call_expression** `_tcscpy_s(rOsInfo.m_szSPVersion, countof(rOsInfo.m_szSPVersion), osvi.szCSDVersion)`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1316) **call_expression** `countof(rOsInfo.m_szSPVersion)`
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1317) **call_expression** `_ultot_s(osvi.dwBuildNumber, rOsInfo.m_szBuildNumber, countof(rOsInfo.m_szBuildNumber), 10)`
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1317) **call_expression** `countof(rOsInfo.m_szBuildNumber)`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1320) **call_expression** `NetThunks::GetNetVersion(rOsInfo.m_szNetVersion, countof(rOsInfo.m_szNetVersion))`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1320) **call_expression** `countof(rOsInfo.m_szNetVersion)`


### CSymEngine::GetOsString — [L1328–1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1328-L1349)

`void CSymEngine::GetOsString(PTSTR pszOSString, DWORD dwOSStringSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1331) **call_expression** `GetOsInfo(OsInfo)`
- [L1333–1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1333-L1340) **call_expression** `_stprintf_s(pszOSString, dwOSStringSize, _T("<string>") _T("<string>") _T("<string>"), OsInfo.m_pszWinVersion, OsInfo.m_szSPVersion, OsInfo.m_szBuildNumber, OsInfo.m_szNetVersion)`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1334) **call_expression** `_T("<string>")`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1335) **call_expression** `_T("<string>")`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1336) **call_expression** `_T("<string>")`
- [L1342–1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1342-L1347) **call_expression** `_stprintf_s(pszOSString, dwOSStringSize, _T("<string>") _T("<string>"), OsInfo.m_pszWinVersion, OsInfo.m_szSPVersion, OsInfo.m_szBuildNumber)`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1343) **call_expression** `_T("<string>")`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1344) **call_expression** `_T("<string>")`


### CSymEngine::GetOsString — [L1354–1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1354-L1359)

`void CSymEngine::GetOsString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1357) **call_expression** `GetOsString(szOSString, countof(szOSString))`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1357) **call_expression** `countof(szOSString)`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1358) **call_expression** `rEncStream.WriteUTF8Bin(szOSString)`


### CSymEngine::GetMemInfo — [L1364–1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1364-L1373)

`void CSymEngine::GetMemInfo(CMemInfo& rMemInfo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1366) **init_declarator** `ms = { sizeof( MEMORYSTATUSEX ) }`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1366) **sizeof_expression** `sizeof( MEMORYSTATUSEX )`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1367) **call_expression** `GlobalMemoryStatusEx(&ms)`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1368) **call_expression** `_ultot_s(ms.dwMemoryLoad, rMemInfo.m_szMemoryLoad, countof(rMemInfo.m_szMemoryLoad), 10)`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1368) **call_expression** `countof(rMemInfo.m_szMemoryLoad)`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1369) **call_expression** `_ui64tot_s(ms.ullTotalPhys, rMemInfo.m_szTotalPhys, countof(rMemInfo.m_szTotalPhys), 10)`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1369) **call_expression** `countof(rMemInfo.m_szTotalPhys)`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1370) **call_expression** `_ui64tot_s(ms.ullAvailPhys, rMemInfo.m_szAvailPhys, countof(rMemInfo.m_szAvailPhys), 10)`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1370) **call_expression** `countof(rMemInfo.m_szAvailPhys)`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1371) **call_expression** `_ui64tot_s(ms.ullTotalPageFile, rMemInfo.m_szTotalPageFile, countof(rMemInfo.m_szTotalPageFile), 10)`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1371) **call_expression** `countof(rMemInfo.m_szTotalPageFile)`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1372) **call_expression** `_ui64tot_s(ms.ullAvailPageFile, rMemInfo.m_szAvailPageFile, countof(rMemInfo.m_szAvailPageFile), 10)`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1372) **call_expression** `countof(rMemInfo.m_szAvailPageFile)`


### CSymEngine::GetMemString — [L1379–1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1379-L1394)

`void CSymEngine::GetMemString(PTSTR pszMemString, DWORD dwMemStringSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1381) **init_declarator** `ms = { sizeof( MEMORYSTATUSEX ) }`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1381) **sizeof_expression** `sizeof( MEMORYSTATUSEX )`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1382) **call_expression** `GlobalMemoryStatusEx(&ms)`
- [L1383–1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1383-L1393) **call_expression** `_stprintf_s(pszMemString, dwMemStringSize, _T("<string>") _T("<string>") _T("<string>") _T("<string>") _T("<string>"), ms.dwMemoryLoad, ms.ullTotalPhys / (1024 * 1024), ms.ullAvailPhys / (1024 * 1024), ms.ullTotalPageFile / (1024 * 1024), ms.ullAvailPageFile / (1024 * 1024))`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1384) **call_expression** `_T("<string>")`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1385) **call_expression** `_T("<string>")`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1386) **call_expression** `_T("<string>")`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1387) **call_expression** `_T("<string>")`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1388) **call_expression** `_T("<string>")`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1390) **binary_expression** `1024 * 1024`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1390) **binary_expression** `ms.ullTotalPhys / (1024 * 1024)`
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1391) **binary_expression** `1024 * 1024`
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1391) **binary_expression** `ms.ullAvailPhys / (1024 * 1024)`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1392) **binary_expression** `1024 * 1024`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1392) **binary_expression** `ms.ullTotalPageFile / (1024 * 1024)`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1393) **binary_expression** `1024 * 1024`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1393) **binary_expression** `ms.ullAvailPageFile / (1024 * 1024)`


### CSymEngine::GetMemString — [L1399–1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1399-L1404)

`void CSymEngine::GetMemString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1402) **call_expression** `GetMemString(szMemString, countof(szMemString))`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1402) **call_expression** `countof(szMemString)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1403) **call_expression** `rEncStream.WriteUTF8Bin(szMemString)`


### CSymEngine::SafeCopy — [L1411–1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1411-L1419)

`void CSymEngine::SafeCopy(PVOID pDestination, PVOID pSource, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1414) **binary_expression** `dwBytePos < dwSize`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1414) **for_statement** `for (DWORD dwBytePos = 0; dwBytePos < dwSize; ++dwBytePos)`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1414) **init_declarator** `dwBytePos = 0`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1414) **update_expression** `++dwBytePos`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1415) **assignment_expression** `((PBYTE)pDestination)[dwBytePos] = ((PBYTE)pSource)[dwBytePos]`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1415) **cast_expression** `(PBYTE)pDestination`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1415) **cast_expression** `(PBYTE)pSource`


### CSymEngine::InitStackFrame — [L1425–1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1425-L1451)

`void CSymEngine::InitStackFrame(LPSTACKFRAME64 pStackFrame, const CONTEXT* pContext)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1427) **call_expression** `ZeroMemory(pStackFrame, sizeof(*pStackFrame))`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1427) **sizeof_expression** `sizeof(*pStackFrame)`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1429) **assignment_expression** `pStackFrame->AddrPC.Mode = AddrModeFlat`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1430) **assignment_expression** `pStackFrame->AddrPC.Offset = pContext->Eip`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1431) **assignment_expression** `pStackFrame->AddrPC.Segment = (WORD)pContext->SegCs`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1431) **cast_expression** `(WORD)pContext->SegCs`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1432) **assignment_expression** `pStackFrame->AddrStack.Mode = AddrModeFlat`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1433) **assignment_expression** `pStackFrame->AddrStack.Offset = pContext->Esp`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1434) **assignment_expression** `pStackFrame->AddrStack.Segment = (WORD)pContext->SegSs`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1434) **cast_expression** `(WORD)pContext->SegSs`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1435) **assignment_expression** `pStackFrame->AddrFrame.Mode = AddrModeFlat`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1436) **assignment_expression** `pStackFrame->AddrFrame.Offset = pContext->Ebp`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1437) **assignment_expression** `pStackFrame->AddrFrame.Segment = (WORD)pContext->SegEs`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1437) **cast_expression** `(WORD)pContext->SegEs`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1439) **assignment_expression** `pStackFrame->AddrPC.Mode = AddrModeFlat`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1440) **assignment_expression** `pStackFrame->AddrPC.Offset = pContext->Rip`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1441) **assignment_expression** `pStackFrame->AddrPC.Segment = (WORD)pContext->SegCs`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1441) **cast_expression** `(WORD)pContext->SegCs`
- [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1442) **assignment_expression** `pStackFrame->AddrStack.Mode = AddrModeFlat`
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1443) **assignment_expression** `pStackFrame->AddrStack.Offset = pContext->Rsp`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1444) **assignment_expression** `pStackFrame->AddrStack.Segment = (WORD)pContext->SegSs`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1444) **cast_expression** `(WORD)pContext->SegSs`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1445) **assignment_expression** `pStackFrame->AddrFrame.Mode = AddrModeFlat`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1446) **assignment_expression** `pStackFrame->AddrFrame.Offset = pContext->Rbp`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1447) **assignment_expression** `pStackFrame->AddrFrame.Segment = (WORD)pContext->SegEs`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1447) **cast_expression** `(WORD)pContext->SegEs`


### CSymEngine::GetCurrentThreadContext — [L1457–1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1457-L1522)

`BOOL CSymEngine::GetCurrentThreadContext(PCONTEXT pContext)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1517) **call_expression** `RtlCaptureContext(pContext)`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1521) **return_statement** `return TRUE;`


### CSymEngine::InitStackTrace — [L1528–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1528-L1551)

`BOOL CSymEngine::InitStackTrace(LPSTACKFRAME64 pStackFrame)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1530) **binary_expression** `m_pExceptionPointers != NULL`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1530) **if_statement** `if (m_pExceptionPointers != NULL)`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1541) **call_expression** `SafeCopy(&m_StartExceptionContext, m_pExceptionPointers->ContextRecord, sizeof(m_StartExceptionContext))`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1541) **sizeof_expression** `sizeof(m_StartExceptionContext)`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1545) **call_expression** `GetCurrentThreadContext(&m_StartExceptionContext)`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1545) **if_statement** `if (! GetCurrentThreadContext(&m_StartExceptionContext))`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1545) **unary_expression** `! GetCurrentThreadContext(&m_StartExceptionContext)`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1546) **return_statement** `return FALSE;`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1549) **call_expression** `InitStackFrame(pStackFrame, &m_StartExceptionContext)`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1550) **return_statement** `return TRUE;`


### CSymEngine::InitStackTrace — [L1557–1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1557-L1588)

`BOOL CSymEngine::InitStackTrace(HANDLE hThread)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1559) **if_statement** `if (! hThread)`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1559) **unary_expression** `! hThread`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1561) **assignment_expression** `hThread = GetCurrentThread()`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1561) **call_expression** `GetCurrentThread()`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1571) **binary_expression** `m_eExceptionType == WIN32_EXCEPTION`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1571) **if_statement** `if (m_eExceptionType == WIN32_EXCEPTION)`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1573) **call_expression** `SafeCopy(&m_swContext.m_context, m_pExceptionPointers->ContextRecord, sizeof(m_swContext.m_context))`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1573) **sizeof_expression** `sizeof(m_swContext.m_context)`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1576) **assignment_expression** `m_swContext.m_context = m_StartExceptionContext`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1580) **assignment_expression** `m_swContext.m_context.ContextFlags = CONTEXT_FULL`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1581) **call_expression** `GetThreadContext(hThread, &m_swContext.m_context)`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1581) **if_statement** `if (! GetThreadContext(hThread, &m_swContext.m_context))`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1581) **unary_expression** `! GetThreadContext(hThread, &m_swContext.m_context)`
- [L1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1582) **return_statement** `return FALSE;`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1584) **assignment_expression** `m_swContext.m_hThread = hThread`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1585) **call_expression** `InitStackFrame(&m_swContext.m_stFrame, &m_swContext.m_context)`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1586) **assignment_expression** `m_dwFrameCount = 0`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1587) **return_statement** `return TRUE;`


### CSymEngine::GetNextWin32StackTraceString — [L1594–1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1594-L1633)

`BOOL CSymEngine::GetNextWin32StackTraceString(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1597) **call_expression** `GetNextStackTraceEntry(Entry)`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1597) **if_statement** `if (! GetNextStackTraceEntry(Entry))`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1597) **unary_expression** `! GetNextStackTraceEntry(Entry)`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1598) **return_statement** `return FALSE;`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1600) **if_statement** `if (*Entry.m_szModule)`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1602) **call_expression** `rEncStream.WriteByte("<string>")`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1603) **call_expression** `rEncStream.WriteUTF8Bin(Entry.m_szModule)`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1604) **call_expression** `rEncStream.WriteByte("<string>")`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1607) **if_statement** `if (*Entry.m_szAddress)`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1609) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1610) **call_expression** `rEncStream.WriteUTF8Bin(Entry.m_szAddress)`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1613) **if_statement** `if (*Entry.m_szFunctionInfo)`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1615) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1616) **call_expression** `rEncStream.WriteUTF8Bin(Entry.m_szFunctionInfo)`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1619) **if_statement** `if (*Entry.m_szSourceFile)`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1621) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1622) **call_expression** `rEncStream.WriteUTF8Bin(Entry.m_szSourceFile)`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1623) **call_expression** `rEncStream.WriteByte("<string>")`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1626) **if_statement** `if (*Entry.m_szLineInfo)`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1628) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1629) **call_expression** `rEncStream.WriteUTF8Bin(Entry.m_szLineInfo)`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1632) **return_statement** `return TRUE;`


### CSymEngine::GetEnvironmentStrings — [L1638–1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1638-L1652)

`void CSymEngine::GetEnvironmentStrings(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1640) **call_expression** `::GetEnvironmentStrings()`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1640) **init_declarator** `* pchEnvironment = ::GetEnvironmentStrings()`
- [L1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1641) **if_statement** `if (pchEnvironment)`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1643) **init_declarator** `* pchEnvironmentPair = pchEnvironment`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1644) **while_statement** `while (*pchEnvironmentPair)`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1646) **call_expression** `_tcslen(pchEnvironmentPair)`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1646) **init_declarator** `nItemLength = _tcslen(pchEnvironmentPair)`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1647) **binary_expression** `rStream << pchEnvironmentPair`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1647) **binary_expression** `rStream << pchEnvironmentPair << _T("<string>")`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1647) **call_expression** `_T("<string>")`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1648) **assignment_expression** `pchEnvironmentPair += nItemLength + 1`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1648) **binary_expression** `nItemLength + 1`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1650) **call_expression** `FreeEnvironmentStrings(pchEnvironment)`


### CSymEngine::GetEnvironmentStrings — [L1657–1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1657-L1685)

`void CSymEngine::GetEnvironmentStrings(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1659) **call_expression** `_T("<string>")`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1659) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1660) **call_expression** `::GetEnvironmentStrings()`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1660) **init_declarator** `* pchEnvironment = ::GetEnvironmentStrings()`
- [L1661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1661) **if_statement** `if (pchEnvironment)`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1663) **init_declarator** `* pchEnvironmentPair = pchEnvironment`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1664) **while_statement** `while (*pchEnvironmentPair)`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1667) **call_expression** `_T("<string>")`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1667) **call_expression** `_tcschr(pchEnvironmentPair, _T("<string>"))`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1667) **init_declarator** `* pchEquation = _tcschr(pchEnvironmentPair, _T("<string>"))`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1668) **if_statement** `if (pchEquation)`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1670) **assignment_expression** `pchEnd = _tcschr(pchEquation, _T("<string>"))`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1670) **call_expression** `_T("<string>")`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1670) **call_expression** `_tcschr(pchEquation, _T("<string>"))`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1672) **binary_expression** `pchEquation - pchEnvironmentPair`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1672) **call_expression** `_tcsncpy_s(szVariableName, countof(szVariableName), pchEnvironmentPair, pchEquation - pchEnvironmentPair)`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1672) **call_expression** `countof(szVariableName)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1673) **call_expression** `_T("<string>")`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1673) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1674) **call_expression** `_T("<string>")`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1674) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szVariableName)`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1675) **binary_expression** `pchEquation + 1`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1675) **call_expression** `_T("<string>")`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1675) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), pchEquation + 1)`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1676) **call_expression** `rXmlWriter.WriteEndElement()`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1679) **assignment_expression** `pchEnd = _tcschr(pchEnvironmentPair, _T("<string>"))`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1679) **call_expression** `_T("<string>")`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1679) **call_expression** `_tcschr(pchEnvironmentPair, _T("<string>"))`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1680) **assignment_expression** `pchEnvironmentPair = pchEnd + 1`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1680) **binary_expression** `pchEnd + 1`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1682) **call_expression** `FreeEnvironmentStrings(pchEnvironment)`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1684) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetEnvironmentStrings — [L1690–1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1690-L1695)

`void CSymEngine::GetEnvironmentStrings(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1692) **binary_expression** `8 * 1024`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1692) **init_declarator** `Stream(8 * 1024)`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1693) **call_expression** `GetEnvironmentStrings(Stream)`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1694) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`


### CSymEngine::GetAssemblyList — [L1702–1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1702-L1752)

`void CSymEngine::GetAssemblyList(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1704) **init_declarator** `szAppDomainMsg[] = "<string>"`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1705) **init_declarator** `szAssembliesMsg[] = "<string>"`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1706) **init_declarator** `szAppDomainIDMsg[] = "<string>"`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1707) **init_declarator** `szAssemblyNameMsg[] = "<string>"`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1708) **init_declarator** `szAssemblyVersionMsg[] = "<string>"`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1709) **init_declarator** `szFileVersionMsg[] = "<string>"`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1710) **init_declarator** `szCodeBaseMsg[] = "<string>"`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1711) **init_declarator** `szDividerMsg[] = "<string>"`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1712) **init_declarator** `szNewLine[] = "<string>"`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1716) **call_expression** `NetThunks::GetAppDomainInfo(dwAppDomainID, szAppDomainName, countof(szAppDomainName))`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1716) **call_expression** `countof(szAppDomainName)`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1718) **call_expression** `_ultoa_s(dwAppDomainID, szAppDomainID, countof(szAppDomainID), 10)`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1718) **call_expression** `countof(szAppDomainID)`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1720) **call_expression** `rEncStream.WriteAscii(szAppDomainMsg)`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1721) **call_expression** `rEncStream.WriteUTF8Bin(szAppDomainName)`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1722) **call_expression** `rEncStream.WriteAscii(szAppDomainIDMsg)`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1723) **call_expression** `rEncStream.WriteAscii(szAppDomainID)`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1727) **call_expression** `NetAssemblies.GetFirstAssembly(AssemblyInfo)`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1727) **if_statement** `if (NetAssemblies.GetFirstAssembly(AssemblyInfo))`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1729) **call_expression** `rEncStream.WriteAscii(szAssembliesMsg)`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1730) **call_expression** `rEncStream.WriteAscii(szDividerMsg)`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1731) **do_statement** `do`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1733) **call_expression** `rEncStream.WriteAscii(szAssemblyNameMsg)`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1734) **call_expression** `rEncStream.WriteUTF8Bin(AssemblyInfo.m_szName)`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1736) **call_expression** `rEncStream.WriteAscii(szAssemblyVersionMsg)`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1737) **call_expression** `rEncStream.WriteUTF8Bin(AssemblyInfo.m_szVersion)`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1739) **call_expression** `rEncStream.WriteAscii(szFileVersionMsg)`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1740) **call_expression** `rEncStream.WriteUTF8Bin(AssemblyInfo.m_szFileVersion)`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1742) **call_expression** `rEncStream.WriteAscii(szCodeBaseMsg)`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1743) **call_expression** `rEncStream.WriteUTF8Bin(AssemblyInfo.m_szCodeBase)`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1745) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1746) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1748) **call_expression** `NetAssemblies.GetNextAssembly(AssemblyInfo)`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1751) **call_expression** `rEncStream.WriteAscii(szNewLine)`


### CSymEngine::GetAssemblyList — [L1757–1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1757-L1788)

`void CSymEngine::GetAssemblyList(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1761) **call_expression** `NetThunks::GetAppDomainInfo(dwAppDomainID, szAppDomainName, countof(szAppDomainName))`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1761) **call_expression** `countof(szAppDomainName)`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1763) **call_expression** `_ultot_s(dwAppDomainID, szAppDomainID, countof(szAppDomainID), 10)`
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1763) **call_expression** `countof(szAppDomainID)`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1765) **call_expression** `_T("<string>")`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1765) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1766) **call_expression** `_T("<string>")`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1766) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szAppDomainName)`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1767) **call_expression** `_T("<string>")`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1767) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szAppDomainID)`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1768) **call_expression** `_T("<string>")`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1768) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1772) **call_expression** `NetAssemblies.GetFirstAssembly(AssemblyInfo)`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1772) **if_statement** `if (NetAssemblies.GetFirstAssembly(AssemblyInfo))`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1774) **do_statement** `do`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1776) **call_expression** `_T("<string>")`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1776) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1777) **call_expression** `_T("<string>")`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1777) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), AssemblyInfo.m_szName)`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1778) **call_expression** `_T("<string>")`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1778) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), AssemblyInfo.m_szVersion)`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1779) **call_expression** `_T("<string>")`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1779) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), AssemblyInfo.m_szFileVersion)`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1780) **call_expression** `_T("<string>")`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1780) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), AssemblyInfo.m_szCodeBase)`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1781) **call_expression** `rXmlWriter.WriteEndElement()`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1783) **call_expression** `NetAssemblies.GetNextAssembly(AssemblyInfo)`
- [L1786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1786) **call_expression** `rXmlWriter.WriteEndElement()`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1787) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetModuleList — [L1797–1847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1797-L1847)

`void CSymEngine::GetModuleList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1799) **init_declarator** `szProcessMsg[] = "<string>"`
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1800) **init_declarator** `szModulesMsg[] = "<string>"`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1801) **init_declarator** `szProcessIDMsg[] = "<string>"`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1802) **init_declarator** `szBaseMsg[] = "<string>"`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1803) **init_declarator** `szSizeMsg[] = "<string>"`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1804) **init_declarator** `szDividerMsg[] = "<string>"`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1805) **init_declarator** `szNewLine[] = "<string>"`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1808) **call_expression** `_ultoa_s(rProcEntry.m_dwProcessID, szTempBuf, countof(szTempBuf), 10)`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1808) **call_expression** `countof(szTempBuf)`
- [L1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1810) **call_expression** `rEncStream.WriteAscii(szProcessMsg)`
- [L1811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1811) **call_expression** `rEncStream.WriteUTF8Bin(rProcEntry.m_szProcessName)`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1812) **call_expression** `rEncStream.WriteAscii(szProcessIDMsg)`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1813) **call_expression** `rEncStream.WriteAscii(szTempBuf)`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1816) **call_expression** `pEnumProcess->GetModuleFirst(rProcEntry.m_dwProcessID, ModuleEntry)`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1816) **if_statement** `if (pEnumProcess->GetModuleFirst(rProcEntry.m_dwProcessID, ModuleEntry))`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1818) **call_expression** `rEncStream.WriteAscii(szModulesMsg)`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1819) **call_expression** `rEncStream.WriteAscii(szDividerMsg)`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1820) **do_statement** `do`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1822) **call_expression** `rEncStream.WriteUTF8Bin(ModuleEntry.m_szModuleName)`
- [L1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1824) **call_expression** `GetVersionString(ModuleEntry.m_szModuleName, szVersionString, countof(szVersionString))`
- [L1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1824) **call_expression** `countof(szVersionString)`
- [L1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1824) **if_statement** `if (GetVersionString(ModuleEntry.m_szModuleName, szVersionString, countof(szVersionString)))`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1826) **call_expression** `rEncStream.WriteAscii("<string>")`
- [L1827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1827) **call_expression** `rEncStream.WriteUTF8Bin(szVersionString)`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1828) **call_expression** `_T("<string>")`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1828) **call_expression** `rEncStream.WriteByte(_T("<string>"))`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1830) **call_expression** `rEncStream.WriteAscii(szBaseMsg)`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1832) **call_expression** `countof(szTempBuf)`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1832) **call_expression** `sprintf_s(szTempBuf, countof(szTempBuf), "<string>", (DWORD_PTR)ModuleEntry.m_pLoadBase)`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1832) **cast_expression** `(DWORD_PTR)ModuleEntry.m_pLoadBase`
- [L1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1834) **call_expression** `countof(szTempBuf)`
- [L1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1834) **call_expression** `sprintf_s(szTempBuf, countof(szTempBuf), "<string>", (DWORD_PTR)ModuleEntry.m_pLoadBase)`
- [L1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1834) **cast_expression** `(DWORD_PTR)ModuleEntry.m_pLoadBase`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1836) **call_expression** `rEncStream.WriteAscii(szTempBuf)`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1837) **call_expression** `rEncStream.WriteAscii(szSizeMsg)`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1838) **call_expression** `countof(szTempBuf)`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1838) **call_expression** `sprintf_s(szTempBuf, countof(szTempBuf), "<string>", (DWORD_PTR)ModuleEntry.m_dwModuleSize)`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1838) **cast_expression** `(DWORD_PTR)ModuleEntry.m_dwModuleSize`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1839) **call_expression** `rEncStream.WriteAscii(szTempBuf)`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1840) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L1842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1842) **call_expression** `pEnumProcess->GetModuleNext(rProcEntry.m_dwProcessID, ModuleEntry)`
- [L1843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1843) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1846) **call_expression** `rEncStream.WriteAscii(szNewLine)`


### CSymEngine::GetModuleList — [L1854–1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1854-L1887)

`void CSymEngine::GetModuleList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess, CEnumProcess::CProcessEntry& rProcEntry)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1856) **call_expression** `_T("<string>")`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1856) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1857) **call_expression** `_T("<string>")`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1857) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), rProcEntry.m_szProcessName)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1859) **call_expression** `_ultot_s(rProcEntry.m_dwProcessID, szTempBuf, countof(szTempBuf), 10)`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1859) **call_expression** `countof(szTempBuf)`
