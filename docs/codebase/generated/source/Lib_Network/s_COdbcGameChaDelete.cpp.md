# RanSource/Lib_Network/s_COdbcGameChaDelete.cpp

Source: [RanSource/Lib_Network/s_COdbcGameChaDelete.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp)

- Encoding: `cp949`; lines: 170
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L2) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L3) `s_CDbAction.h` — relative-exact: [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L7) `#endif`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L41) `#if defined (TW_PARAM) \|\| defined (HK_PARAM) \|\| defined (_RELEASED)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L51) `#else`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L122) `#endif`

## Function list
- [L17–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L17-L31) `int COdbcManager::DeleteCharacter(int nUsrNum, int nChaNum)` → [`DeleteCharacter`](../../symbols/42.md#sym-420d2967f6fa11ba8786bc6504494040034fe846)
- [L36–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L36-L123) `int COdbcManager::DelCharacter(int nUsrNum, int nChaNum, const char* szPass2)` → [`DelCharacter`](../../symbols/8a.md#sym-8a8d3cd479c91ea7798cbd0b77ffefe756920e8d)
- [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L128-L131) `int COdbcManager::DaumDelCharacter(int nUsrNum, int nChaNum)` → [`DaumDelCharacter`](../../symbols/36.md#sym-363b1667816c97b230f1c2678c8c82931c36ac5b)
- [L134–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L134-L137) `int COdbcManager::GspDelCharacter( int nUsrNum, int nChaNum )` → [`GspDelCharacter`](../../symbols/d5.md#sym-d5697d3fd9fd9ab8ff1a8443f675973ab50ad9df)
- [L142–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L142-L145) `int COdbcManager::TerraDelCharacter(int nUsrNum, int nChaNum)` → [`TerraDelCharacter`](../../symbols/22.md#sym-22728e19b9bf09dba695ca2606ee2872561ccb23)
- [L150–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L150-L153) `int COdbcManager::ExciteDelCharacter(int nUsrNum, int nChaNum)` → [`ExciteDelCharacter`](../../symbols/54.md#sym-54183deb19514743967502032a5a1d47d28cc7bf)
- [L158–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L158-L161) `int COdbcManager::JapanDelCharacter(int nUsrNum, int nChaNum)` → [`JapanDelCharacter`](../../symbols/9b.md#sym-9b5b508b8adbf4bf83dfdb97f7fabe495141319a)
- [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L167-L170) `int COdbcManager::GsDelCharacter(int nUsrNum, int nChaNum )` → [`GsDelCharacter`](../../symbols/ba.md#sym-bafaa5c9e44c7385879967cc49382fac9693f949)

### COdbcManager::DeleteCharacter — [L17–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L17-L31)

`int COdbcManager::DeleteCharacter(int nUsrNum, int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L24) **init_declarator** `szTemp[128] = {0}`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L25) **call_expression** `_snprintf( szTemp, 128, "<string>", nChaNum )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L27) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L27) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L30) **return_statement** `return nReturn;`

### COdbcManager::DelCharacter — [L36–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L36-L123)

`int COdbcManager::DelCharacter(int nUsrNum, int nChaNum, const char* szPass2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L41) **binary_expression** `defined (TW_PARAM) \|\| defined (HK_PARAM)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L41) **binary_expression** `defined (TW_PARAM) \|\| defined (HK_PARAM) \|\| defined (_RELEASED)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L42) **init_declarator** `szTemp[128] = {0}`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L43) **call_expression** `_snprintf( szTemp, 128, "<string>", nUsrNum, szPass2 )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L45) **call_expression** `m_pUserDB->ExecuteSpInt(szTemp)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L45) **init_declarator** `nReturn = m_pUserDB->ExecuteSpInt(szTemp)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L47) **binary_expression** `nReturn == SQL_SUCCESS`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L47) **if_statement** `if( nReturn == SQL_SUCCESS )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L48) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L48) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L50) **return_statement** `return DB_ERROR;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L52) **init_declarator** `sReturn = 0`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L53) **call_expression** `m_pUserDB->GetConnection()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L53) **init_declarator** `* pConn = m_pUserDB->GetConnection()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L54) **if_statement** `if (!pConn)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L54) **return_statement** `return DB_ERROR;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L54) **unary_expression** `!pConn`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L65) **init_declarator** `szTemp[512] = {0}`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L66) **call_expression** `_snprintf( szTemp, 512, "<string>", nUsrNum, szPass2 )`
- [L68–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L68-L70) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*) szTemp, SQL_NTS)`
- [L68–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L68-L70) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*) szTemp, SQL_NTS)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L69) **cast_expression** `(SQLCHAR*) szTemp`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L72) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L72) **binary_expression** `sReturn != SQL_SUCCESS`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L72) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L72) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L77) **call_expression** `m_pUserDB->FreeConnection(pConn)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L80) **return_statement** `return DB_ERROR;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L83) **while_statement** `while (true)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L85) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L85) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L86) **binary_expression** `sReturn == SQL_NO_DATA`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L86) **if_statement** `if (sReturn == SQL_NO_DATA)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L88) **call_expression** `Print(szTemp)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L89) **call_expression** `GetErrorString(pConn->hStmt)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L89) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L90) **call_expression** `m_pUserDB->FreeConnection(pConn)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L93) **return_statement** `return DB_ERROR;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L96) **binary_expression** `sReturn == SQL_ERROR`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L96) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L96) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L96) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L98) **call_expression** `Print(szTemp)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L99) **call_expression** `GetErrorString(pConn->hStmt)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L99) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L100) **call_expression** `m_pUserDB->FreeConnection(pConn)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L103) **return_statement** `return DB_ERROR;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L106) **binary_expression** `sReturn == SQL_SUCCESS`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L106) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L106) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L106) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L108) **break_statement** `break;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L112) **break_statement** `break;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L114) **call_expression** `Sleep( 0 )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L118) **call_expression** `m_pUserDB->FreeConnection(pConn)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L120) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L120) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`

