# RanSource/Lib_Network/s_COdbcLogItem.cpp

Source: [RanSource/Lib_Network/s_COdbcLogItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp)

- Encoding: `cp949`; lines: 290
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L2) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L6) `#endif`

## Function list
- [L20–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L20-L73) `int COdbcManager::LogItemExchange( const SLOGITEMEXCHANGE &sEXCHANGE )` → [`LogItemExchange`](../../symbols/2a.md#sym-2a1d65e978f93072ec75a2e727265cf4cb8a1cdd)
- [L79–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L79-L132) `int COdbcManager::LogMoneyExchange( const SLOGMONEYEXCHANGE &_sLOG )` → [`LogMoneyExchange`](../../symbols/bd.md#sym-bdf7ac2faa08e32ea132349ef5fa91f049ac57ad)
- [L138–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L138-L193) `int COdbcManager::LogItemConversion( const SLOGITEMCONVERSION &_sLOG )` → [`LogItemConversion`](../../symbols/1b.md#sym-1bcf137a3a2b9fcec1772503308d8955afa2b178)
- [L199–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L199-L290) `LONGLONG COdbcManager::GetItemMaxNum( int nSGNum, int nSvrNum, int nFldNum, std::vector<VIEWLOGITEMEXCHANGEMAX> &v)` → [`GetItemMaxNum`](../../symbols/b4.md#sym-b4db3240dd55603d02e4ca05f833c13983cb581d)

### COdbcManager::LogItemExchange — [L20–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L20-L73)

`int COdbcManager::LogItemExchange( const SLOGITEMEXCHANGE &sEXCHANGE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L56) **init_declarator** `temp = 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L57) **init_declarator** `szTemp[512] = {0}`
- [L58–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L58-L65) **call_expression** `_snprintf( szTemp, 512, "<string>" "<string>", sEXCHANGE.m_nNID_M, sEXCHANGE.m_nNID_S, sEXCHANGE.m_nSGNum,sEXCHANGE.m_nSvrNum, sEXCHANGE.m_nFldNum, sEXCHANGE.m_nMakeType, sEXCHANGE.m_lnMakeNum, sEXCHANGE.m_nNum, sEXCHANGE.m_nFromType, sEXCHANGE.m_nItemFrom, sEXCHANGE.m_nToType, sEXCHANGE.m_nItemTo, sEXCHANGE.m_nExchangeFlag, sEXCHANGE.m_nDamage, sEXCHANGE.m_nDefense, sEXCHANGE.m_nFire, sEXCHANGE.m_nIce, sEXCHANGE.m_nPoison, sEXCHANGE.m_nElectric, sEXCHANGE.m_nSpirit, sEXCHANGE.m_nCOSTUME_MID, sEXCHANGE.m_nCOSTUME_SID, temp )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L68) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L68) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L71) **binary_expression** `nReturn == 1`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L71) **if_statement** `if(nReturn == 1)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L71) **return_statement** `return DB_OK;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L72) **return_statement** `return DB_ERROR;`

### COdbcManager::LogMoneyExchange — [L79–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L79-L132)

`int COdbcManager::LogMoneyExchange( const SLOGMONEYEXCHANGE &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L115) **init_declarator** `temp = 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L116) **init_declarator** `szTemp[256] = {0}`
- [L117–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L117-L125) **call_expression** `_snprintf( szTemp, 256, "<string>" "<string>" "<string>" "<string>" "<string>",temp, temp, _sLOG.m_nSGNum, _sLOG.m_nSvrNum, _sLOG.m_nFldNum, temp, temp, temp, _sLOG.m_nFromType, _sLOG.m_nItemFrom, _sLOG.m_nToType, _sLOG.m_nItemTo, _sLOG.m_nExchangeFlag, temp, temp, temp, temp, temp, temp, temp, temp, temp, _sLOG.m_lnPrice )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L127) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L127) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L130) **binary_expression** `nReturn == 1`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L130) **if_statement** `if (nReturn == 1)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L130) **return_statement** `return DB_OK;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L131) **return_statement** `return DB_ERROR;`

### COdbcManager::LogItemConversion — [L138–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L138-L193)

`int COdbcManager::LogItemConversion( const SLOGITEMCONVERSION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L174) **init_declarator** `temp = 0`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L175) **init_declarator** `szTemp[256] = {0}`
- [L176–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L176-L186) **call_expression** `_snprintf( szTemp, 256, "<string>" "<string>" "<string>" "<string>" "<string>", _sLOG.m_nNIDMain, _sLOG.m_nNIDSub, _sLOG.m_nSGNum, _sLOG.m_nSvrNum, _sLOG.m_nFldNum, _sLOG.m_nMakeType, _sLOG.m_lnMakeNum, temp, _sLOG.m_nFromType, _sLOG.m_nItemFrom, temp, temp, temp, _sLOG.m_nDamage, _sLOG.m_nDefense, _sLOG.m_nFire, _sLOG.m_nIce, _sLOG.m_nPoison, _sLOG.m_nElectric, _sLOG.m_nSpirit, _sLOG.m_nCOSTUME_MID, _sLOG.m_nCOSTUME_SID, temp)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L188) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L188) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L191) **binary_expression** `nReturn == 1`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L191) **if_statement** `if (nReturn == 1)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L191) **return_statement** `return DB_OK;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L192) **return_statement** `return DB_ERROR;`

