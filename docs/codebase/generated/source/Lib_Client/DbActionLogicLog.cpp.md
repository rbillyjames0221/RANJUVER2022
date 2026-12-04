# RanSource/Lib_Client/DbActionLogicLog.cpp

Source: [RanSource/Lib_Client/DbActionLogicLog.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp)

- Encoding: `cp949`; lines: 191
- Parsed function definitions: 20; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L2) `./DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L6) `#endif`

## Function list
- [L11–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L11-L21) `CLogPartyMatch::CLogPartyMatch( int nSGNum, int nSvrNum, WORD wWin, WORD wLost ) : m_nSGNum(nSGNum) , m_nSvrNum(nSvrNum) , m_wWin(wWin) , m_wLost(wLost)` → [`CLogPartyMatch`](../../symbols/86.md#sym-862508e795390877013cc4a8dd417eb3164b625d)
- [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L23-L28) `int CLogPartyMatch::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L33-L37) `CLogItemExchange::CLogItemExchange( const SLOGITEMEXCHANGE &sEXCHANGE )` → [`CLogItemExchange`](../../symbols/06.md#sym-0655965e7fadb968eb14d5bc0f526143a938bf9a)
- [L39–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L39-L44) `int CLogItemExchange::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L49-L53) `CLogMoneyExchange::CLogMoneyExchange( const SLOGMONEYEXCHANGE &_sLOG )` → [`CLogMoneyExchange`](../../symbols/1f.md#sym-1f5df199d6ef2ab5a8cee8e96be3e0696e78b0f9)
- [L55–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L55-L60) `int CLogMoneyExchange::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L65–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L65-L69) `CLogItemConversion::CLogItemConversion( const SLOGITEMCONVERSION &_sLOG )` → [`CLogItemConversion`](../../symbols/b4.md#sym-b4304dab7ee85eedf38679fffadcb0a2ad80e2b0)
- [L71–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L71-L76) `int CLogItemConversion::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L82-L86) `CLogRandomItem::CLogRandomItem( const SLOGRANDOMOPTION& sLOG )` → [`CLogRandomItem`](../../symbols/b6.md#sym-b6bfa22092f2f781bef12f09c54b81cffdbfdf2a)
- [L88–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L88-L93) `int CLogRandomItem::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L99-L102) `CLogPetAction::CLogPetAction( const SLOGPETACTION& sLOG )` → [`CLogPetAction`](../../symbols/dc.md#sym-dc1bf4114f6e398a0a3a317cc60e2fe2337ff574)
- [L104–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L104-L108) `int CLogPetAction::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L115-L118) `CLogVehicleAction::CLogVehicleAction( const SLOGVEHICLEACTION& sLOG )` → [`CLogVehicleAction`](../../symbols/24.md#sym-2443ced0405d0c33dce89caeb9bfeafddaab6c81)
- [L120–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L120-L124) `int CLogVehicleAction::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L132–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L132-L140) `CLogAppeal::CLogAppeal( int nSGNum, int nChaNum, CString strMsg ) : m_nSGNum( nSGNum ) , m_nChaNum( nChaNum )` → [`CLogAppeal`](../../symbols/9c.md#sym-9cabf74788890592ab4fb96674947f7ac738c6db)
- [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L142-L146) `int CLogAppeal::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L154–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L154-L164) `CLogHackProgram::CLogHackProgram( int nUserNum, int nChaNum, int nHackProgramNum, TCHAR* szINFO ) : m_nUserNum( nUserNum ) , m_nChaNum( nChaNum ) , m_nHackProgramNum( nHackProgramNum )` → [`CLogHackProgram`](../../symbols/6b.md#sym-6b60d259b61441ee0e05cf391ff7b52d09beac9b)
- [L166–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L166-L176) `int CLogHackProgram::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L181-L185) `CLogAction::CLogAction( const SLOGACTION &_sLOG )` → [`CLogAction`](../../symbols/89.md#sym-89d8f64fcedcb48c606f919c80933aaa1823dcec)
- [L187–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L187-L191) `int CLogAction::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CLogPartyMatch::CLogPartyMatch — [L11–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L11-L21)

`CLogPartyMatch::CLogPartyMatch( int nSGNum, int nSvrNum, WORD wWin, WORD wLost ) : m_nSGNum(nSGNum) , m_nSvrNum(nSvrNum) , m_wWin(wWin) , m_wLost(wLost)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CLogPartyMatch::Execute — [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L23-L28)

`int CLogPartyMatch::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L26) **call_expression** `m_pDbManager->LogPartyMatch( m_nSGNum, m_nSvrNum, m_wWin, m_wLost )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L27) **return_statement** `return NET_OK;`

### CLogItemExchange::CLogItemExchange — [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L33-L37)

`CLogItemExchange::CLogItemExchange( const SLOGITEMEXCHANGE &sEXCHANGE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L36) **assignment_expression** `m_sEXCHANGE = sEXCHANGE`

