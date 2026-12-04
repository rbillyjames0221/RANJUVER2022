# RanSource/BugTrap/SymEngine.cpp — part 3

[Back to file index](SymEngine.cpp.md)

- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1860) **call_expression** `_T("<string>")`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1860) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szTempBuf)`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1861) **call_expression** `_T("<string>")`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1861) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1864) **call_expression** `pEnumProcess->GetModuleFirst(rProcEntry.m_dwProcessID, ModuleEntry)`
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1864) **init_declarator** `bContinue = pEnumProcess->GetModuleFirst(rProcEntry.m_dwProcessID, ModuleEntry)`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1865) **while_statement** `while (bContinue)`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1867) **call_expression** `_T("<string>")`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1867) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1868) **call_expression** `_T("<string>")`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1868) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ModuleEntry.m_szModuleName)`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1870) **call_expression** `GetVersionString(ModuleEntry.m_szModuleName, szVersionString, countof(szVersionString))`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1870) **call_expression** `countof(szVersionString)`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1870) **if_statement** `if (! GetVersionString(ModuleEntry.m_szModuleName, szVersionString, countof(szVersionString)))`
- [L1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1870) **unary_expression** `! GetVersionString(ModuleEntry.m_szModuleName, szVersionString, countof(szVersionString))`
- [L1871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1871) **assignment_expression** `*szVersionString = _T("<string>")`
- [L1871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1871) **call_expression** `_T("<string>")`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1872) **call_expression** `_T("<string>")`
- [L1872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1872) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szVersionString)`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1874) **call_expression** `_T("<string>")`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1874) **call_expression** `_stprintf_s(szTempBuf, countof(szTempBuf), _T("<string>"), (DWORD_PTR)ModuleEntry.m_pLoadBase)`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1874) **call_expression** `countof(szTempBuf)`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1874) **cast_expression** `(DWORD_PTR)ModuleEntry.m_pLoadBase`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1876) **call_expression** `_T("<string>")`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1876) **call_expression** `_stprintf_s(szTempBuf, countof(szTempBuf), _T("<string>"), (DWORD_PTR)ModuleEntry.m_pLoadBase)`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1876) **call_expression** `countof(szTempBuf)`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1876) **cast_expression** `(DWORD_PTR)ModuleEntry.m_pLoadBase`
- [L1878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1878) **call_expression** `_T("<string>")`
- [L1878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1878) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szTempBuf)`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1879) **call_expression** `_T("<string>")`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1879) **call_expression** `_stprintf_s(szTempBuf, countof(szTempBuf), _T("<string>"), (DWORD_PTR)ModuleEntry.m_dwModuleSize)`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1879) **call_expression** `countof(szTempBuf)`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1879) **cast_expression** `(DWORD_PTR)ModuleEntry.m_dwModuleSize`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1880) **call_expression** `_T("<string>")`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1880) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szTempBuf)`
- [L1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1881) **call_expression** `rXmlWriter.WriteEndElement()`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1882) **assignment_expression** `bContinue = pEnumProcess->GetModuleNext(rProcEntry.m_dwProcessID, ModuleEntry)`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1882) **call_expression** `pEnumProcess->GetModuleNext(rProcEntry.m_dwProcessID, ModuleEntry)`
- [L1885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1885) **call_expression** `rXmlWriter.WriteEndElement()`
- [L1886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1886) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetProcessList — [L1893–1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1893-L1914)

`void CSymEngine::GetProcessList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1895) **call_expression** `_T("<string>")`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1895) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1898) **binary_expression** `g_dwFlags & BTF_LISTPROCESSES`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1898) **if_statement** `if (g_dwFlags & BTF_LISTPROCESSES)`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1900) **call_expression** `pEnumProcess->GetProcessFirst(ProcEntry)`
- [L1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1900) **if_statement** `if (pEnumProcess->GetProcessFirst(ProcEntry))`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1902) **do_statement** `do`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1903) **call_expression** `GetModuleList(rXmlWriter, pEnumProcess, ProcEntry)`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1904) **call_expression** `pEnumProcess->GetProcessNext(ProcEntry)`
- [L1905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1905) **call_expression** `g_pEnumProc->Close()`
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1910) **call_expression** `pEnumProcess->GetCurrentProcess(ProcEntry)`
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1911) **call_expression** `GetModuleList(rXmlWriter, pEnumProcess, ProcEntry)`
- [L1913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1913) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetProcessList — [L1920–1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1920-L1938)

`void CSymEngine::GetProcessList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1923) **binary_expression** `g_dwFlags & BTF_LISTPROCESSES`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1923) **if_statement** `if (g_dwFlags & BTF_LISTPROCESSES)`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1925) **call_expression** `pEnumProcess->GetProcessFirst(ProcEntry)`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1925) **if_statement** `if (pEnumProcess->GetProcessFirst(ProcEntry))`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1927) **do_statement** `do`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1928) **call_expression** `GetModuleList(rEncStream, pEnumProcess, ProcEntry)`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1929) **call_expression** `pEnumProcess->GetProcessNext(ProcEntry)`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1930) **call_expression** `g_pEnumProc->Close()`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1935) **call_expression** `pEnumProcess->GetCurrentProcess(ProcEntry)`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1936) **call_expression** `GetModuleList(rEncStream, pEnumProcess, ProcEntry)`


### CSymEngine::GetWin32StackTrace — [L1945–1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1945-L1970)

`void CSymEngine::GetWin32StackTrace(CUTF8EncStream& rEncStream, DWORD dwThreadID, HANDLE hThread, PCSTR pszThreadStatus)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1947) **init_declarator** `szTraceMsg[] = "<string>"`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1948) **init_declarator** `szThreadIDMsg[] = "<string>"`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1949) **init_declarator** `szDividerMsg[] = "<string>"`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1950) **init_declarator** `szNewLine[] = "<string>"`
- [L1953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1953) **call_expression** `_ultoa_s(dwThreadID, szThreadID, countof(szThreadID), 10)`
- [L1953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1953) **call_expression** `countof(szThreadID)`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1955) **call_expression** `rEncStream.WriteAscii(szTraceMsg)`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1956) **call_expression** `rEncStream.WriteAscii(pszThreadStatus)`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1957) **call_expression** `rEncStream.WriteAscii(szThreadIDMsg)`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1958) **call_expression** `rEncStream.WriteAscii(szThreadID)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1959) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1960) **call_expression** `rEncStream.WriteAscii(szDividerMsg)`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1962) **call_expression** `GetFirstWin32StackTraceString(rEncStream, hThread)`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1962) **init_declarator** `bContinue = GetFirstWin32StackTraceString(rEncStream, hThread)`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1963) **while_statement** `while (bContinue)`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1965) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1966) **assignment_expression** `bContinue = GetNextWin32StackTraceString(rEncStream)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1966) **call_expression** `GetNextWin32StackTraceString(rEncStream)`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1969) **call_expression** `rEncStream.WriteAscii(szNewLine)`


### CSymEngine::GetWin32StackTrace — [L1978–2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1978-L2010)

`void CSymEngine::GetWin32StackTrace(CXmlWriter& rXmlWriter, DWORD dwThreadID, HANDLE hThread, PCTSTR pszThreadStatus)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1980) **call_expression** `_T("<string>")`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1980) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1983) **call_expression** `_ultot_s(dwThreadID, szThreadID, countof(szThreadID), 10)`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1983) **call_expression** `countof(szThreadID)`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1984) **call_expression** `_T("<string>")`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1984) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szThreadID)`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1985) **call_expression** `_T("<string>")`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1985) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), pszThreadStatus)`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1986) **call_expression** `_T("<string>")`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1986) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1989) **call_expression** `GetFirstStackTraceEntry(Entry, hThread)`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1989) **init_declarator** `bContinue = GetFirstStackTraceEntry(Entry, hThread)`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1990) **while_statement** `while (bContinue)`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1992) **call_expression** `_T("<string>")`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1992) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1993) **call_expression** `_T("<string>")`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1993) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szModule)`
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1994) **call_expression** `_T("<string>")`
- [L1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1994) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szAddress)`
- [L1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1995) **call_expression** `_T("<string>")`
- [L1995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1995) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L1996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1996) **call_expression** `_T("<string>")`
- [L1996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1996) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szFunctionName)`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1997) **call_expression** `_T("<string>")`
- [L1997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1997) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szFunctionOffset)`
- [L1998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1998) **call_expression** `rXmlWriter.WriteEndElement()`
- [L1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1999) **call_expression** `_T("<string>")`
- [L1999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L1999) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szSourceFile)`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2000) **call_expression** `_T("<string>")`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2000) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2001) **call_expression** `_T("<string>")`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2001) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szLineNumber)`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2002) **call_expression** `_T("<string>")`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2002) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szLineOffset)`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2003) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2004) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2005) **assignment_expression** `bContinue = GetNextStackTraceEntry(Entry)`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2005) **call_expression** `GetNextStackTraceEntry(Entry)`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2008) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2009) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetNetStackTrace — [L2017–2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2017-L2056)

