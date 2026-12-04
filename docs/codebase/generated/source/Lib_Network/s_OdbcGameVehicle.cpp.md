# RanSource/Lib_Network/s_OdbcGameVehicle.cpp

Source: [RanSource/Lib_Network/s_OdbcGameVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp)

- Encoding: `cp949`; lines: 347
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L2) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L3) `s_CDbAction.h` — relative-exact: [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L7) `#endif`

## Function list
- [L18–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L18-L43) `int COdbcManager::CreateVehicle( int nCharNum, const TCHAR* szVehicleName, int nVehicleType, int nVehicleCardMID, int nVehicleCardSID)` → [`CreateVehicle`](../../symbols/f0.md#sym-f079c4f07dcdb5b49b160b92fd62eeb4e7eade84)
- [L46–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L46-L63) `int COdbcManager::SetVehicleBooster( int nVehicleNum, int nCharNum, bool bBooster )` → [`SetVehicleBooster`](../../symbols/62.md#sym-62d11b21b06dddcac4a5c2519074765a5d2c6742)
- [L70–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L70-L87) `int COdbcManager::SetVehicleBattery( int nVehicleNum, int nCharNum, int nVehicleBttery)` → [`SetVehicleBattery`](../../symbols/c4.md#sym-c4b0815dec5e708cddd5898708cb4c6021882230)
- [L89–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L89-L97) `int COdbcManager::GetVehicleBattery( int nVehicleNum, int nCharNum )` → [`GetVehicleBattery`](../../symbols/6c.md#sym-6cf37b185f47b7e8eb5bc9c3bb5cccc6bbc4c4e1)
- [L103–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L103-L117) `int COdbcManager:: DeleteVehicle( int nVehicle, int nCharNum)` → [`DeleteVehicle`](../../symbols/f0.md#sym-f03ec81f7ef8541bca4efa6fec76f4baa400eaa8)
- [L123–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L123-L221) `int COdbcManager::GetVehicle( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum)` → [`GetVehicle`](../../symbols/74.md#sym-74073f053ae7e4152ab5d95b64a54afc2bc24183)
- [L228–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L228-L254) `int COdbcManager::GetVehicleInven( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )` → [`GetVehicleInven`](../../symbols/20.md#sym-20caba28d26fcfed84cc79107e4b8e8663a19d26)
- [L260–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L260-L291) `int COdbcManager::SetVehicleInven( int nVehicle, int nCharNum, CByteStream &ByteStream )` → [`SetVehicleInven`](../../symbols/8a.md#sym-8a4b48dcb07192b96ee9ea77e54607d68392c7bc)
- [L294–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L294-L316) `int COdbcManager::GetVehicleColor( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )` → [`GetVehicleColor`](../../symbols/8c.md#sym-8c3cc417ef7a7996828cd1c061ec1a849a4eefbf)
- [L319–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L319-L347) `int COdbcManager::SetVehicleColor( int nVehicle, int nCharNum, CByteStream &ByteStream )` → [`SetVehicleColor`](../../symbols/0c.md#sym-0caa63b35ab4e7f8c2013f86bca09e785eef3dbc)

### COdbcManager::CreateVehicle — [L18–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L18-L43)

`int COdbcManager::CreateVehicle( int nCharNum, const TCHAR* szVehicleName, int nVehicleType, int nVehicleCardMID, int nVehicleCardSID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L25) **binary_expression** `nCharNum <=0`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L25) **binary_expression** `nCharNum <=0 \|\| szVehicleName == NULL`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L25) **binary_expression** `szVehicleName == NULL`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L25) **if_statement** `if ( nCharNum <=0 \|\| szVehicleName == NULL )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L27) **call_expression** `Print(_T("<string>"))`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L27) **call_expression** `_T("<string>")`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L28) **return_statement** `return DB_ERROR;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L31) **init_declarator** `szTemp[128] = {0}`
- [L32–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L32-L37) **call_expression** `_snprintf( szTemp, 128, "<string>", szVehicleName, nCharNum, nVehicleType, nVehicleCardMID, nVehicleCardSID )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L40) **call_expression** `m_pGameDB->ExecuteSpInt( szTemp )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L40) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt( szTemp )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L42) **return_statement** `return nReturn;`

### COdbcManager::SetVehicleBooster — [L46–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L46-L63)

`int COdbcManager::SetVehicleBooster( int nVehicleNum, int nCharNum, bool bBooster )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L51) **binary_expression** `nVehicleNum <= 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L51) **if_statement** `if (nVehicleNum <= 0 )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L53) **call_expression** `Print(_T("<string>"))`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L53) **call_expression** `_T("<string>")`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L54) **return_statement** `return DB_ERROR;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L57) **init_declarator** `szTemp[128] = {0}`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L58) **call_expression** `_snprintf( szTemp, 128, "<string>", nVehicleNum, nCharNum, bBooster )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L60) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L60) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L62) **return_statement** `return nReturn;`

