# RanSource/Lib_Network/s_COdbcLogEvent.cpp

Source: [RanSource/Lib_Network/s_COdbcLogEvent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp)

- Encoding: `cp949`; lines: 183
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L2) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L6) `#endif`

## Function list
- [L10–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L10-L30) `int COdbcManager::LogLottery(CString strLottery, CString strIP, CString strUserUID, int nUserNum)` → [`LogLottery`](../../symbols/27.md#sym-272e26d62f57cbf1f86a98f4a4ddd4331015fb66)
- [L33–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L33-L52) `int COdbcManager::LogPungPungWrite(CString strIP, CString strUserUID, int nUserNum, int nPrize)` → [`LogPungPungWrite`](../../symbols/c4.md#sym-c4dacef12e6d5aaf842fe18d9078d191e1a8f9ef)
- [L61–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L61-L78) `int COdbcManager::LogPungPungCheck(CString strIP, int nUserNum)` → [`LogPungPungCheck`](../../symbols/79.md#sym-79b7c8c07d7cc6fcd5a9b2eae0746dafa2dd3d49)
- [L82–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L82-L150) `int COdbcManager::LogUserAttend( int nUserNum, std::vector<USER_ATTEND_INFO> &vecUserAttend )` → [`LogUserAttend`](../../symbols/c4.md#sym-c45a42e50b7eb793e91b0e79381927a480d77869)
- [L153–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L153-L168) `int COdbcManager::InsertUserAttend( int nUserNum, int nCount, int nAttendReward )` → [`InsertUserAttend`](../../symbols/7c.md#sym-7c5012e70a91e64c544d7a5c2c1c847735bafd87)
- [L171–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L171-L183) `int COdbcManager::InsertAttendItem( CString strPurKey, CString strUserID, int nItemMID, int nItemSID )` → [`InsertAttendItem`](../../symbols/fb.md#sym-fbbb571becbcfa153ac77758e5def676f7b82c9a)

### COdbcManager::LogLottery — [L10–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L10-L30)

`int COdbcManager::LogLottery(CString strLottery, CString strIP, CString strUserUID, int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L21) **init_declarator** `szTemp[128] = {0}`
- [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L22-L24) **call_expression** `_snprintf( szTemp, 128, "<string>", strLottery.GetString(), strIP.GetString(), strUserUID.GetString(), nUserNum)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L23) **call_expression** `strIP.GetString()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L23) **call_expression** `strLottery.GetString()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L23) **call_expression** `strUserUID.GetString()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L26) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L26) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L29) **return_statement** `return nReturn;`

### COdbcManager::LogPungPungWrite — [L33–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L33-L52)

`int COdbcManager::LogPungPungWrite(CString strIP, CString strUserUID, int nUserNum, int nPrize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L44) **init_declarator** `szTemp[128] = {0}`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L45-L46) **call_expression** `_snprintf( szTemp, 128, "<string>", strIP.GetString(), strUserUID.GetString(), nUserNum, nPrize)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L46) **call_expression** `strIP.GetString()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L46) **call_expression** `strUserUID.GetString()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L48) **call_expression** `m_pLogDB->ExecuteSp(szTemp)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L48) **init_declarator** `nReturn = m_pLogDB->ExecuteSp(szTemp)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L51) **return_statement** `return nReturn;`

### COdbcManager::LogPungPungCheck — [L61–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L61-L78)

`int COdbcManager::LogPungPungCheck(CString strIP, int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L70) **init_declarator** `szTemp[128] = {0}`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L71-L72) **call_expression** `_snprintf( szTemp, 128, "<string>", strIP.GetString(), nUserNum)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L72) **call_expression** `strIP.GetString()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L74) **call_expression** `m_pLogDB->ExecuteSpInt(szTemp)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L74) **init_declarator** `nReturn = m_pLogDB->ExecuteSpInt(szTemp)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L77) **return_statement** `return nReturn;`

### COdbcManager::LogUserAttend — [L82–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L82-L150)