`void CSymEngine::GetNetStackTrace(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2019) **binary_expression** `m_pNetStackTrace != NULL`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2019) **call_expression** `_ASSERTE(m_pNetStackTrace != NULL)`
- [L2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2021) **init_declarator** `szTraceMsg[] = "<string>"`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2022) **init_declarator** `szInterruptedStateMsg[] = "<string>"`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2023) **init_declarator** `szActiveStateMsg[] = "<string>"`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2024) **init_declarator** `szThreadIDMsg[] = "<string>"`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2025) **init_declarator** `szThreadNameMsg[] = "<string>"`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2026) **init_declarator** `szDividerMsg[] = "<string>"`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2027) **init_declarator** `szNewLine[] = "<string>"`
- [L2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2028) **call_expression** `IsNetException()`
- [L2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2028) **conditional_expression** `IsNetException() ? szInterruptedStateMsg : szActiveStateMsg`
- [L2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2028) **init_declarator** `pszThreadStatus = IsNetException() ? szInterruptedStateMsg : szActiveStateMsg`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2032) **call_expression** `NetThunks::GetThreadInfo(dwThreadID, szThreadName, countof(szThreadName))`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2032) **call_expression** `countof(szThreadName)`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2034) **call_expression** `_ultoa_s(dwThreadID, szThreadID, countof(szThreadID), 10)`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2034) **call_expression** `countof(szThreadID)`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2036) **call_expression** `rEncStream.WriteAscii(szTraceMsg)`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2037) **call_expression** `rEncStream.WriteAscii(pszThreadStatus)`
- [L2038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2038) **if_statement** `if (*szThreadName)`
- [L2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2040) **call_expression** `rEncStream.WriteAscii(szThreadNameMsg)`
- [L2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2041) **call_expression** `rEncStream.WriteUTF8Bin(szThreadName)`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2043) **call_expression** `rEncStream.WriteAscii(szThreadIDMsg)`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2044) **call_expression** `rEncStream.WriteAscii(szThreadID)`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2045) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2046) **call_expression** `rEncStream.WriteAscii(szDividerMsg)`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2048) **call_expression** `m_pNetStackTrace->GetFirstStackTraceString(rEncStream)`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2048) **init_declarator** `bContinue = m_pNetStackTrace->GetFirstStackTraceString(rEncStream)`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2049) **while_statement** `while (bContinue)`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2051) **call_expression** `rEncStream.WriteAscii(szNewLine)`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2052) **assignment_expression** `bContinue = m_pNetStackTrace->GetNextStackTraceString(rEncStream)`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2052) **call_expression** `m_pNetStackTrace->GetNextStackTraceString(rEncStream)`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2055) **call_expression** `rEncStream.WriteAscii(szNewLine)`


### CSymEngine::GetNetStackTrace — [L2061–2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2061-L2100)

`void CSymEngine::GetNetStackTrace(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2063) **binary_expression** `m_pNetStackTrace != NULL`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2063) **call_expression** `_ASSERTE(m_pNetStackTrace != NULL)`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2065) **call_expression** `_T("<string>")`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2065) **init_declarator** `szInterruptedState[] = _T("<string>")`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2066) **call_expression** `_T("<string>")`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2066) **init_declarator** `szActiveState[] = _T("<string>")`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2067) **call_expression** `IsNetException()`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2067) **conditional_expression** `IsNetException() ? szInterruptedState : szActiveState`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2067) **init_declarator** `pszThreadStatus = IsNetException() ? szInterruptedState : szActiveState`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2069) **call_expression** `_T("<string>")`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2069) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2073) **call_expression** `NetThunks::GetThreadInfo(dwThreadID, szThreadName, countof(szThreadName))`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2073) **call_expression** `countof(szThreadName)`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2074) **call_expression** `_T("<string>")`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2074) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szThreadName)`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2076) **call_expression** `_ultot_s(dwThreadID, szThreadID, countof(szThreadID), 10)`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2076) **call_expression** `countof(szThreadID)`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2077) **call_expression** `_T("<string>")`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2077) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szThreadID)`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2078) **call_expression** `_T("<string>")`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2078) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), pszThreadStatus)`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2079) **call_expression** `_T("<string>")`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2079) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2082) **call_expression** `m_pNetStackTrace->GetFirstStackTraceEntry(Entry)`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2082) **init_declarator** `bContinue = m_pNetStackTrace->GetFirstStackTraceEntry(Entry)`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2083) **while_statement** `while (bContinue)`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2085) **call_expression** `_T("<string>")`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2085) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2086) **call_expression** `_T("<string>")`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2086) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szAssembly)`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2087) **call_expression** `_T("<string>")`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2087) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szNativeOffset)`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2088) **call_expression** `_T("<string>")`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2088) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szILOffset)`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2089) **call_expression** `_T("<string>")`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2089) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szType)`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2090) **call_expression** `_T("<string>")`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2090) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szMethod)`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2091) **call_expression** `_T("<string>")`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2091) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szSourceFile)`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2092) **call_expression** `_T("<string>")`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2092) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szLineNumber)`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2093) **call_expression** `_T("<string>")`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2093) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), Entry.m_szColumnNumber)`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2094) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2095) **assignment_expression** `bContinue = m_pNetStackTrace->GetNextStackTraceEntry(Entry)`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2095) **call_expression** `m_pNetStackTrace->GetNextStackTraceEntry(Entry)`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2098) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2099) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetWin32ThreadsList — [L2108–2148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2108-L2148)

`void CSymEngine::GetWin32ThreadsList(CUTF8EncStream& rEncStream, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2110) **if_statement** `if (! FOpenThread)`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2110) **unary_expression** `! FOpenThread`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2111) **return_statement** `return;`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2113) **init_declarator** `szSuspendedStateMsg[] = "<string>"`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2114) **init_declarator** `szRunningStateMsg[] = "<string>"`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2115) **init_declarator** `szActiveStateMsg[] = "<string>"`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2117) **call_expression** `GetCurrentThreadId()`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2117) **init_declarator** `dwCurrentThreadID = GetCurrentThreadId()`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2118) **call_expression** `GetCurrentProcessId()`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2118) **init_declarator** `dwCurrentProcessID = GetCurrentProcessId()`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2121) **call_expression** `pEnumProcess->GetThreadFirst(dwCurrentProcessID, thr)`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2121) **if_statement** `if (pEnumProcess->GetThreadFirst(dwCurrentProcessID, thr))`
- [L2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2123) **do_statement** `do`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2125) **binary_expression** `thr.m_dwThreadID == dwCurrentThreadID`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2125) **init_declarator** `bActiveThread = thr.m_dwThreadID == dwCurrentThreadID`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2126) **binary_expression** `m_pExceptionPointers != NULL`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2126) **binary_expression** `m_pExceptionPointers != NULL && bActiveThread`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2126) **if_statement** `if (m_pExceptionPointers != NULL && bActiveThread)`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2127) **continue_statement** `continue;`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2130) **if_statement** `if (bActiveThread)`
- [L2132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2132) **assignment_expression** `pszThreadStatus = szActiveStateMsg`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2133) **call_expression** `GetWin32StackTrace(rEncStream, thr.m_dwThreadID, NULL, pszThreadStatus)`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2137) **binary_expression** `THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2137) **binary_expression** `THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION \| THREAD_SUSPEND_RESUME`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2137) **call_expression** `FOpenThread(THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION \| THREAD_SUSPEND_RESUME, FALSE, thr.m_dwThreadID)`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2137) **init_declarator** `hThread = FOpenThread(THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION \| THREAD_SUSPEND_RESUME, FALSE, thr.m_dwThreadID)`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2138) **binary_expression** `hThread == NULL`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2138) **if_statement** `if (hThread == NULL)`
- [L2139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2139) **continue_statement** `continue;`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2140) **assignment_expression** `pszThreadStatus = SuspendThread(hThread) ? szSuspendedStateMsg : szRunningStateMsg`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2140) **call_expression** `SuspendThread(hThread)`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2140) **conditional_expression** `SuspendThread(hThread) ? szSuspendedStateMsg : szRunningStateMsg`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2141) **call_expression** `GetWin32StackTrace(rEncStream, thr.m_dwThreadID, hThread, pszThreadStatus)`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2142) **call_expression** `ResumeThread(hThread)`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2143) **call_expression** `CloseHandle(hThread)`
- [L2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2146) **call_expression** `pEnumProcess->GetThreadNext(dwCurrentProcessID, thr)`


### CSymEngine::GetWin32ThreadsList — [L2154–2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2154-L2193)

`void CSymEngine::GetWin32ThreadsList(CXmlWriter& rXmlWriter, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2156) **if_statement** `if (! FOpenThread)`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2156) **unary_expression** `! FOpenThread`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2157) **return_statement** `return;`
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2159) **call_expression** `_T("<string>")`
- [L2159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2159) **init_declarator** `szSuspendedState[] = _T("<string>")`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2160) **call_expression** `_T("<string>")`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2160) **init_declarator** `szRunningState[] = _T("<string>")`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2161) **call_expression** `_T("<string>")`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2161) **init_declarator** `szActiveState[] = _T("<string>")`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2163) **call_expression** `GetCurrentThreadId()`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2163) **init_declarator** `dwCurrentThreadID = GetCurrentThreadId()`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2164) **call_expression** `GetCurrentProcessId()`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2164) **init_declarator** `dwCurrentProcessID = GetCurrentProcessId()`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2167) **call_expression** `pEnumProcess->GetThreadFirst(dwCurrentProcessID, thr)`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2167) **if_statement** `if (pEnumProcess->GetThreadFirst(dwCurrentProcessID, thr))`
- [L2169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2169) **do_statement** `do`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2171) **binary_expression** `thr.m_dwThreadID == dwCurrentThreadID`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2171) **init_declarator** `bActiveThread = thr.m_dwThreadID == dwCurrentThreadID`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2172) **binary_expression** `m_pExceptionPointers != NULL`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2172) **binary_expression** `m_pExceptionPointers != NULL && bActiveThread`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2172) **if_statement** `if (m_pExceptionPointers != NULL && bActiveThread)`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2173) **continue_statement** `continue;`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2175) **if_statement** `if (bActiveThread)`
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2177) **assignment_expression** `pszThreadStatus = szActiveState`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2178) **call_expression** `GetWin32StackTrace(rXmlWriter, thr.m_dwThreadID, NULL, pszThreadStatus)`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2182) **binary_expression** `THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2182) **binary_expression** `THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION \| THREAD_SUSPEND_RESUME`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2182) **call_expression** `FOpenThread(THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION \| THREAD_SUSPEND_RESUME, FALSE, thr.m_dwThreadID)`
- [L2182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2182) **init_declarator** `hThread = FOpenThread(THREAD_GET_CONTEXT \| THREAD_QUERY_INFORMATION \| THREAD_SUSPEND_RESUME, FALSE, thr.m_dwThreadID)`
- [L2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2183) **binary_expression** `hThread == NULL`
- [L2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2183) **if_statement** `if (hThread == NULL)`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2184) **continue_statement** `continue;`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2185) **assignment_expression** `pszThreadStatus = SuspendThread(hThread) ? szSuspendedState : szRunningState`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2185) **call_expression** `SuspendThread(hThread)`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2185) **conditional_expression** `SuspendThread(hThread) ? szSuspendedState : szRunningState`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2186) **call_expression** `GetWin32StackTrace(rXmlWriter, thr.m_dwThreadID, hThread, pszThreadStatus)`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2187) **call_expression** `ResumeThread(hThread)`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2188) **call_expression** `CloseHandle(hThread)`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2191) **call_expression** `pEnumProcess->GetThreadNext(dwCurrentProcessID, thr)`


### CSymEngine::GetVersionString — [L2201–2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2201-L2230)

`BOOL CSymEngine::GetVersionString(PCTSTR pszModuleName, PTSTR pszVersionString, DWORD dwVersionStringSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2203) **binary_expression** `dwVersionStringSize == 0`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2203) **if_statement** `if (dwVersionStringSize == 0)`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2204) **return_statement** `return FALSE;`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2205) **assignment_expression** `*pszVersionString = _T("<string>")`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2205) **call_expression** `_T("<string>")`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2207) **assignment_expression** `dwSize = GetFileVersionInfoSize((PTSTR)pszModuleName, &dwHandle)`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2207) **call_expression** `GetFileVersionInfoSize((PTSTR)pszModuleName, &dwHandle)`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2207) **cast_expression** `(PTSTR)pszModuleName`
- [L2208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2208) **binary_expression** `dwSize == 0`
- [L2208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2208) **if_statement** `if (dwSize == 0)`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2209) **return_statement** `return FALSE;`
- [L2212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2212) **init_declarator** `pVersionInfo = new BYTE[dwSize]`
- [L2212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2212) **new_expression** `new BYTE[dwSize]`
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2213) **binary_expression** `pVersionInfo == NULL`
- [L2213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2213) **if_statement** `if (pVersionInfo == NULL)`
- [L2214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2214) **return_statement** `return FALSE;`
- [L2215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2215) **init_declarator** `bResult = FALSE`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2216) **call_expression** `GetFileVersionInfo((PTSTR)pszModuleName, dwHandle, dwSize, pVersionInfo)`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2216) **cast_expression** `(PTSTR)pszModuleName`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2216) **if_statement** `if (GetFileVersionInfo((PTSTR)pszModuleName, dwHandle, dwSize, pVersionInfo) && VerQueryValue(pVersionInfo, _T("<string>"), (PVOID*)&pFileVerInfo, &uLength))`
- [L2216–2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2216-L2217) **binary_expression** `GetFileVersionInfo((PTSTR)pszModuleName, dwHandle, dwSize, pVersionInfo) && VerQueryValue(pVersionInfo, _T("<string>"), (PVOID*)&pFileVerInfo, &uLength)`
- [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2217) **call_expression** `VerQueryValue(pVersionInfo, _T("<string>"), (PVOID*)&pFileVerInfo, &uLength)`
- [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2217) **call_expression** `_T("<string>")`
- [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2217) **cast_expression** `(PVOID*)&pFileVerInfo`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2219) **binary_expression** `uLength == sizeof(*pFileVerInfo)`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2219) **call_expression** `_ASSERTE(uLength == sizeof(*pFileVerInfo))`
- [L2219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2219) **sizeof_expression** `sizeof(*pFileVerInfo)`
- [L2220–2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2220-L2225) **call_expression** `_stprintf_s(pszVersionString, dwVersionStringSize, _T("<string>"), HIWORD(pFileVerInfo->dwFileVersionMS), LOWORD(pFileVerInfo->dwFileVersionMS), HIWORD(pFileVerInfo->dwFileVersionLS), LOWORD(pFileVerInfo->dwFileVersionLS))`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2221) **call_expression** `_T("<string>")`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2222) **call_expression** `HIWORD(pFileVerInfo->dwFileVersionMS)`
- [L2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2223) **call_expression** `LOWORD(pFileVerInfo->dwFileVersionMS)`
- [L2224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2224) **call_expression** `HIWORD(pFileVerInfo->dwFileVersionLS)`
- [L2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2225) **call_expression** `LOWORD(pFileVerInfo->dwFileVersionLS)`
- [L2226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2226) **assignment_expression** `bResult = TRUE`
- [L2228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2228) **delete_expression** `delete[] pVersionInfo`
- [L2229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2229) **return_statement** `return bResult;`