### COdbcManager::SetVehicleBattery — [L70–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L70-L87)

`int COdbcManager::SetVehicleBattery( int nVehicleNum, int nCharNum, int nVehicleBttery)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L75) **binary_expression** `nVehicleBttery < 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L75) **binary_expression** `nVehicleNum <= 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L75) **binary_expression** `nVehicleNum <= 0 \|\| nVehicleBttery < 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L75) **if_statement** `if (nVehicleNum <= 0 \|\| nVehicleBttery < 0)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L77) **call_expression** `Print(_T("<string>"))`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L77) **call_expression** `_T("<string>")`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L78) **return_statement** `return DB_ERROR;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L81) **init_declarator** `szTemp[128] = {0}`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L82) **call_expression** `_snprintf( szTemp, 128, "<string>", nVehicleNum, nCharNum, nVehicleBttery )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L84) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L84) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L86) **return_statement** `return nReturn;`

### COdbcManager::GetVehicleBattery — [L89–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L89-L97)

`int COdbcManager::GetVehicleBattery( int nVehicleNum, int nCharNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L91) **init_declarator** `szTemp[128] = {0}`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L92) **call_expression** `_snprintf( szTemp, 128, "<string>", nVehicleNum, nCharNum )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L94) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L94) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L96) **return_statement** `return nReturn;`

### COdbcManager:: DeleteVehicle — [L103–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L103-L117)

`int COdbcManager:: DeleteVehicle( int nVehicle, int nCharNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L105) **binary_expression** `nVehicle <= 0`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L105) **if_statement** `if (nVehicle <= 0)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L107) **call_expression** `Print(_T("<string>"))`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L107) **call_expression** `_T("<string>")`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L108) **return_statement** `return DB_ERROR;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L111) **init_declarator** `szTemp[128] = {0}`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L112) **call_expression** `_snprintf( szTemp, 128, "<string>", nVehicle, nCharNum )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L114) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L114) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L116) **return_statement** `return nReturn;`

### COdbcManager::GetVehicle — [L123–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L123-L221)

`int COdbcManager::GetVehicle( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L128) **binary_expression** `pVehicle == NULL`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L128) **if_statement** `if (pVehicle == NULL)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L130) **call_expression** `Print(_T("<string>"))`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L130) **call_expression** `_T("<string>")`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L131) **return_statement** `return DB_ERROR;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L134) **call_expression** `m_pGameDB->GetConnection()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L134) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L135) **if_statement** `if (!pConn)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L135) **return_statement** `return DB_ERROR;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L135) **unary_expression** `!pConn`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L138) **init_declarator** `szTemp[256] = {0}`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L139) **call_expression** `_snprintf( szTemp, 256, "<string>", nVehicleNum, nCharNum )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L141) **init_declarator** `sReturn = 0`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L142) **init_declarator** `nRowCount = 0`
- [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L143-L145) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*) szTemp, SQL_NTS)`
- [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L143-L145) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*) szTemp, SQL_NTS)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L144) **cast_expression** `(SQLCHAR*) szTemp`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L147) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L147) **binary_expression** `sReturn != SQL_SUCCESS`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L147) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L147) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L149) **call_expression** `Print(szTemp)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L150) **call_expression** `GetErrorString(pConn->hStmt)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L150) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L151) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L153) **return_statement** `return DB_ERROR;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L156) **init_declarator** `cbOwnerNum = SQL_NTS`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L156) **init_declarator** `nOwnerNum = 0`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L157) **init_declarator** `cbVehicleCardMID = SQL_NTS`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L157) **init_declarator** `nVehicleCardMID = 0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L158) **init_declarator** `cbVehicleCardSID = SQL_NTS`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L158) **init_declarator** `nVehicleCardSID = 0`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L159) **init_declarator** `cbType = SQL_NTS`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L159) **init_declarator** `nType = 0`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L160) **init_declarator** `cbFull = SQL_NTS`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L160) **init_declarator** `nFull = 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L161) **init_declarator** `cbBooster = SQL_NTS`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L161) **init_declarator** `nBooster = 0`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L163) **while_statement** `while (true)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L165) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L165) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L166) **binary_expression** `sReturn == SQL_ERROR`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L166) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L166) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L166) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L168) **call_expression** `Print(szTemp)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L169) **call_expression** `GetErrorString(pConn->hStmt)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L169) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L170) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L172) **return_statement** `return DB_ERROR;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L175) **binary_expression** `sReturn == SQL_SUCCESS`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L175) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L175) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L175) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L177) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_LONG, &nOwnerNum, 0, &cbOwnerNum)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L178) **call_expression** `::SQLGetData(pConn->hStmt, 2, SQL_C_LONG, &nVehicleCardMID, 0, &cbVehicleCardMID)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L179) **call_expression** `::SQLGetData(pConn->hStmt, 3, SQL_C_LONG, &nVehicleCardSID, 0, &cbVehicleCardSID)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L180) **call_expression** `::SQLGetData(pConn->hStmt, 4, SQL_C_LONG, &nType, 0, &cbType)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L181) **call_expression** `::SQLGetData(pConn->hStmt, 5, SQL_C_LONG, &nFull, 0, &cbFull)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L182) **call_expression** `::SQLGetData(pConn->hStmt, 6, SQL_C_LONG, &nBooster, 0, &cbBooster)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L184) **assignment_expression** `pVehicle->m_dwOwner = (DWORD) nOwnerNum`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L184) **cast_expression** `(DWORD) nOwnerNum`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L185) **assignment_expression** `pVehicle->m_sVehicleID.wMainID = (WORD) nVehicleCardMID`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L185) **cast_expression** `(WORD) nVehicleCardMID`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L186) **assignment_expression** `pVehicle->m_sVehicleID.wSubID = (WORD) nVehicleCardSID`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L186) **cast_expression** `(WORD) nVehicleCardSID`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L187) **assignment_expression** `pVehicle->m_emTYPE = VEHICLE_TYPE(nType)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L187) **call_expression** `VEHICLE_TYPE(nType)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L188) **assignment_expression** `pVehicle->m_nFull = nFull`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L189) **assignment_expression** `pVehicle->m_bBooster = (nBooster == 1)? true:false`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L189) **binary_expression** `nBooster == 1`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L189) **conditional_expression** `(nBooster == 1)? true:false`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L190) **update_expression** `nRowCount++`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L194) **break_statement** `break;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L196) **call_expression** `Sleep( 0 )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L199) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L202) **binary_expression** `nRowCount == 1`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L202) **if_statement** `if (nRowCount == 1)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L204) **assignment_expression** `nRowCount = 0`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L208) **call_expression** `CConsoleMessage::GetInstance()`
- [L208–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L208-L209) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>"), nVehicleNum, nCharNum )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L209) **call_expression** `_T("<string>")`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L211) **return_statement** `return DB_ROWCNT_ERROR;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L215) **binary_expression** `GetVehicleInven( pVehicle, nVehicleNum, nCharNum ) == DB_ERROR`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L215) **call_expression** `GetVehicleInven( pVehicle, nVehicleNum, nCharNum )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L215) **if_statement** `if ( GetVehicleInven( pVehicle, nVehicleNum, nCharNum ) == DB_ERROR)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L215) **return_statement** `return DB_ERROR;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L218) **binary_expression** `GetVehicleColor( pVehicle, nVehicleNum, nCharNum ) == DB_ERROR`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L218) **call_expression** `GetVehicleColor( pVehicle, nVehicleNum, nCharNum )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L218) **if_statement** `if ( GetVehicleColor( pVehicle, nVehicleNum, nCharNum ) == DB_ERROR)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L218) **return_statement** `return DB_ERROR;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L220) **return_statement** `return DB_OK;`

