# RanSource/Lib_Network/s_COdbcLog.cpp

Source: [RanSource/Lib_Network/s_COdbcLog.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp)

- Encoding: `cp949`; lines: 298
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L2) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L6) `#endif`

## Function list
- [L8–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L8-L30) `int COdbcManager::AddLogServerState( int nSGNum, int nSvrNum, int nUserNum, int nUserMax )` → [`AddLogServerState`](../../symbols/36.md#sym-36167a924ffee4d9921c3f54986aa9fb9111b2f0)
- [L32–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L32-L73) `int COdbcManager::LogRandomItem( const SLOGRANDOMOPTION &_sLOG )` → [`LogRandomItem`](../../symbols/01.md#sym-01dd72fd3123e6e231ab79c7049185660038586f)
- [L75–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L75-L96) `int COdbcManager::LogPetAction( const SLOGPETACTION &_sLOG )` → [`LogPetAction`](../../symbols/8b.md#sym-8b0c32d8cdb7924358c10f7e1acf9b42e8874e9f)
- [L98–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L98-L107) `int COdbcManager::LogVehicleAction( const SLOGVEHICLEACTION &_sLOG )` → [`LogVehicleAction`](../../symbols/80.md#sym-80af8522a3b91dc1f9c06a9385f0387a278b112b)
- [L111–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L111-L148) `int COdbcManager::LogAction( const SLOGACTION &_sLOG )` → [`LogAction`](../../symbols/7e.md#sym-7efd2fa5d2a75a2257fe08c714f9254ee9b731eb)
- [L157–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L157-L185) `int COdbcManager::LogAppeal( int nSGNum, int nChaNum, CString strMsg )` → [`LogAppeal`](../../symbols/ef.md#sym-efd476f78bad3cb0184ba70f2f765ed966200832)
- [L197–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L197-L231) `int COdbcManager::LogHackProgram( int nSGNum, int nSvrNum, int nUserNum, int nChaNum, int nHackProgramNum, const TCHAR* szComment )` → [`LogHackProgram`](../../symbols/92.md#sym-92eb361db148399d4bd63eb1993015ef78e3f504)
- [L241–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L241-L261) `int COdbcManager::LogChaDeleted( int nSGNum, int nSvrNum, int nUserNum, int nChaNum )` → [`LogChaDeleted`](../../symbols/36.md#sym-365533343952098605a46ebb97aa057b026b2099)

### COdbcManager::AddLogServerState — [L8–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L8-L30)

`int COdbcManager::AddLogServerState( int nSGNum, int nSvrNum, int nUserNum, int nUserMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L23) **init_declarator** `szTemp[128] = {0}`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L24) **call_expression** `_snprintf( szTemp, 128, "<string>", nUserNum, nUserMax, nSvrNum, nSGNum )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L26) **call_expression** `m_pLogDB->ExecuteSp(szTemp)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L26) **init_declarator** `nReturn = m_pLogDB->ExecuteSp(szTemp)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L29) **return_statement** `return nReturn;`

### COdbcManager::LogRandomItem — [L32–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L32-L73)

`int COdbcManager::LogRandomItem( const SLOGRANDOMOPTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L61) **init_declarator** `szTemp[128] = {0}`
- [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L62-L67) **call_expression** `_snprintf( szTemp, 128, "<string>", _sLOG.nNIDMain, _sLOG.nNIDSub, _sLOG.nSGNum, _sLOG.nSvrNum, _sLOG.nFldNum, _sLOG.nMakeType, _sLOG.lnMakeNum, (short) _sLOG.cOptTYPE1, _sLOG.nOptVALUE1, (short) _sLOG.cOptTYPE2, _sLOG.nOptVALUE2, (short) _sLOG.cOptTYPE3, _sLOG.nOptVALUE3, (short) _sLOG.cOptTYPE4, _sLOG.nOptVALUE4)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L64) **cast_expression** `(short) _sLOG.cOptTYPE1`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L65) **cast_expression** `(short) _sLOG.cOptTYPE2`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L66) **cast_expression** `(short) _sLOG.cOptTYPE3`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L66) **cast_expression** `(short) _sLOG.cOptTYPE4`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L69) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L69) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L72) **return_statement** `return nReturn;`

### COdbcManager::LogPetAction — [L75–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L75-L96)

`int COdbcManager::LogPetAction( const SLOGPETACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L88) **init_declarator** `szTemp[128] = {0}`
- [L89–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L89-L90) **call_expression** `_snprintf( szTemp, 128, "<string>", _sLOG.nPetNum, _sLOG.nItemMID, _sLOG.nItemSID, _sLOG.nActionType, _sLOG.nPetFull)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L92) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L92) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L95) **return_statement** `return nReturn;`