### COdbcManager::GetItemMaxNum — [L199–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L199-L290)

`LONGLONG COdbcManager::GetItemMaxNum( int nSGNum, int nSvrNum, int nFldNum, std::vector<VIEWLOGITEMEXCHANGEMAX> &v)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L205) **init_declarator** `sReturn = 0`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L206) **init_declarator** `cbMaxNum=SQL_NTS`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L206) **init_declarator** `llMaxNum = 0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L207) **init_declarator** `cbNIDMain =SQL_NTS`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L207) **init_declarator** `nNIDMain = 0`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L208) **init_declarator** `cbNIDSub =SQL_NTS`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L208) **init_declarator** `nNIDSub = 0`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L209) **init_declarator** `cbMakeType=SQL_NTS`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L209) **init_declarator** `nMakeType= 0`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L211) **call_expression** `m_pLogDB->GetConnection()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L211) **init_declarator** `* pConn = m_pLogDB->GetConnection()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L212) **if_statement** `if (!pConn)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L212) **return_statement** `return DB_ERROR;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L212) **unary_expression** `!pConn`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L231) **init_declarator** `szTemp[128] = {0}`
- [L232–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L232-L233) **call_expression** `_snprintf( szTemp, 128, "<string>" "<string>", nSGNum, nSvrNum, nFldNum )`
- [L235–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L235-L237) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*) szTemp, SQL_NTS)`
- [L235–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L235-L237) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*) szTemp, SQL_NTS)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L236) **cast_expression** `(SQLCHAR*) szTemp`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L239) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L239) **binary_expression** `sReturn != SQL_SUCCESS`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L239) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L239) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L241) **call_expression** `Print(szTemp)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L242) **call_expression** `GetErrorString(pConn->hStmt)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L242) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L243) **call_expression** `m_pLogDB->FreeConnection(pConn)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L247) **return_statement** `return DB_ERROR;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L250) **while_statement** `while(true)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L252) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L252) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L253) **binary_expression** `sReturn == SQL_ERROR`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L253) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L253) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L253) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L255) **call_expression** `Print(szTemp)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L256) **call_expression** `GetErrorString(pConn->hStmt)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L256) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L257) **call_expression** `m_pLogDB->FreeConnection(pConn)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L261) **return_statement** `return DB_ERROR;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L264) **binary_expression** `sReturn == SQL_SUCCESS`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L264) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L264) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L264) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L266) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_SBIGINT, &llMaxNum, 0, &cbMaxNum)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L267) **call_expression** `::SQLGetData(pConn->hStmt, 2, SQL_C_LONG, &nNIDMain, 0, &cbNIDMain)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L268) **call_expression** `::SQLGetData(pConn->hStmt, 3, SQL_C_LONG, &nNIDSub, 0, &cbNIDSub)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L269) **call_expression** `::SQLGetData(pConn->hStmt, 4, SQL_C_LONG, &nMakeType,0, &cbMakeType)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L273) **assignment_expression** `sTemp.llMaxNum = llMaxNum`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L274) **assignment_expression** `sTemp.nMakeType = nMakeType`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L275) **assignment_expression** `sTemp.wItemMain = static_cast<WORD> (nNIDMain)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L275) **call_expression** `static_cast<WORD> (nNIDMain)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L276) **assignment_expression** `sTemp.wItemSub = static_cast<WORD> (nNIDSub)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L276) **call_expression** `static_cast<WORD> (nNIDSub)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L278) **call_expression** `v.push_back(sTemp)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L282) **break_statement** `break;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L284) **call_expression** `Sleep( 0 )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L288) **call_expression** `m_pLogDB->FreeConnection(pConn)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L289) **return_statement** `return DB_OK;`

## Call-name cross-reference candidates
- [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L68), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L127), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L188)
- [`FreeConnection`](../../symbols/36.md#sym-369d4899ec284e99d7851ddccb89365c2929c299): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L243), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L257), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L288)
- [`GetConnection`](../../symbols/62.md#sym-620dc387f5112b751d6e840225c830fa8ce606a5): [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L211)
- [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383): [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L242), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L256)
- [`Print`](../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L241), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L242), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L255), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L256)
- [`SQLExecDirect`](../../symbols/2c.md#sym-2c536c4eed9a4cd883b46ca85f3d32bcb3efe359): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L235)
- [`SQLFetch`](../../symbols/d9.md#sym-d963a5ae05b5e85ad4c7aa6ed83b517dd409bd54): [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L252)
- [`SQLGetData`](../../symbols/7d.md#sym-7dbadec5357766cb0f3aa83e90979484b61af084): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L266), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L267), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L268), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L269)
- [`Sleep`](../../symbols/3c.md#sym-3cac34e674464c2b62286054cd9a2d2c81149efc): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L284)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L58), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L117), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L176), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L232)
- [`push_back`](../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L278)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L275), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L276)

## Lexical fallback (review macro or parser coverage)
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogItem.cpp#L280) `else`