### COdbcManager::GetVehicleInven — [L228–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L228-L254)

`int COdbcManager::GetVehicleInven( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L233) **binary_expression** `pVehicle == NULL`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L233) **if_statement** `if (pVehicle == NULL)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L235) **call_expression** `Print(_T("<string>"))`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L235) **call_expression** `_T("<string>")`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L236) **return_statement** `return DB_ERROR;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L240) **init_declarator** `nReturn = 0`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L243) **assignment_expression** `nReturn = m_pGameDB->ReadImageVehicle("<string>", nVehicleNum, nCharNum, ByteStream)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L243) **call_expression** `m_pGameDB->ReadImageVehicle("<string>", nVehicleNum, nCharNum, ByteStream)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L245) **binary_expression** `nReturn == DB_ERROR`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L245) **if_statement** `if (nReturn == DB_ERROR)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L247) **return_statement** `return DB_ERROR;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L251) **call_expression** `SETPUTONITEMS_BYBUF( pVehicle->m_PutOnItems, ByteStream )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L252) **return_statement** `return DB_OK;`

### COdbcManager::SetVehicleInven — [L260–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L260-L291)

`int COdbcManager::SetVehicleInven( int nVehicle, int nCharNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L265) **binary_expression** `nVehicle <= 0`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L265) **if_statement** `if (nVehicle <= 0)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L267) **call_expression** `Print(_T("<string>"))`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L267) **call_expression** `_T("<string>")`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L268) **return_statement** `return DB_ERROR;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L271) **init_declarator** `pBuffer = NULL`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L272) **init_declarator** `dwSize = 0`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L273) **init_declarator** `nResult = 0`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L274) **call_expression** `ByteStream.GetBuffer( pBuffer, dwSize )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L275) **binary_expression** `pBuffer != NULL`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L275) **if_statement** `if (pBuffer != NULL)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L278) **binary_expression** `strnVehicleInven << _T("<string>")`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L278) **call_expression** `_T("<string>")`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L279) **binary_expression** `strnVehicleInven <<"<string>"`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L279) **binary_expression** `strnVehicleInven <<"<string>" << nVehicle`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L279) **binary_expression** `strnVehicleInven <<"<string>" << nVehicle << "<string>"`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L279) **binary_expression** `strnVehicleInven <<"<string>" << nVehicle << "<string>"<< nCharNum`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L279) **binary_expression** `strnVehicleInven <<"<string>" << nVehicle << "<string>"<< nCharNum << "<string>"`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L280) **binary_expression** `strnVehicleInven << std::ends`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L281) **assignment_expression** `nResult = m_pGameDB->WriteImage( strnVehicleInven, (DWORD) nVehicle, (BYTE *) pBuffer, dwSize )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L281) **call_expression** `m_pGameDB->WriteImage( strnVehicleInven, (DWORD) nVehicle, (BYTE *) pBuffer, dwSize )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L281) **cast_expression** `(BYTE *) pBuffer`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L281) **cast_expression** `(DWORD) nVehicle`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L283) **call_expression** `strnVehicleInven.freeze( false )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L284) **assignment_expression** `pBuffer = NULL`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L285) **return_statement** `return nResult;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L289) **return_statement** `return DB_ERROR;`

### COdbcManager::GetVehicleColor — [L294–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L294-L316)

`int COdbcManager::GetVehicleColor( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L296) **binary_expression** `pVehicle == NULL`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L296) **if_statement** `if (pVehicle == NULL)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L298) **call_expression** `Print(_T("<string>"))`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L298) **call_expression** `_T("<string>")`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L299) **return_statement** `return DB_ERROR;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L303) **init_declarator** `nReturn = 0`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L305) **assignment_expression** `nReturn = m_pGameDB->ReadImageVehicle("<string>", nVehicleNum, nCharNum, ByteStream)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L305) **call_expression** `m_pGameDB->ReadImageVehicle("<string>", nVehicleNum, nCharNum, ByteStream)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L307) **binary_expression** `nReturn == DB_ERROR`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L307) **if_statement** `if (nReturn == DB_ERROR)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L309) **return_statement** `return DB_ERROR;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L313) **call_expression** `pVehicle->SETCOLORS_BYBUF( ByteStream )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L314) **return_statement** `return DB_OK;`

### COdbcManager::SetVehicleColor — [L319–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L319-L347)

`int COdbcManager::SetVehicleColor( int nVehicle, int nCharNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L321) **binary_expression** `nVehicle <= 0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L321) **if_statement** `if (nVehicle <= 0)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L323) **call_expression** `Print(_T("<string>"))`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L323) **call_expression** `_T("<string>")`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L324) **return_statement** `return DB_ERROR;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L327) **init_declarator** `pBuffer = NULL`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L328) **init_declarator** `dwSize = 0`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L329) **init_declarator** `nResult = 0`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L330) **call_expression** `ByteStream.GetBuffer( pBuffer, dwSize )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L331) **binary_expression** `pBuffer != NULL`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L331) **if_statement** `if (pBuffer != NULL)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L334) **binary_expression** `strnVehicleColor << _T("<string>")`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L334) **call_expression** `_T("<string>")`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L335) **binary_expression** `strnVehicleColor <<"<string>"`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L335) **binary_expression** `strnVehicleColor <<"<string>" << nVehicle`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L335) **binary_expression** `strnVehicleColor <<"<string>" << nVehicle << "<string>"`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L335) **binary_expression** `strnVehicleColor <<"<string>" << nVehicle << "<string>"<< nCharNum`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L335) **binary_expression** `strnVehicleColor <<"<string>" << nVehicle << "<string>"<< nCharNum << "<string>"`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L336) **binary_expression** `strnVehicleColor << std::ends`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L337) **assignment_expression** `nResult = m_pGameDB->WriteImage( strnVehicleColor, (DWORD) nVehicle, (BYTE *) pBuffer, dwSize )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L337) **call_expression** `m_pGameDB->WriteImage( strnVehicleColor, (DWORD) nVehicle, (BYTE *) pBuffer, dwSize )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L337) **cast_expression** `(BYTE *) pBuffer`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L337) **cast_expression** `(DWORD) nVehicle`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L339) **call_expression** `strnVehicleColor.freeze( false )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L340) **assignment_expression** `pBuffer = NULL`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L341) **return_statement** `return nResult;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L345) **return_statement** `return DB_ERROR;`

## Call-name cross-reference candidates
- [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L40), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L60), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L84), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L94), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L114)
- [`FreeConnection`](../../symbols/36.md#sym-369d4899ec284e99d7851ddccb89365c2929c299): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L151), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L170), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L199)
- [`GetBuffer`](../../symbols/e1.md#sym-e179077f5b191d92bcc76b1b276ac334f3d44b14): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L274), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L330)
- [`GetConnection`](../../symbols/62.md#sym-620dc387f5112b751d6e840225c830fa8ce606a5): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L134)
- [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L150), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L169)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L208)
- [`GetVehicleColor`](../../symbols/8c.md#sym-8c3cc417ef7a7996828cd1c061ec1a849a4eefbf): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L218)
- [`GetVehicleInven`](../../symbols/20.md#sym-20caba28d26fcfed84cc79107e4b8e8663a19d26): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L215)
- [`Print`](../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L27), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L53), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L77), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L107), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L130), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L149), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L150), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L169), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L235), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L267), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L298), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L323)
- [`ReadImageVehicle`](../../symbols/65.md#sym-65142a1d88e6f205e8371a68001586b4c41a716f): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L243), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L305)
- [`SETCOLORS_BYBUF`](../../symbols/db.md#sym-db602559cfb12d0f5f90bcd1905556f57ecbaa96): [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L313)
- [`SETPUTONITEMS_BYBUF`](../../symbols/15.md#sym-152cf73a0596de35e4b246bfdc9375a482e7b90f): [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L251)
- [`SQLExecDirect`](../../symbols/2c.md#sym-2c536c4eed9a4cd883b46ca85f3d32bcb3efe359): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L143)
- [`SQLFetch`](../../symbols/d9.md#sym-d963a5ae05b5e85ad4c7aa6ed83b517dd409bd54): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L165)
- [`SQLGetData`](../../symbols/7d.md#sym-7dbadec5357766cb0f3aa83e90979484b61af084): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L177), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L178), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L179), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L180), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L181), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L182)
- [`Sleep`](../../symbols/3c.md#sym-3cac34e674464c2b62286054cd9a2d2c81149efc): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L196)
- [`VEHICLE_TYPE`](../../symbols/21.md#sym-21c408b3c3ad170a9031ef8e644d93af48c23641): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L187)
- [`WriteDatabase`](../../symbols/ef.md#sym-eff106914298a01d865e9095522a4285c61b9e44): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L208)
- [`WriteImage`](../../symbols/12.md#sym-121a6be5359c0b79bf6beb513b8db4ff6ec80969): [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L281), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L337)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L27), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L53), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L77), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L107), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L130), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L209), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L235), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L267), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L278), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L298), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L323), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L334)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L32), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L58), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L82), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L92), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L112), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L139)
- [`freeze`](../../symbols/ad.md#sym-adcdee7c29e76d6c7249456e6ff99ae44efe9e6e): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L283), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L339)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L20) `const TCHAR* szVehicleName,`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L124) `GLVEHICLE* pVehicle,`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L192) `else`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L206) `else`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L229) `GLVEHICLE* pVehicle,`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L249) `else`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L287) `else`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L294) `int COdbcManager::GetVehicleColor( GLVEHICLE* pVehicle, int nVehicleNum, int nCharNum )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L311) `else`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_OdbcGameVehicle.cpp#L343) `else`