### COdbcManager::LogVehicleAction — [L98–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L98-L107)

`int COdbcManager::LogVehicleAction( const SLOGVEHICLEACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L100) **init_declarator** `szTemp[128] = {0}`
- [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L101-L102) **call_expression** `_snprintf( szTemp, 128, "<string>", _sLOG.nVehicleNum, _sLOG.nItemMID, _sLOG.nItemSID, _sLOG.nActionType, _sLOG.nVehicleFull)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L104) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L104) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L106) **return_statement** `return nReturn;`

### COdbcManager::LogAction — [L111–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L111-L148)

`int COdbcManager::LogAction( const SLOGACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L138) **init_declarator** `szTemp[128] = {0}`
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L139-L142) **call_expression** `_snprintf( szTemp, 128, "<string>", _sLOG.m_nCHARID, _sLOG.m_nTYPE, _sLOG.m_nTARID, _sLOG.m_nTARTYPE, _sLOG.m_nEXP, _sLOG.m_nBRIGHT_POINT, _sLOG.m_nLIFE_POINT, _sLOG.m_nMONEY )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L144) **call_expression** `m_pLogDB->ExecuteSp(szTemp)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L144) **init_declarator** `nReturn = m_pLogDB->ExecuteSp(szTemp)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L147) **return_statement** `return nReturn;`

### COdbcManager::LogAppeal — [L157–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L157-L185)

`int COdbcManager::LogAppeal( int nSGNum, int nChaNum, CString strMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **binary_expression** `(strMsg.GetLength() > CHAT_MSG_SIZE) \|\| (nSGNum < 0)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **binary_expression** `(strMsg.GetLength() > CHAT_MSG_SIZE) \|\| (nSGNum < 0) \|\| (nChaNum < 0)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **binary_expression** `nChaNum < 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **binary_expression** `nSGNum < 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **binary_expression** `strMsg.GetLength() > CHAT_MSG_SIZE`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **call_expression** `strMsg.GetLength()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162) **if_statement** `if ((strMsg.GetLength() > CHAT_MSG_SIZE) \|\| (nSGNum < 0) \|\| (nChaNum < 0))`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L164) **return_statement** `return DB_ERROR;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L167) **call_expression** `_T("<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L167) **call_expression** `strMsg.Trim(_T("<string>"))`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L168) **call_expression** `strMsg.Replace("<string>", "<string>")`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L177) **init_declarator** `szTemp[128] = {0}`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L178-L179) **call_expression** `_snprintf( szTemp, 128, "<string>", nSGNum, nChaNum)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L181) **call_expression** `m_pLogDB->ExecuteSQL(szTemp)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L181) **init_declarator** `nReturn = m_pLogDB->ExecuteSQL(szTemp)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L184) **return_statement** `return nReturn;`

### COdbcManager::LogHackProgram — [L197–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L197-L231)

`int COdbcManager::LogHackProgram( int nSGNum, int nSvrNum, int nUserNum, int nChaNum, int nHackProgramNum, const TCHAR* szComment )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L205) **binary_expression** `szComment == NULL`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L205) **if_statement** `if (szComment == NULL)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L205) **return_statement** `return DB_ERROR;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L208) **call_expression** `_T("<string>")`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L208) **call_expression** `strComment.Trim(_T("<string>"))`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L209) **call_expression** `strComment.Replace("<string>", "<string>")`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L222) **init_declarator** `szTemp[512] = {0}`
- [L223–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L223-L225) **call_expression** `_snprintf( szTemp, 512, "<string>", nSGNum, nSvrNum, nUserNum, nChaNum, nHackProgramNum, strComment.GetString())`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L225) **call_expression** `strComment.GetString()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L227) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L227) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L230) **return_statement** `return nReturn;`

### COdbcManager::LogChaDeleted — [L241–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L241-L261)

`int COdbcManager::LogChaDeleted( int nSGNum, int nSvrNum, int nUserNum, int nChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L260) **return_statement** `return DB_OK;`

## Call-name cross-reference candidates
- [`ExecuteSQL`](../../symbols/e8.md#sym-e8fdd6a7d9cbb1d1537567f2149c8be387b22e09): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L181)
- [`ExecuteSp`](../../symbols/4b.md#sym-4b63cda505b8aa4c7af4cc1cebbaf40a3f15a8ac): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L26), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L144)
- [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L69), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L92), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L104), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L227)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L162)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L225)
- [`Replace`](../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L168), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L209)
- [`Trim`](../../symbols/02.md#sym-0266abd25371ad4670b041dda4dc487ed199d641): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L167), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L208)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L167), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L208)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L24), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L62), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L89), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L101), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L139), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L178), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L223)

## Lexical fallback (review macro or parser coverage)
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLog.cpp#L203) `const TCHAR* szComment )`