### CSymEngine::GetComputerIPs — [L2235–2264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2235-L2264)

`void CSymEngine::GetComputerIPs(CStrStream& rStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2238) **binary_expression** `WSAStartup(MAKEWORD(2, 0), &wd) == ERROR_SUCCESS`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2238) **call_expression** `MAKEWORD(2, 0)`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2238) **call_expression** `WSAStartup(MAKEWORD(2, 0), &wd)`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2238) **if_statement** `if (WSAStartup(MAKEWORD(2, 0), &wd) == ERROR_SUCCESS)`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2241) **binary_expression** `gethostname(szHostName, countof(szHostName)) == ERROR_SUCCESS`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2241) **call_expression** `countof(szHostName)`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2241) **call_expression** `gethostname(szHostName, countof(szHostName))`
- [L2241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2241) **if_statement** `if (gethostname(szHostName, countof(szHostName)) == ERROR_SUCCESS)`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2243) **call_expression** `gethostbyname(szHostName)`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2243) **init_declarator** `* pHostEnt = gethostbyname(szHostName)`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2244) **binary_expression** `pHostEnt != NULL`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2244) **binary_expression** `pHostEnt != NULL && pHostEnt->h_addrtype == AF_INET`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2244) **binary_expression** `pHostEnt->h_addrtype == AF_INET`
- [L2244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2244) **if_statement** `if (pHostEnt != NULL && pHostEnt->h_addrtype == AF_INET)`
- [L2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2246) **init_declarator** `dwAddrPos = 0`
- [L2247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2247) **for_statement** `for (;;)`
- [L2249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2249) **init_declarator** `*pIPAddr = pHostEnt->h_addr_list[dwAddrPos]`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2250) **binary_expression** `pIPAddr == NULL`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2250) **if_statement** `if (pIPAddr == NULL)`
- [L2251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2251) **break_statement** `break;`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2253) **call_expression** `CopyMemory(&sin_addr, pIPAddr, pHostEnt->h_length)`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2254) **call_expression** `inet_ntoa(sin_addr)`
- [L2254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2254) **init_declarator** `* pszIPAddrA = inet_ntoa(sin_addr)`
- [L2255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2255) **if_statement** `if (dwAddrPos)`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2256) **binary_expression** `rStream << _T("<string>")`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2256) **call_expression** `_T("<string>")`
- [L2257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2257) **binary_expression** `rStream << pszIPAddrA`
- [L2258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2258) **update_expression** `++dwAddrPos`
- [L2262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2262) **call_expression** `WSACleanup()`


### CSymEngine::GetComputerIPs — [L2269–2274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2269-L2274)

`void CSymEngine::GetComputerIPs(CUTF8EncStream& rEncStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2271) **init_declarator** `Stream(256)`
- [L2272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2272) **call_expression** `GetComputerIPs(Stream)`
- [L2273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2273) **call_expression** `rEncStream.WriteUTF8Bin(Stream)`