### COdbcManager::DaumDelCharacter — [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L128-L131)

`int COdbcManager::DaumDelCharacter(int nUsrNum, int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L130) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L130) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`

### COdbcManager::GspDelCharacter — [L134–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L134-L137)

`int COdbcManager::GspDelCharacter( int nUsrNum, int nChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L136) **call_expression** `DeleteCharacter( nUsrNum, nChaNum )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L136) **return_statement** `return DeleteCharacter( nUsrNum, nChaNum );`

### COdbcManager::TerraDelCharacter — [L142–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L142-L145)

`int COdbcManager::TerraDelCharacter(int nUsrNum, int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L144) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L144) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`

### COdbcManager::ExciteDelCharacter — [L150–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L150-L153)

`int COdbcManager::ExciteDelCharacter(int nUsrNum, int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L152) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L152) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`

### COdbcManager::JapanDelCharacter — [L158–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L158-L161)

`int COdbcManager::JapanDelCharacter(int nUsrNum, int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L160) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L160) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`

### COdbcManager::GsDelCharacter — [L167–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L167-L170)

`int COdbcManager::GsDelCharacter(int nUsrNum, int nChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L169) **call_expression** `DeleteCharacter(nUsrNum, nChaNum)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L169) **return_statement** `return DeleteCharacter(nUsrNum, nChaNum);`

## Call-name cross-reference candidates
- [`DeleteCharacter`](../../symbols/42.md#sym-420d2967f6fa11ba8786bc6504494040034fe846): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L48), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L120), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L130), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L136), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L144), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L152), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L160), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L169)
- [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L27), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L45)
- [`FreeConnection`](../../symbols/36.md#sym-369d4899ec284e99d7851ddccb89365c2929c299): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L77), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L90), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L100), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L118)
- [`GetConnection`](../../symbols/62.md#sym-620dc387f5112b751d6e840225c830fa8ce606a5): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L53)
- [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L89), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L99)
- [`Print`](../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L89), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L98), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L99)
- [`SQLExecDirect`](../../symbols/2c.md#sym-2c536c4eed9a4cd883b46ca85f3d32bcb3efe359): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L68)
- [`SQLFetch`](../../symbols/d9.md#sym-d963a5ae05b5e85ad4c7aa6ed83b517dd409bd54): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L85)
- [`Sleep`](../../symbols/3c.md#sym-3cac34e674464c2b62286054cd9a2d2c81149efc): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L114)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L25), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L43), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L66)

## Lexical fallback (review macro or parser coverage)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L38) `const char* szPass2)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L49) `else`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameChaDelete.cpp#L110) `else`