`int COdbcManager::LogUserAttend( int nUserNum, std::vector<USER_ATTEND_INFO> &vecUserAttend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L84) **init_declarator** `sReturn = 0`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L85) **call_expression** `m_pGameDB->GetConnection()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L85) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L86) **if_statement** `if (!pConn)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L86) **return_statement** `return DB_ERROR;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L86) **unary_expression** `!pConn`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L88) **init_declarator** `szTemp[128] = {0}`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L89) **call_expression** `_snprintf( szTemp, 128, "<string>", nUserNum )`
- [L91–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L91-L93) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L91–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L91-L93) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L92) **cast_expression** `(SQLCHAR*)szTemp`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L95) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L95) **binary_expression** `sReturn != SQL_SUCCESS`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L95) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L95) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L97) **call_expression** `Print(szTemp)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L98) **call_expression** `GetErrorString(pConn->hStmt)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L98) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L99) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L101) **return_statement** `return DB_ERROR;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L104) **init_declarator** `cbAttendTime = SQL_NTS`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L105) **init_declarator** `cbCount=SQL_NTS`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L105) **init_declarator** `nCount = 0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L106) **init_declarator** `cbAttendReward=SQL_NTS`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L106) **init_declarator** `nAttendReward = 0`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L108) **while_statement** `while (true)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L110) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L110) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L111) **binary_expression** `sReturn == SQL_ERROR`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L111) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L111) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L111) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L113) **call_expression** `Print(szTemp)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L114) **call_expression** `GetErrorString(pConn->hStmt)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L114) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L115) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L117) **return_statement** `return DB_ERROR;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L120) **binary_expression** `sReturn == SQL_SUCCESS`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L120) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L120) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L120) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L125) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_TYPE_TIMESTAMP, &sAttendTime, 0, &cbAttendTime)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L126) **call_expression** `::SQLGetData(pConn->hStmt, 2, SQL_C_LONG, &nCount, 0, &cbCount)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L127) **call_expression** `::SQLGetData(pConn->hStmt, 3, SQL_C_LONG, &nAttendReward, 0, &cbAttendReward)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L129) **call_expression** `VerifyTimeValid( "<string>", "<string>", sAttendTime )`
- [L131–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L131-L132) **init_declarator** `cTemp(sAttendTime.year, sAttendTime.month, sAttendTime.day, sAttendTime.hour, sAttendTime.minute, sAttendTime.second)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L134) **assignment_expression** `sAttend.tAttendTime = cTemp.GetTime()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L134) **call_expression** `cTemp.GetTime()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L135) **assignment_expression** `sAttend.nComboAttend = nCount`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L136) **assignment_expression** `sAttend.bAttendReward = (nAttendReward == 1) ? true : false`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L136) **binary_expression** `nAttendReward == 1`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L136) **conditional_expression** `(nAttendReward == 1) ? true : false`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L138) **call_expression** `vecUserAttend.push_back ( sAttend )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L142) **break_statement** `break;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L144) **call_expression** `Sleep( 0 )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L147) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L149) **return_statement** `return DB_OK;`

### COdbcManager::InsertUserAttend — [L153–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L153-L168)

`int COdbcManager::InsertUserAttend( int nUserNum, int nCount, int nAttendReward )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L155) **binary_expression** `nUserNum < 0`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L155) **if_statement** `if ( nUserNum < 0 )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L157) **call_expression** `Print(_T("<string>"))`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L157) **call_expression** `_T("<string>")`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L158) **return_statement** `return DB_ERROR;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L161) **init_declarator** `szTemp[128] = {0}`
- [L162–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L162-L163) **call_expression** `_snprintf( szTemp, 128, "<string>", nUserNum, nCount,nAttendReward )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L165) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L165) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L167) **return_statement** `return nReturn;`

### COdbcManager::InsertAttendItem — [L171–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L171-L183)

`int COdbcManager::InsertAttendItem( CString strPurKey, CString strUserID, int nItemMID, int nItemSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L173) **init_declarator** `szTemp[128] = {0}`
- [L174–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L174-L178) **call_expression** `_snprintf( szTemp, 128, "<string>", strPurKey.GetString(), strUserID.GetString(), nItemMID, nItemSID )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L175) **call_expression** `strPurKey.GetString()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L176) **call_expression** `strUserID.GetString()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L180) **call_expression** `m_pShopDB->ExecuteSpInt(szTemp)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L180) **init_declarator** `nReturn = m_pShopDB->ExecuteSpInt(szTemp)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L182) **return_statement** `return nReturn;`

## Call-name cross-reference candidates
- [`ExecuteSp`](../../symbols/4b.md#sym-4b63cda505b8aa4c7af4cc1cebbaf40a3f15a8ac): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L48)
- [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L26), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L74), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L165), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L180)
- [`FreeConnection`](../../symbols/36.md#sym-369d4899ec284e99d7851ddccb89365c2929c299): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L99), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L115), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L147)
- [`GetConnection`](../../symbols/62.md#sym-620dc387f5112b751d6e840225c830fa8ce606a5): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L85)
- [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L98), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L114)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L23), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L46), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L72), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L175), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L176)
- [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L134)
- [`Print`](../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L97), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L98), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L114), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L157)
- [`SQLExecDirect`](../../symbols/2c.md#sym-2c536c4eed9a4cd883b46ca85f3d32bcb3efe359): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L91)
- [`SQLFetch`](../../symbols/d9.md#sym-d963a5ae05b5e85ad4c7aa6ed83b517dd409bd54): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L110)
- [`SQLGetData`](../../symbols/7d.md#sym-7dbadec5357766cb0f3aa83e90979484b61af084): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L126), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L127)
- [`Sleep`](../../symbols/3c.md#sym-3cac34e674464c2b62286054cd9a2d2c81149efc): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L144)
- [`VerifyTimeValid`](../../symbols/7e.md#sym-7e1533589083a7eb23c2a45e359e07bcb866ffd9): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L129)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L157)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L22), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L45), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L71), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L89), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L162), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L174)
- [`push_back`](../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L138)

## Lexical fallback (review macro or parser coverage)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcLogEvent.cpp#L140) `else`