### CSymEngine::GetComputerIPs — [L2279–2315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2279-L2315)

`void CSymEngine::GetComputerIPs(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2282) **binary_expression** `WSAStartup(MAKEWORD(2, 0), &wd) == ERROR_SUCCESS`
- [L2282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2282) **call_expression** `MAKEWORD(2, 0)`
- [L2282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2282) **call_expression** `WSAStartup(MAKEWORD(2, 0), &wd)`
- [L2282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2282) **if_statement** `if (WSAStartup(MAKEWORD(2, 0), &wd) == ERROR_SUCCESS)`
- [L2285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2285) **binary_expression** `gethostname(szHostName, countof(szHostName)) == ERROR_SUCCESS`
- [L2285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2285) **call_expression** `countof(szHostName)`
- [L2285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2285) **call_expression** `gethostname(szHostName, countof(szHostName))`
- [L2285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2285) **if_statement** `if (gethostname(szHostName, countof(szHostName)) == ERROR_SUCCESS)`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2287) **call_expression** `gethostbyname(szHostName)`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2287) **init_declarator** `* pHostEnt = gethostbyname(szHostName)`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2288) **binary_expression** `pHostEnt != NULL`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2288) **binary_expression** `pHostEnt != NULL && pHostEnt->h_addrtype == AF_INET`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2288) **binary_expression** `pHostEnt->h_addrtype == AF_INET`
- [L2288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2288) **if_statement** `if (pHostEnt != NULL && pHostEnt->h_addrtype == AF_INET)`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2290) **call_expression** `_T("<string>")`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2290) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2291) **init_declarator** `dwAddrPos = 0`
- [L2292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2292) **for_statement** `for (;;)`
- [L2294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2294) **init_declarator** `*pIPAddr = pHostEnt->h_addr_list[dwAddrPos]`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2295) **binary_expression** `pIPAddr == NULL`
- [L2295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2295) **if_statement** `if (pIPAddr == NULL)`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2296) **break_statement** `break;`
- [L2298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2298) **call_expression** `CopyMemory(&sin_addr, pIPAddr, pHostEnt->h_length)`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2299) **call_expression** `inet_ntoa(sin_addr)`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2299) **init_declarator** `* pszIPAddrA = inet_ntoa(sin_addr)`
- [L2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2302) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszIPAddrA, -1, szIPAddr, countof(szIPAddr))`
- [L2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2302) **call_expression** `countof(szIPAddr)`
- [L2303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2303) **init_declarator** `pszIPAddr = szIPAddr`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2305) **init_declarator** `pszIPAddr = pszIPAddrA`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2307) **call_expression** `_T("<string>")`
- [L2307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2307) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), pszIPAddr)`
- [L2308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2308) **update_expression** `++dwAddrPos`
- [L2310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2310) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2313) **call_expression** `WSACleanup()`


### CSymEngine::GetDateTime — [L2321–2330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2321-L2330)

`void CSymEngine::GetDateTime(PTSTR pszDateTime, DWORD dwDateTimeSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2323) **binary_expression** `dwDateTimeSize > 0`
- [L2323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2323) **call_expression** `_ASSERTE(dwDateTimeSize > 0)`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2325) **call_expression** `MAKELANGID(LANG_ENGLISH, SUBLANG_ENGLISH_US)`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2325) **call_expression** `MAKELCID(MAKELANGID(LANG_ENGLISH, SUBLANG_ENGLISH_US), SORT_DEFAULT)`
- [L2325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2325) **init_declarator** `lcidEnglishUS = MAKELCID(MAKELANGID(LANG_ENGLISH, SUBLANG_ENGLISH_US), SORT_DEFAULT)`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2326) **binary_expression** `LOCALE_USE_CP_ACP \| DATE_LONGDATE`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2326) **binary_expression** `LOCALE_USE_CP_ACP \| DATE_LONGDATE \| LOCALE_NOUSEROVERRIDE`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2326) **call_expression** `GetDateFormat(lcidEnglishUS, LOCALE_USE_CP_ACP \| DATE_LONGDATE \| LOCALE_NOUSEROVERRIDE, &m_DateTime, NULL, pszDateTime, dwDateTimeSize)`
- [L2326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2326) **init_declarator** `dwOutputSize = GetDateFormat(lcidEnglishUS, LOCALE_USE_CP_ACP \| DATE_LONGDATE \| LOCALE_NOUSEROVERRIDE, &m_DateTime, NULL, pszDateTime, dwDateTimeSize)`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2327) **binary_expression** `dwOutputSize < dwDateTimeSize`
- [L2327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2327) **if_statement** `if (dwOutputSize < dwDateTimeSize)`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2328) **assignment_expression** `pszDateTime[dwOutputSize - 1] = _T("<string>")`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2328) **binary_expression** `dwOutputSize - 1`
- [L2328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2328) **call_expression** `_T("<string>")`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2329) **binary_expression** `LOCALE_USE_CP_ACP \| LOCALE_NOUSEROVERRIDE`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2329) **binary_expression** `dwDateTimeSize - dwOutputSize`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2329) **binary_expression** `pszDateTime + dwOutputSize`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2329) **call_expression** `GetTimeFormat(lcidEnglishUS, LOCALE_USE_CP_ACP \| LOCALE_NOUSEROVERRIDE, &m_DateTime, NULL, pszDateTime + dwOutputSize, dwDateTimeSize - dwOutputSize)`


### CSymEngine::GetTimeStamp — [L2336–2344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2336-L2344)