### CLogItemExchange::Execute — [L39–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L39-L44)

`int CLogItemExchange::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L42) **call_expression** `m_pDbManager->LogItemExchange( m_sEXCHANGE )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L43) **return_statement** `return NET_OK;`

### CLogMoneyExchange::CLogMoneyExchange — [L49–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L49-L53)

`CLogMoneyExchange::CLogMoneyExchange( const SLOGMONEYEXCHANGE &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L52) **assignment_expression** `m_sLOG = _sLOG`

### CLogMoneyExchange::Execute — [L55–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L55-L60)

`int CLogMoneyExchange::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L58) **call_expression** `m_pDbManager->LogMoneyExchange( m_sLOG )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L59) **return_statement** `return NET_OK;`

### CLogItemConversion::CLogItemConversion — [L65–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L65-L69)

`CLogItemConversion::CLogItemConversion( const SLOGITEMCONVERSION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L68) **assignment_expression** `m_sLOG = _sLOG`

### CLogItemConversion::Execute — [L71–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L71-L76)

`int CLogItemConversion::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L74) **call_expression** `m_pDbManager->LogItemConversion( m_sLOG )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L75) **return_statement** `return NET_OK;`

### CLogRandomItem::CLogRandomItem — [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L82-L86)

`CLogRandomItem::CLogRandomItem( const SLOGRANDOMOPTION& sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L85) **assignment_expression** `m_sLOG = sLOG`

### CLogRandomItem::Execute — [L88–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L88-L93)

`int CLogRandomItem::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L91) **call_expression** `m_pDbManager->LogRandomItem( m_sLOG )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L92) **return_statement** `return NET_OK;`

### CLogPetAction::CLogPetAction — [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L99-L102)

`CLogPetAction::CLogPetAction( const SLOGPETACTION& sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L101) **assignment_expression** `m_sLOG = sLOG`

### CLogPetAction::Execute — [L104–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L104-L108)

`int CLogPetAction::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L106) **call_expression** `m_pDbManager->LogPetAction( m_sLOG )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L107) **return_statement** `return NET_OK;`

### CLogVehicleAction::CLogVehicleAction — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L115-L118)

`CLogVehicleAction::CLogVehicleAction( const SLOGVEHICLEACTION& sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L117) **assignment_expression** `m_sLOG = sLOG`

### CLogVehicleAction::Execute — [L120–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L120-L124)

`int CLogVehicleAction::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L122) **call_expression** `m_pDbManager->LogVehicleAction( m_sLOG )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L123) **return_statement** `return NET_OK;`

### CLogAppeal::CLogAppeal — [L132–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L132-L140)

`CLogAppeal::CLogAppeal( int nSGNum, int nChaNum, CString strMsg ) : m_nSGNum( nSGNum ) , m_nChaNum( nChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L139) **assignment_expression** `m_strMsg = strMsg`

### CLogAppeal::Execute — [L142–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L142-L146)

`int CLogAppeal::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L145) **call_expression** `m_pDbManager->LogAppeal( m_nSGNum, m_nChaNum, m_strMsg )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L145) **return_statement** `return m_pDbManager->LogAppeal( m_nSGNum, m_nChaNum, m_strMsg );`