`void CSymEngine::GetTimeStamp(PTSTR pszTimeStamp, DWORD dwTimeStampSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2339) **call_expression** `SystemTimeToFileTime(&m_DateTime, &ftime)`
- [L2341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2341) **assignment_expression** `uint.LowPart = ftime.dwLowDateTime`
- [L2342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2342) **assignment_expression** `uint.HighPart = ftime.dwHighDateTime`
- [L2343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2343) **call_expression** `_ui64tot_s(uint.QuadPart, pszTimeStamp, dwTimeStampSize, 10)`


### CSymEngine::GetErrorInfo — [L2552–2601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2552-L2601)

`BOOL CSymEngine::GetErrorInfo(CXmlWriter& rXmlWriter, CNetStackTrace* pNetStackTrace, gcroot<Exception^> exception, DWORD dwNestedErrorLevel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2552) **binary_expression** `Exception^`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2554) **binary_expression** `dwNestedErrorLevel >= MAX_INNER_ERROR_COUNT`
- [L2554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2554) **if_statement** `if (dwNestedErrorLevel >= MAX_INNER_ERROR_COUNT)`
- [L2555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2555) **return_statement** `return FALSE;`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2557) **binary_expression** `pNetStackTrace != NULL`
- [L2557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2557) **call_expression** `_ASSERTE(pNetStackTrace != NULL)`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2559) **call_expression** `pNetStackTrace->GetErrorInfo(ErrorInfo)`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2559) **if_statement** `if (! pNetStackTrace->GetErrorInfo(ErrorInfo))`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2559) **unary_expression** `! pNetStackTrace->GetErrorInfo(ErrorInfo)`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2560) **return_statement** `return FALSE;`
- [L2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2562) **binary_expression** `dwNestedErrorLevel == 0`
- [L2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2562) **if_statement** `if (dwNestedErrorLevel == 0)`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2563) **call_expression** `_T("<string>")`
- [L2563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2563) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), _T("<string>"))`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2564) **call_expression** `_T("<string>")`
- [L2564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2564) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2565) **call_expression** `_T("<string>")`
- [L2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2565) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szException)`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2566) **call_expression** `_T("<string>")`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2566) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szMessage)`
- [L2567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2567) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2568) **binary_expression** `dwNestedErrorLevel == 0`
- [L2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2568) **if_statement** `if (dwNestedErrorLevel == 0)`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2570) **call_expression** `_T("<string>")`
- [L2570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2570) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2571) **call_expression** `_T("<string>")`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2571) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szProcessName)`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2572) **call_expression** `_T("<string>")`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2572) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szProcessID)`
- [L2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2573) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2574) **call_expression** `_T("<string>")`
- [L2574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2574) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2575) **call_expression** `_T("<string>")`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2575) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szAppDomainName)`
- [L2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2576) **call_expression** `_T("<string>")`
- [L2576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2576) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szAppDomainID)`
- [L2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2577) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2579) **call_expression** `_T("<string>")`
- [L2579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2579) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szAssembly)`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2580) **call_expression** `_T("<string>")`
- [L2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2580) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szNativeOffset)`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2581) **call_expression** `_T("<string>")`
- [L2581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2581) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szILOffset)`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2582) **call_expression** `_T("<string>")`
- [L2582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2582) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szType)`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2583) **call_expression** `_T("<string>")`
- [L2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2583) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szMethod)`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2584) **call_expression** `_T("<string>")`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2584) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szSourceFile)`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2585) **call_expression** `_T("<string>")`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2585) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szLineNumber)`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2586) **call_expression** `_T("<string>")`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2586) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ErrorInfo.m_szColumnNumber)`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2588) **call_expression** `NetThunks::IsNull(exception)`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2588) **if_statement** `if (! NetThunks::IsNull(exception))`
- [L2588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2588) **unary_expression** `! NetThunks::IsNull(exception)`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2590) **assignment_expression** `exception = NetThunks::GetInnerException(exception)`
- [L2590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2590) **call_expression** `NetThunks::GetInnerException(exception)`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2591) **call_expression** `NetThunks::IsNull(exception)`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2591) **if_statement** `if (! NetThunks::IsNull(exception))`
- [L2591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2591) **unary_expression** `! NetThunks::IsNull(exception)`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2593) **call_expression** `_T("<string>")`
- [L2593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2593) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2595) **binary_expression** `dwNestedErrorLevel + 1`
- [L2595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2595) **call_expression** `GetErrorInfo(rXmlWriter, &NetStackTrace, exception, dwNestedErrorLevel + 1)`
- [L2596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2596) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2600) **return_statement** `return TRUE;`


### CSymEngine::GetRegistersInfo — [L2654–2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2654-L2698)

`void CSymEngine::GetRegistersInfo(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2656) **binary_expression** `m_pExceptionPointers != NULL`
- [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2656) **call_expression** `_ASSERTE(m_pExceptionPointers != NULL)`
- [L2658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2658) **call_expression** `GetRegistersValues(RegVals)`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2659) **call_expression** `_T("<string>")`
- [L2659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2659) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2661) **call_expression** `_T("<string>")`
- [L2661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2661) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEax)`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2662) **call_expression** `_T("<string>")`
- [L2662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2662) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEbx)`
- [L2663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2663) **call_expression** `_T("<string>")`
- [L2663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2663) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEcx)`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2664) **call_expression** `_T("<string>")`
- [L2664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2664) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEdx)`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2665) **call_expression** `_T("<string>")`
- [L2665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2665) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEsi)`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2666) **call_expression** `_T("<string>")`
- [L2666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2666) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEdi)`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2667) **call_expression** `_T("<string>")`
- [L2667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2667) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEsp)`
- [L2668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2668) **call_expression** `_T("<string>")`
- [L2668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2668) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEbp)`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2669) **call_expression** `_T("<string>")`
- [L2669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2669) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEip)`
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2670) **call_expression** `_T("<string>")`
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2670) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegCs)`
- [L2671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2671) **call_expression** `_T("<string>")`
- [L2671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2671) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegDs)`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2672) **call_expression** `_T("<string>")`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2672) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegSs)`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2673) **call_expression** `_T("<string>")`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2673) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegEs)`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2674) **call_expression** `_T("<string>")`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2674) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegFs)`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2675) **call_expression** `_T("<string>")`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2675) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegGs)`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2676) **call_expression** `_T("<string>")`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2676) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEFlags)`
- [L2678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2678) **call_expression** `_T("<string>")`
- [L2678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2678) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRax)`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2679) **call_expression** `_T("<string>")`
- [L2679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2679) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRbx)`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2680) **call_expression** `_T("<string>")`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2680) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRcx)`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2681) **call_expression** `_T("<string>")`
- [L2681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2681) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRdx)`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2682) **call_expression** `_T("<string>")`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2682) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRsi)`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2683) **call_expression** `_T("<string>")`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2683) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRdi)`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2684) **call_expression** `_T("<string>")`
- [L2684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2684) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRsp)`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2685) **call_expression** `_T("<string>")`
- [L2685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2685) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRbp)`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2686) **call_expression** `_T("<string>")`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2686) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szRip)`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2687) **call_expression** `_T("<string>")`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2687) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegCs)`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2688) **call_expression** `_T("<string>")`
- [L2688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2688) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegDs)`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2689) **call_expression** `_T("<string>")`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2689) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegSs)`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2690) **call_expression** `_T("<string>")`
- [L2690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2690) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegEs)`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2691) **call_expression** `_T("<string>")`
- [L2691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2691) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegFs)`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2692) **call_expression** `_T("<string>")`
- [L2692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2692) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szSegGs)`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2693) **call_expression** `_T("<string>")`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2693) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), RegVals.m_szEFlags)`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2697) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetSysErrorInfo — [L2703–2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2703-L2712)

`void CSymEngine::GetSysErrorInfo(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2706) **call_expression** `GetSysErrorInfo(SysErrorInfo)`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2707) **call_expression** `_T("<string>")`
- [L2707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2707) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2708) **call_expression** `_T("<string>")`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2708) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), SysErrorInfo.m_szErrorCode)`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2709) **call_expression** `_T("<string>")`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2709) **conditional_expression** `SysErrorInfo.m_pszMessageBuffer ? SysErrorInfo.m_pszMessageBuffer : _T("<string>")`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2709) **init_declarator** `pszMessageBuffer = SysErrorInfo.m_pszMessageBuffer ? SysErrorInfo.m_pszMessageBuffer : _T("<string>")`
- [L2710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2710) **call_expression** `_T("<string>")`
- [L2710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2710) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), pszMessageBuffer)`
- [L2711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2711) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetComErrorInfo — [L2717–2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2717-L2727)

`void CSymEngine::GetComErrorInfo(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2720) **call_expression** `GetComErrorInfo(ComErrorInfo)`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2721) **call_expression** `_T("<string>")`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2721) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2722) **call_expression** `_T("<string>")`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2722) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ComErrorInfo.m_strDescription)`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2723) **call_expression** `_T("<string>")`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2723) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ComErrorInfo.m_strHelpFile)`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2724) **call_expression** `_T("<string>")`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2724) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ComErrorInfo.m_strSource)`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2725) **call_expression** `_T("<string>")`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2725) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), ComErrorInfo.m_strGuid)`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2726) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetCpusInfo — [L2732–2754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2732-L2754)

`void CSymEngine::GetCpusInfo(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2735) **call_expression** `GetCpusInfo(CpusInfo)`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2736) **call_expression** `_T("<string>")`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2736) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2738) **call_expression** `_ultot_s(CpusInfo.m_dwNumCpus, szNumCpus, countof(szNumCpus), 10)`
- [L2738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2738) **call_expression** `countof(szNumCpus)`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2739) **call_expression** `_T("<string>")`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2739) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), szNumCpus)`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2740) **call_expression** `_T("<string>")`
- [L2740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2740) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), CpusInfo.m_pszCpuArch)`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2741) **binary_expression** `dwCpuNum < CpusInfo.m_dwNumCpus`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2741) **for_statement** `for (DWORD dwCpuNum = 0; dwCpuNum < CpusInfo.m_dwNumCpus; ++dwCpuNum)`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2741) **init_declarator** `dwCpuNum = 0`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2741) **update_expression** `++dwCpuNum`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2744) **call_expression** `GetCpuInfo(dwCpuNum, CpuInfo)`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2744) **if_statement** `if (GetCpuInfo(dwCpuNum, CpuInfo))`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2746) **call_expression** `_T("<string>")`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2746) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2747) **call_expression** `_T("<string>")`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2747) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), CpuInfo.m_szCpuId)`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2748) **call_expression** `_T("<string>")`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2748) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), CpuInfo.m_szCpuSpeed)`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2749) **call_expression** `_T("<string>")`
- [L2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2749) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), CpuInfo.m_szCpuDescription)`
- [L2750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2750) **call_expression** `rXmlWriter.WriteEndElement()`
- [L2753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2753) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetOsInfo — [L2759–2771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2759-L2771)

`void CSymEngine::GetOsInfo(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2762) **call_expression** `GetOsInfo(OsInfo)`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2763) **call_expression** `_T("<string>")`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2763) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2764) **call_expression** `_T("<string>")`
- [L2764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2764) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), OsInfo.m_pszWinVersion)`
- [L2765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2765) **call_expression** `_T("<string>")`
- [L2765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2765) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), OsInfo.m_szSPVersion)`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2766) **call_expression** `_T("<string>")`
- [L2766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2766) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), OsInfo.m_szBuildNumber)`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2768) **call_expression** `_T("<string>")`
- [L2768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2768) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), OsInfo.m_szNetVersion)`
- [L2770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2770) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::GetMemInfo — [L2776–2787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2776-L2787)

`void CSymEngine::GetMemInfo(CXmlWriter& rXmlWriter)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2779) **call_expression** `GetMemInfo(MemInfo)`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2780) **call_expression** `_T("<string>")`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2780) **call_expression** `rXmlWriter.WriteStartElement(_T("<string>"))`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2781) **call_expression** `_T("<string>")`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2781) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), MemInfo.m_szMemoryLoad)`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2782) **call_expression** `_T("<string>")`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2782) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), MemInfo.m_szTotalPhys)`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2783) **call_expression** `_T("<string>")`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2783) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), MemInfo.m_szAvailPhys)`
- [L2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2784) **call_expression** `_T("<string>")`
- [L2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2784) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), MemInfo.m_szTotalPageFile)`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2785) **call_expression** `_T("<string>")`
- [L2785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2785) **call_expression** `rXmlWriter.WriteElementString(_T("<string>"), MemInfo.m_szAvailPageFile)`
- [L2786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2786) **call_expression** `rXmlWriter.WriteEndElement()`


### CSymEngine::AddFileToArchive — [L2911–2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2911-L2961)

`BOOL CSymEngine::AddFileToArchive(zipFile hZipFile, PCTSTR pszFilePath, PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2916) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszFileName, -1, szFileNameA, countof(szFileNameA), NULL, NULL)`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2916) **call_expression** `countof(szFileNameA)`
- [L2917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2917) **assignment_expression** `pszFileNameA = szFileNameA`
- [L2919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2919) **assignment_expression** `pszFileNameA = pszFileName`
- [L2921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2921) **init_declarator** `bResult = FALSE`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2922) **binary_expression** `FILE_SHARE_READ \| FILE_SHARE_WRITE`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2922) **call_expression** `CreateFile(pszFilePath, GENERIC_READ, FILE_SHARE_READ \| FILE_SHARE_WRITE, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L2922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2922) **init_declarator** `hFile = CreateFile(pszFilePath, GENERIC_READ, FILE_SHARE_READ \| FILE_SHARE_WRITE, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2923) **binary_expression** `hFile != INVALID_HANDLE_VALUE`
- [L2923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2923) **if_statement** `if (hFile != INVALID_HANDLE_VALUE)`
- [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2925) **call_expression** `GetFileSize(hFile, NULL)`
- [L2925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2925) **init_declarator** `dwFileSize = GetFileSize(hFile, NULL)`
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2926) **call_expression** `min(dwFileSize, g_dwMaxBufferSize)`
- [L2926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2926) **init_declarator** `dwBufferSize = min(dwFileSize, g_dwMaxBufferSize)`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2927) **init_declarator** `pFileBuffer = new BYTE[dwBufferSize]`
- [L2927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2927) **new_expression** `new BYTE[dwBufferSize]`
- [L2928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2928) **if_statement** `if (pFileBuffer)`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2930) **binary_expression** `zipOpenNewFileInZip(hZipFile, pszFileNameA, NULL, NULL, 0, NULL, 0, NULL, Z_DEFLATED, Z_BEST_COMPRESSION) == Z_OK`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2930) **call_expression** `zipOpenNewFileInZip(hZipFile, pszFileNameA, NULL, NULL, 0, NULL, 0, NULL, Z_DEFLATED, Z_BEST_COMPRESSION)`
- [L2930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2930) **if_statement** `if (zipOpenNewFileInZip(hZipFile, pszFileNameA, NULL, NULL, 0, NULL, 0, NULL, Z_DEFLATED, Z_BEST_COMPRESSION) == Z_OK)`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2932) **assignment_expression** `bResult = TRUE`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2933) **for_statement** `for (;;)`
- [L2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2935) **init_declarator** `dwProcessedNumber = 0`
- [L2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2936) **assignment_expression** `bResult = ReadFile(hFile, pFileBuffer, dwBufferSize, &dwProcessedNumber, NULL)`
- [L2936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2936) **call_expression** `ReadFile(hFile, pFileBuffer, dwBufferSize, &dwProcessedNumber, NULL)`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2937) **binary_expression** `! bResult \|\| dwProcessedNumber == 0`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2937) **binary_expression** `dwProcessedNumber == 0`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2937) **if_statement** `if (! bResult \|\| dwProcessedNumber == 0)`
- [L2937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2937) **unary_expression** `! bResult`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2938) **break_statement** `break;`
- [L2939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2939) **assignment_expression** `bResult = zipWriteInFileInZip(hZipFile, pFileBuffer, dwProcessedNumber) == Z_OK`
- [L2939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2939) **binary_expression** `zipWriteInFileInZip(hZipFile, pFileBuffer, dwProcessedNumber) == Z_OK`
- [L2939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2939) **call_expression** `zipWriteInFileInZip(hZipFile, pFileBuffer, dwProcessedNumber)`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2940) **if_statement** `if (! bResult)`
- [L2940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2940) **unary_expression** `! bResult`
- [L2941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2941) **break_statement** `break;`
- [L2943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2943) **binary_expression** `zipCloseFileInZip(hZipFile) != Z_OK`
- [L2943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2943) **call_expression** `zipCloseFileInZip(hZipFile)`
- [L2943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2943) **if_statement** `if (zipCloseFileInZip(hZipFile) != Z_OK)`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2944) **assignment_expression** `bResult = FALSE`
- [L2946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2946) **delete_expression** `delete[] pFileBuffer`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2948) **call_expression** `CloseHandle(hFile)`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2952) **call_expression** `GetLastError()`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2952) **init_declarator** `dwLastError = GetLastError()`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2953) **binary_expression** `dwLastError == ERROR_FILE_NOT_FOUND`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2953) **if_statement** `if (dwLastError == ERROR_FILE_NOT_FOUND \|\| dwLastError == ERROR_PATH_NOT_FOUND \|\| GetFileAttributes(pszFilePath) == INVALID_FILE_ATTRIBUTES)`
- [L2953–2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2953-L2954) **binary_expression** `dwLastError == ERROR_FILE_NOT_FOUND \|\| dwLastError == ERROR_PATH_NOT_FOUND`
- [L2953–2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2953-L2955) **binary_expression** `dwLastError == ERROR_FILE_NOT_FOUND \|\| dwLastError == ERROR_PATH_NOT_FOUND \|\| GetFileAttributes(pszFilePath) == INVALID_FILE_ATTRIBUTES`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2954) **binary_expression** `dwLastError == ERROR_PATH_NOT_FOUND`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2955) **binary_expression** `GetFileAttributes(pszFilePath) == INVALID_FILE_ATTRIBUTES`
- [L2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2955) **call_expression** `GetFileAttributes(pszFilePath)`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2957) **assignment_expression** `bResult = TRUE`
- [L2960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2960) **return_statement** `return bResult;`