### CLogHackProgram::CLogHackProgram — [L154–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L154-L164)

`CLogHackProgram::CLogHackProgram( int nUserNum, int nChaNum, int nHackProgramNum, TCHAR* szINFO ) : m_nUserNum( nUserNum ) , m_nChaNum( nChaNum ) , m_nHackProgramNum( nHackProgramNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L163) **call_expression** `StringCchCopy( m_szINFO, CLogHackProgram::MAX_INFO, szINFO )`

### CLogHackProgram::Execute — [L166–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L166-L176)

`int CLogHackProgram::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L169-L175) **call_expression** `m_pDbManager->LogHackProgram( pServer->GetServerGroup(), pServer->GetServerNum(), m_nUserNum, m_nChaNum, m_nHackProgramNum, m_szINFO )`
- [L169–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L169-L175) **return_statement** `return m_pDbManager->LogHackProgram( pServer->GetServerGroup(), pServer->GetServerNum(), m_nUserNum, m_nChaNum, m_nHackProgramNum, m_szINFO );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L170) **call_expression** `pServer->GetServerGroup()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L171) **call_expression** `pServer->GetServerNum()`

### CLogAction::CLogAction — [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L181-L185)

`CLogAction::CLogAction( const SLOGACTION &_sLOG )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L184) **assignment_expression** `m_sLOG = _sLOG`

### CLogAction::Execute — [L187–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L187-L191)

`int CLogAction::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L190) **call_expression** `m_pDbManager->LogAction( m_sLOG )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L190) **return_statement** `return m_pDbManager->LogAction( m_sLOG );`

## Call-name cross-reference candidates
- [`GetServerGroup`](../../symbols/75.md#sym-75ff3b603db574e413f2df79c7f63527493d9fe8): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L170)
- [`GetServerNum`](../../symbols/0b.md#sym-0b710f3b837f4d350bd1f0aab49c3a227205d0e4): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L171)
- [`LogAction`](../../symbols/7e.md#sym-7efd2fa5d2a75a2257fe08c714f9254ee9b731eb): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L190)
- [`LogAppeal`](../../symbols/ef.md#sym-efd476f78bad3cb0184ba70f2f765ed966200832): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L145)
- [`LogHackProgram`](../../symbols/92.md#sym-92eb361db148399d4bd63eb1993015ef78e3f504): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L169)
- [`LogItemConversion`](../../symbols/1b.md#sym-1bcf137a3a2b9fcec1772503308d8955afa2b178): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L74)
- [`LogItemExchange`](../../symbols/2a.md#sym-2a1d65e978f93072ec75a2e727265cf4cb8a1cdd): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L42)
- [`LogMoneyExchange`](../../symbols/bd.md#sym-bdf7ac2faa08e32ea132349ef5fa91f049ac57ad): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L58)
- [`LogPartyMatch`](../../symbols/98.md#sym-98f3dbac5a0c671eef16a7b1c39cc88bc1115d8d): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L26)
- [`LogPetAction`](../../symbols/8b.md#sym-8b0c32d8cdb7924358c10f7e1acf9b42e8874e9f): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L106)
- [`LogRandomItem`](../../symbols/01.md#sym-01dd72fd3123e6e231ab79c7049185660038586f): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L91)
- [`LogVehicleAction`](../../symbols/80.md#sym-80af8522a3b91dc1f9c06a9385f0387a278b112b): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L122)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L163)

## Lexical fallback (review macro or parser coverage)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L24) `CServer* pServer )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L40) `CServer* pServer )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L56) `CServer* pServer )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L72) `CServer* pServer )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L89) `CServer* pServer )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L104) `int CLogPetAction::Execute( CServer* pServer )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L120) `int CLogVehicleAction::Execute( CServer* pServer )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L143) `CServer* pServer )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L158) `TCHAR* szINFO )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L167) `CServer* pServer )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicLog.cpp#L188) `CServer* pServer )`