### CSymEngine::WriteDump — [L2967–2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2967-L2992)

`BOOL CSymEngine::WriteDump(PCTSTR pszFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2969) **binary_expression** `FMiniDumpWriteDump != NULL`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2969) **call_expression** `_ASSERTE(FMiniDumpWriteDump != NULL)`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2970) **binary_expression** `FMiniDumpWriteDump == NULL`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2970) **if_statement** `if (FMiniDumpWriteDump == NULL)`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2971) **return_statement** `return FALSE;`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2972) **call_expression** `CreateFile(pszFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2972) **init_declarator** `hFile = CreateFile(pszFileName, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL)`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2973) **binary_expression** `hFile == INVALID_HANDLE_VALUE`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2973) **if_statement** `if (hFile == INVALID_HANDLE_VALUE)`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2974) **return_statement** `return FALSE;`
- [L2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2975) **call_expression** `GetCurrentProcess()`
- [L2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2975) **init_declarator** `hProcess = GetCurrentProcess()`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2976) **call_expression** `GetCurrentProcessId()`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2976) **init_declarator** `dwProcessID = GetCurrentProcessId()`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2978) **binary_expression** `m_pExceptionPointers != NULL`
- [L2978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2978) **if_statement** `if (m_pExceptionPointers != NULL)`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2981) **assignment_expression** `ExInfo.ThreadId = GetCurrentThreadId()`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2981) **call_expression** `GetCurrentThreadId()`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2982) **assignment_expression** `ExInfo.ExceptionPointers = m_pExceptionPointers`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2983) **assignment_expression** `ExInfo.ClientPointers = TRUE`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2984) **assignment_expression** `bResult = FMiniDumpWriteDump(hProcess, dwProcessID, hFile, g_eDumpType, &ExInfo, NULL, NULL)`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2984) **call_expression** `FMiniDumpWriteDump(hProcess, dwProcessID, hFile, g_eDumpType, &ExInfo, NULL, NULL)`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2987) **assignment_expression** `bResult = FMiniDumpWriteDump(hProcess, dwProcessID, hFile, g_eDumpType, NULL, NULL, NULL)`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2987) **call_expression** `FMiniDumpWriteDump(hProcess, dwProcessID, hFile, g_eDumpType, NULL, NULL, NULL)`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2988) **call_expression** `CloseHandle(hFile)`
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2989) **if_statement** `if (! bResult)`
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2989) **unary_expression** `! bResult`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2990) **call_expression** `DeleteFile(pszFileName)`
- [L2991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L2991) **return_statement** `return bResult;`


### CSymEngine::WriteReportFiles — [L3000–3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3000-L3029)

`BOOL CSymEngine::WriteReportFiles(PCTSTR pszFolderName, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3002) **call_expression** `GetLogFileExtension()`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3002) **init_declarator** `pszLogExtension = GetLogFileExtension()`
- [L3003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3003) **binary_expression** `pszLogExtension == NULL`
- [L3003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3003) **if_statement** `if (pszLogExtension == NULL)`
- [L3004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3004) **return_statement** `return FALSE;`
- [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3006) **call_expression** `_T("<string>")`
- [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3006) **call_expression** `_stprintf_s(szLogFileName, countof(szLogFileName), _T("<string>"), pszLogExtension)`
- [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3006) **call_expression** `countof(szLogFileName)`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3008) **call_expression** `PathCombine(szFullLogFileName, pszFolderName, szLogFileName)`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3009) **call_expression** `WriteLog(szFullLogFileName, pEnumProcess)`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3009) **if_statement** `if (! WriteLog(szFullLogFileName, pEnumProcess))`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3009) **unary_expression** `! WriteLog(szFullLogFileName, pEnumProcess)`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3010) **return_statement** `return FALSE;`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3012) **binary_expression** `g_eDumpType != MiniDumpNoDump`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3012) **if_statement** `if (g_eDumpType != MiniDumpNoDump)`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3015) **call_expression** `PathCombine(szFullDumpFileName, pszFolderName, _T("<string>"))`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3015) **call_expression** `_T("<string>")`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3016) **binary_expression** `FMiniDumpWriteDump != NULL`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3016) **binary_expression** `FMiniDumpWriteDump != NULL && ! WriteDump(szFullDumpFileName)`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3016) **call_expression** `WriteDump(szFullDumpFileName)`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3016) **if_statement** `if (FMiniDumpWriteDump != NULL && ! WriteDump(szFullDumpFileName))`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3016) **unary_expression** `! WriteDump(szFullDumpFileName)`
- [L3017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3017) **return_statement** `return FALSE;`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3020) **if_statement** `if (m_pScreenShot)`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3023) **call_expression** `PathCombine(szFullScreenShotFileName, pszFolderName, _T("<string>"))`
- [L3023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3023) **call_expression** `_T("<string>")`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3024) **call_expression** `m_pScreenShot->WriteScreenShot(szFullScreenShotFileName)`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3024) **if_statement** `if (! m_pScreenShot->WriteScreenShot(szFullScreenShotFileName))`
- [L3024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3024) **unary_expression** `! m_pScreenShot->WriteScreenShot(szFullScreenShotFileName)`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3025) **return_statement** `return FALSE;`
- [L3028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3028) **return_statement** `return TRUE;`


### CSymEngine::ArchiveReportFiles — [L3036–3093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3036-L3093)

`BOOL CSymEngine::ArchiveReportFiles(PCTSTR pszReportFolder, PCTSTR pszArchiveFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3041) **call_expression** `WideCharToMultiByte(CP_ACP, 0, pszArchiveFileName, -1, szArchiveFileNameA, countof(szArchiveFileNameA), NULL, NULL)`
- [L3041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3041) **call_expression** `countof(szArchiveFileNameA)`
- [L3042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3042) **assignment_expression** `pszArchiveFileNameA = szArchiveFileNameA`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3044) **assignment_expression** `pszArchiveFileNameA = pszArchiveFileName`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3046) **call_expression** `zipOpen(pszArchiveFileNameA, APPEND_STATUS_CREATE)`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3046) **init_declarator** `hZipFile = zipOpen(pszArchiveFileNameA, APPEND_STATUS_CREATE)`
- [L3047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3047) **if_statement** `if (! hZipFile)`
- [L3047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3047) **unary_expression** `! hZipFile`
- [L3048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3048) **return_statement** `return FALSE;`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3050) **init_declarator** `bResult = TRUE`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3052) **call_expression** `PathCombine(szFindFileTemplate, pszReportFolder, _T("<string>"))`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3052) **call_expression** `_T("<string>")`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3054) **call_expression** `FindFirstFile(szFindFileTemplate, &FindData)`
- [L3054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3054) **init_declarator** `hFindFile = FindFirstFile(szFindFileTemplate, &FindData)`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3055) **binary_expression** `hFindFile != INVALID_HANDLE_VALUE`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3055) **if_statement** `if (hFindFile != INVALID_HANDLE_VALUE)`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3057) **init_declarator** `bMore = TRUE`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3058) **while_statement** `while (bMore)`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3060) **binary_expression** `(FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) == 0`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3060) **binary_expression** `FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3060) **if_statement** `if ((FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) == 0)`
- [L3063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3063) **call_expression** `PathCombine(szFilePath, pszReportFolder, FindData.cFileName)`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3064) **assignment_expression** `bResult = AddFileToArchive(hZipFile, szFilePath, FindData.cFileName)`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3064) **call_expression** `AddFileToArchive(hZipFile, szFilePath, FindData.cFileName)`
- [L3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3065) **if_statement** `if (! bResult)`
- [L3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3065) **unary_expression** `! bResult`
- [L3066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3066) **break_statement** `break;`
- [L3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3068) **assignment_expression** `bMore = FindNextFile(hFindFile, &FindData)`
- [L3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3068) **call_expression** `FindNextFile(hFindFile, &FindData)`
- [L3070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3070) **call_expression** `FindClose(hFindFile)`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3073) **if_statement** `if (bResult)`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3075) **call_expression** `g_arrLogLinks.GetCount()`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3075) **init_declarator** `nFileCount = g_arrLogLinks.GetCount()`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3076) **binary_expression** `nFilePos < nFileCount`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3076) **for_statement** `for (size_t nFilePos = 0; nFilePos < nFileCount; ++nFilePos)`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3076) **init_declarator** `nFilePos = 0`
- [L3076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3076) **update_expression** `++nFilePos`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3078) **init_declarator** `* pLogLink = g_arrLogLinks[nFilePos]`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3079) **call_expression** `pLogLink->GetLogFileName()`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3079) **init_declarator** `pszFilePath = pLogLink->GetLogFileName()`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3080) **call_expression** `PathFindFileName(pszFilePath)`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3080) **init_declarator** `pszFileName = PathFindFileName(pszFilePath)`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3081) **binary_expression** `pszFileName != NULL`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3081) **call_expression** `_ASSERTE(pszFileName != NULL)`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3082) **assignment_expression** `bResult = AddFileToArchive(hZipFile, pszFilePath, pszFileName)`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3082) **call_expression** `AddFileToArchive(hZipFile, pszFilePath, pszFileName)`
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3083) **if_statement** `if (! bResult)`
- [L3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3083) **unary_expression** `! bResult`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3084) **break_statement** `break;`
- [L3088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3088) **binary_expression** `zipClose(hZipFile, NULL) != ZIP_OK`
- [L3088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3088) **call_expression** `zipClose(hZipFile, NULL)`
- [L3088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3088) **if_statement** `if (zipClose(hZipFile, NULL) != ZIP_OK)`
- [L3089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3089) **assignment_expression** `bResult = FALSE`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3090) **if_statement** `if (! bResult)`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3090) **unary_expression** `! bResult`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3091) **call_expression** `DeleteFile(pszArchiveFileName)`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3092) **return_statement** `return bResult;`


### CSymEngine::WriteReportArchive — [L3101–3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3101-L3109)

`BOOL CSymEngine::WriteReportArchive(PCTSTR pszArchiveFileName, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3104) **call_expression** `CreateTempFolder(szTempPath, countof(szTempPath))`
- [L3104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3104) **call_expression** `countof(szTempPath)`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3105) **call_expression** `WriteReportFiles(szTempPath, pEnumProcess)`
- [L3105–3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3105-L3106) **binary_expression** `WriteReportFiles(szTempPath, pEnumProcess) && ArchiveReportFiles(szTempPath, pszArchiveFileName)`
- [L3105–3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3105-L3106) **init_declarator** `bResult = WriteReportFiles(szTempPath, pEnumProcess) && ArchiveReportFiles(szTempPath, pszArchiveFileName)`
- [L3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3106) **call_expression** `ArchiveReportFiles(szTempPath, pszArchiveFileName)`
- [L3107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3107) **call_expression** `DeleteFolder(szTempPath)`
- [L3108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3108) **return_statement** `return bResult;`


### CSymEngine::GetReportFileName — [L3116–3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3116-L3132)

`void CSymEngine::GetReportFileName(PCTSTR pszExtension, PTSTR pszFileName, DWORD dwBufferSize) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3118) **binary_expression** `pszExtension == NULL`
- [L3118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3118) **if_statement** `if (pszExtension == NULL)`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3119) **assignment_expression** `pszExtension = _T("<string>")`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3119) **call_expression** `_T("<string>")`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3120) **call_expression** `GetCanonicalAppName(pszFileName, dwBufferSize, FALSE)`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3120) **init_declarator** `nFileNameLen = GetCanonicalAppName(pszFileName, dwBufferSize, FALSE)`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3121) **binary_expression** `nFileNameLen + 1`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3121) **binary_expression** `nFileNameLen + 1 < dwBufferSize`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3121) **binary_expression** `nFileNameLen > 0`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3121) **binary_expression** `nFileNameLen > 0 && nFileNameLen + 1 < dwBufferSize`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3121) **if_statement** `if (nFileNameLen > 0 && nFileNameLen + 1 < dwBufferSize)`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3123) **assignment_expression** `pszFileName[nFileNameLen++] = _T("<string>")`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3123) **call_expression** `_T("<string>")`
- [L3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3123) **update_expression** `nFileNameLen++`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3124) **assignment_expression** `pszFileName[nFileNameLen] = _T("<string>")`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3124) **call_expression** `_T("<string>")`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3126) **binary_expression** `dwBufferSize - nFileNameLen`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3126) **binary_expression** `pszFileName + nFileNameLen`
- [L3126–3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3126-L3131) **call_expression** `_stprintf_s(pszFileName + nFileNameLen, dwBufferSize - nFileNameLen, _T("<string>"), m_pExceptionPointers != NULL ? _T("<string>") : _T("<string>"), m_DateTime.wYear % 100, m_DateTime.wMonth, m_DateTime.wDay, m_DateTime.wHour, m_DateTime.wMinute, m_DateTime.wSecond, pszExtension)`
- [L3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3127) **call_expression** `_T("<string>")`
- [L3128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3128) **binary_expression** `m_pExceptionPointers != NULL`
- [L3128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3128) **call_expression** `_T("<string>")`
- [L3128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3128) **conditional_expression** `m_pExceptionPointers != NULL ? _T("<string>") : _T("<string>")`
- [L3129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3129) **binary_expression** `m_DateTime.wYear % 100`


### CSymEngine::WriteLog — [L3140–3162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3140-L3162)

`BOOL CSymEngine::WriteLog(PCTSTR pszFileName, CEnumProcess* pEnumProcess)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3142) **init_declarator** `FileStream(1024)`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3143) **call_expression** `FileStream.Open(pszFileName, CREATE_ALWAYS, GENERIC_WRITE)`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3143) **if_statement** `if (! FileStream.Open(pszFileName, CREATE_ALWAYS, GENERIC_WRITE))`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3143) **unary_expression** `! FileStream.Open(pszFileName, CREATE_ALWAYS, GENERIC_WRITE)`
- [L3144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3144) **return_statement** `return FALSE;`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3145) **binary_expression** `g_eReportFormat == BTRF_TEXT`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3145) **if_statement** `if (g_eReportFormat == BTRF_TEXT)`
- [L3147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3147) **init_declarator** `EncStream(&FileStream)`
- [L3148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3148) **call_expression** `GetErrorLog(EncStream, pEnumProcess)`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3149) **return_statement** `return TRUE;`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3151) **binary_expression** `g_eReportFormat == BTRF_XML`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3151) **if_statement** `if (g_eReportFormat == BTRF_XML)`
- [L3153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp#L3153) **init_declarator** `XmlWriter(&FileStream)`
