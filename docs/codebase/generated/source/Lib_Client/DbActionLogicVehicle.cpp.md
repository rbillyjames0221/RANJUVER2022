# RanSource/Lib_Client/DbActionLogicVehicle.cpp

Source: [RanSource/Lib_Client/DbActionLogicVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp)

- Encoding: `cp949`; lines: 308
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L2) `./DbActionLogic.h` — relative-exact: [RanSource/Lib_Client/DbActionLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogic.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L3) `../Lib_Network/s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L5) `../Lib_Network/s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L6) `../Lib_Network/s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L10) `#endif`

## Function list
- [L23–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L23-L39) `CCreateVehicle::CCreateVehicle( DWORD dwClientID, DWORD dwCharNum, const TCHAR* szVehicleName, int nVehicleType, int nVehicleCardMID, int nVehicleCardSID ) : m_dwCharNum ( dwCharNum ) , m_nVehicleType(nVehicleType) , m_nVehicleCardMID(nVehicleCardMID) , m_nVehicleCardSID(nVehicleCardSID)` → [`CCreateVehicle`](../../symbols/4c.md#sym-4c87ecea0ea2c645e50ecc8658d2ab1703612f92)
- [L41–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L41-L77) `int CCreateVehicle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L83–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L83-L101) `CGetVehicle::CGetVehicle( GLVEHICLE* pVehicle, DWORD dwVehicleNum, DWORD dwClientID, DWORD dwCharNum, bool bLMTItemCheck, bool bCardInfo, bool bTrade ) : m_pVehicle( pVehicle ) , m_dwVehicleNum ( dwVehicleNum ) , m_dwCharNum ( dwCharNum ) , m_bLMTItemCheck ( bLMTItemCheck ) , m_bCardInfo ( bCardInfo ) , m_bTrade ( bTrade )` → [`CGetVehicle`](../../symbols/b8.md#sym-b8b884d1a73c208bf6d6b10b00a89cedbaa748fd)
- [L103–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L103-L149) `int CGetVehicle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L152–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L152-L163) `CSetVehicleBooster::CSetVehicleBooster( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, bool bBooster ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum ) , m_bBooster( bBooster )` → [`CSetVehicleBooster`](../../symbols/de.md#sym-de17c49f0e94e03ddae4264cbd782ca16751246a)
- [L166–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L166-L169) `int CSetVehicleBooster::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L176–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L176-L187) `CSetVehicleBattery::CSetVehicleBattery( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, int nVehicleBttery ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum ) , m_nVehicleBttery( nVehicleBttery )` → [`CSetVehicleBattery`](../../symbols/81.md#sym-81c04733dce3169f9df21533f1202703a8a50ab0)
- [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L190-L193) `int CSetVehicleBattery::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L196–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L196-L214) `CGetVehicleBattery::CGetVehicleBattery( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, SNATIVEID sItemID, WORD wCureVolume, BOOL bRatio, SNATIVEID sBatteryID, VEHICLE_TYPE emType ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum ) , m_sItemID ( sItemID ) , m_wCureVolume( wCureVolume ) , m_bRatio ( bRatio ) , m_sBatteryID ( sBatteryID ) , m_emType( emType )` → [`CGetVehicleBattery`](../../symbols/2d.md#sym-2d55255322a8f7815ed63357132e089c35dbc319)
- [L217–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L217-L245) `int CGetVehicleBattery::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L254–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L254-L263) `CDeleteVehicle::CDeleteVehicle( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum )` → [`CDeleteVehicle`](../../symbols/10.md#sym-10c6fba8203f0a9663d6754026cd32fd08411133)
- [L265–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L265-L268) `int CDeleteVehicle::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L275–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L275-L286) `CSetVehicleInven::CSetVehicleInven( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, GLVEHICLE* pVehicle ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum(nVehicleNum)` → [`CSetVehicleInven`](../../symbols/d8.md#sym-d8f78707ff5457815b627e7036a3ea8f4ac9662d)
- [L288–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L288-L294) `int CSetVehicleInven::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L297–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L297-L303) `CSetVehicleColor::CSetVehicleColor( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, GLVEHICLE* pVehicle ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum(nVehicleNum)` → [`CSetVehicleColor`](../../symbols/99.md#sym-993301f825db1715b9d19e4b2031fbce1d7cf3f3)
- [L305–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L305-L308) `int CSetVehicleColor::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)

### CCreateVehicle::CCreateVehicle — [L23–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L23-L39)

`CCreateVehicle::CCreateVehicle( DWORD dwClientID, DWORD dwCharNum, const TCHAR* szVehicleName, int nVehicleType, int nVehicleCardMID, int nVehicleCardSID ) : m_dwCharNum ( dwCharNum ) , m_nVehicleType(nVehicleType) , m_nVehicleCardMID(nVehicleCardMID) , m_nVehicleCardSID(nVehicleCardSID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L36) **assignment_expression** `m_dwClient = dwClientID`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L37) **assignment_expression** `m_strVehicleName = szVehicleName`

### CCreateVehicle::Execute — [L41–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L41-L77)

`int CCreateVehicle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L43-L48) **call_expression** `m_pDbManager->CreateVehicle( m_dwCharNum, m_strVehicleName.GetString(), m_nVehicleType, m_nVehicleCardMID, m_nVehicleCardSID )`
- [L43–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L43-L48) **init_declarator** `nResult = m_pDbManager->CreateVehicle( m_dwCharNum, m_strVehicleName.GetString(), m_nVehicleType, m_nVehicleCardMID, m_nVehicleCardSID )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L44) **call_expression** `m_strVehicleName.GetString()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L53) **binary_expression** `nResult != DB_ERROR`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L53) **if_statement** `if ( nResult != DB_ERROR )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L55) **assignment_expression** `InternalMsg.emTYPE = (VEHICLE_TYPE)m_nVehicleType`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L55) **cast_expression** `(VEHICLE_TYPE)m_nVehicleType`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L56) **assignment_expression** `InternalMsg.sVehicleID.wMainID = m_nVehicleCardMID`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L57) **assignment_expression** `InternalMsg.sVehicleID.wSubID = m_nVehicleCardSID`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L58) **assignment_expression** `InternalMsg.dwVehicleID = nResult`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L59) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L59) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L60) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L60) **cast_expression** `(char*) &InternalMsg`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L66) **call_expression** `GLGaeaServer::GetInstance()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L66) **call_expression** `GLGaeaServer::GetInstance().GetCharID ( m_dwCharNum )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L66) **init_declarator** `pOwner = GLGaeaServer::GetInstance().GetCharID ( m_dwCharNum )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L67) **if_statement** `if ( pOwner )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L69) **init_declarator** `& sItemCustom = pOwner->m_PutOnItems[SLOT_VEHICLE]`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L70) **assignment_expression** `sItemCustom.dwVehicleID = 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L70) **binary_expression** `sItemCustom.sNativeID != NATIVEID_NULL()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L70) **call_expression** `NATIVEID_NULL()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L70) **if_statement** `if ( sItemCustom.sNativeID != NATIVEID_NULL() )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L72) **assignment_expression** `pOwner->m_bGetVehicleFromDB = false`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L76) **return_statement** `return nResult;`

### CGetVehicle::CGetVehicle — [L83–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L83-L101)

`CGetVehicle::CGetVehicle( GLVEHICLE* pVehicle, DWORD dwVehicleNum, DWORD dwClientID, DWORD dwCharNum, bool bLMTItemCheck, bool bCardInfo, bool bTrade ) : m_pVehicle( pVehicle ) , m_dwVehicleNum ( dwVehicleNum ) , m_dwCharNum ( dwCharNum ) , m_bLMTItemCheck ( bLMTItemCheck ) , m_bCardInfo ( bCardInfo ) , m_bTrade ( bTrade )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L100) **assignment_expression** `m_dwClient = dwClientID`

### CGetVehicle::Execute — [L103–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L103-L149)

`int CGetVehicle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L105-L107) **call_expression** `m_pDbManager->GetVehicle( m_pVehicle, m_dwVehicleNum, m_dwCharNum )`
- [L105–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L105-L107) **init_declarator** `nResult = m_pDbManager->GetVehicle( m_pVehicle, m_dwVehicleNum, m_dwCharNum )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L109) **binary_expression** `nResult == DB_OK`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L109) **if_statement** `if ( nResult == DB_OK )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L112) **assignment_expression** `InternalMsg.pVehicle = m_pVehicle`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L113) **assignment_expression** `InternalMsg.dwVehicleNum = m_dwVehicleNum`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L114) **assignment_expression** `InternalMsg.bLMTItemCheck = m_bLMTItemCheck`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L115) **assignment_expression** `InternalMsg.bCardInfo = m_bCardInfo`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L116) **assignment_expression** `InternalMsg.bTrade = m_bTrade`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L118) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L118) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L119) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L119) **cast_expression** `(char*) &InternalMsg`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L121) **binary_expression** `nResult == DB_ROWCNT_ERROR`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L121) **if_statement** `if ( nResult == DB_ROWCNT_ERROR )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L126) **assignment_expression** `InternalMsg.bLMTItemCheck = m_bLMTItemCheck`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L127) **assignment_expression** `InternalMsg.bCardInfo = m_bCardInfo`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L128) **assignment_expression** `InternalMsg.bTrade = m_bTrade`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L130) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L130) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L131) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L131) **cast_expression** `(char*) &InternalMsg`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L133) **call_expression** `SAFE_DELETE ( m_pVehicle )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L137) **call_expression** `GLGaeaServer::GetInstance()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L137) **call_expression** `GLGaeaServer::GetInstance().GetCharID ( m_dwCharNum )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L137) **init_declarator** `pOwner = GLGaeaServer::GetInstance().GetCharID ( m_dwCharNum )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L138) **if_statement** `if ( pOwner )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L140) **assignment_expression** `pOwner->m_bGetVehicleFromDB = false`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L143) **call_expression** `SAFE_DELETE ( m_pVehicle )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L148) **return_statement** `return nResult;`

### CSetVehicleBooster::CSetVehicleBooster — [L152–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L152-L163)

`CSetVehicleBooster::CSetVehicleBooster( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, bool bBooster ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum ) , m_bBooster( bBooster )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L162) **assignment_expression** `m_dwClient = dwClientID`

### CSetVehicleBooster::Execute — [L166–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L166-L169)

`int CSetVehicleBooster::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L168) **call_expression** `m_pDbManager->SetVehicleBooster( m_nVehicleNum, m_dwCharNum, m_bBooster )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L168) **return_statement** `return m_pDbManager->SetVehicleBooster( m_nVehicleNum, m_dwCharNum, m_bBooster );`

### CSetVehicleBattery::CSetVehicleBattery — [L176–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L176-L187)

`CSetVehicleBattery::CSetVehicleBattery( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, int nVehicleBttery ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum ) , m_nVehicleBttery( nVehicleBttery )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L186) **assignment_expression** `m_dwClient = dwClientID`

### CSetVehicleBattery::Execute — [L190–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L190-L193)

`int CSetVehicleBattery::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L192) **call_expression** `m_pDbManager->SetVehicleBattery( m_nVehicleNum, m_dwCharNum, m_nVehicleBttery )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L192) **return_statement** `return m_pDbManager->SetVehicleBattery( m_nVehicleNum, m_dwCharNum, m_nVehicleBttery );`

### CGetVehicleBattery::CGetVehicleBattery — [L196–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L196-L214)

`CGetVehicleBattery::CGetVehicleBattery( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, SNATIVEID sItemID, WORD wCureVolume, BOOL bRatio, SNATIVEID sBatteryID, VEHICLE_TYPE emType ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum ) , m_sItemID ( sItemID ) , m_wCureVolume( wCureVolume ) , m_bRatio ( bRatio ) , m_sBatteryID ( sBatteryID ) , m_emType( emType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L213) **assignment_expression** `m_dwClient = dwClientID`

### CGetVehicleBattery::Execute — [L217–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L217-L245)

`int CGetVehicleBattery::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L220) **call_expression** `m_pDbManager->GetVehicleBattery( m_nVehicleNum, m_dwCharNum )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L220) **init_declarator** `nResult = m_pDbManager->GetVehicleBattery( m_nVehicleNum, m_dwCharNum )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L224) **binary_expression** `nResult != DB_ERROR`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L224) **if_statement** `if ( nResult != DB_ERROR )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L226) **assignment_expression** `InternalMsg.dwVehicleID = m_nVehicleNum`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L227) **assignment_expression** `InternalMsg.sItemID = m_sItemID`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L228) **assignment_expression** `InternalMsg.nFull = nResult`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L229) **assignment_expression** `InternalMsg.wCureVolume = m_wCureVolume`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L230) **assignment_expression** `InternalMsg.bRatio = m_bRatio`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L231) **assignment_expression** `InternalMsg.sBatteryID = m_sBatteryID`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L232) **assignment_expression** `InternalMsg.emFB = EMVEHICLE_REQ_GET_BATTERY_FROMDB_OK`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L233) **assignment_expression** `InternalMsg.emType = m_emType`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L237) **assignment_expression** `InternalMsg.emFB = EMVEHICLE_REQ_GET_BATTERY_FROMDB_FAIL`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L240) **call_expression** `reinterpret_cast<CFieldServer*> (pServer)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L240) **init_declarator** `* pTemp = reinterpret_cast<CFieldServer*> (pServer)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L241) **call_expression** `pTemp->InsertMsg ( m_dwClient, (char*) &InternalMsg )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L241) **cast_expression** `(char*) &InternalMsg`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L244) **return_statement** `return 0;`

### CDeleteVehicle::CDeleteVehicle — [L254–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L254-L263)

`CDeleteVehicle::CDeleteVehicle( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum( nVehicleNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L262) **assignment_expression** `m_dwClient = dwClientID`

### CDeleteVehicle::Execute — [L265–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L265-L268)

`int CDeleteVehicle::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L267) **call_expression** `m_pDbManager->DeleteVehicle( m_nVehicleNum, m_dwCharNum )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L267) **return_statement** `return m_pDbManager->DeleteVehicle( m_nVehicleNum, m_dwCharNum );`

### CSetVehicleInven::CSetVehicleInven — [L275–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L275-L286)

`CSetVehicleInven::CSetVehicleInven( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, GLVEHICLE* pVehicle ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum(nVehicleNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L284) **assignment_expression** `m_dwClient = dwClientID`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L285) **call_expression** `pVehicle->GETPUTONITEMS_BYBUF( m_ByteStream )`

### CSetVehicleInven::Execute — [L288–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L288-L294)

`int CSetVehicleInven::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L290-L293) **call_expression** `m_pDbManager->SetVehicleInven( m_nVehicleNum, m_dwCharNum, m_ByteStream)`
- [L290–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L290-L293) **return_statement** `return m_pDbManager->SetVehicleInven( m_nVehicleNum, m_dwCharNum, m_ByteStream);`

### CSetVehicleColor::CSetVehicleColor — [L297–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L297-L303)

`CSetVehicleColor::CSetVehicleColor( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, GLVEHICLE* pVehicle ) : m_dwCharNum ( dwCharNum ) , m_nVehicleNum(nVehicleNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L301) **assignment_expression** `m_dwClient = dwClientID`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L302) **call_expression** `pVehicle->GETCOLORS_BYBUF( m_ByteStream )`

### CSetVehicleColor::Execute — [L305–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L305-L308)

`int CSetVehicleColor::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L307) **call_expression** `m_pDbManager->SetVehicleColor( m_nVehicleNum, m_dwCharNum, m_ByteStream)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L307) **return_statement** `return m_pDbManager->SetVehicleColor( m_nVehicleNum, m_dwCharNum, m_ByteStream);`

## Call-name cross-reference candidates
- [`CreateVehicle`](../../symbols/f0.md#sym-f079c4f07dcdb5b49b160b92fd62eeb4e7eade84): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L43)
- [`DeleteVehicle`](../../symbols/f0.md#sym-f03ec81f7ef8541bca4efa6fec76f4baa400eaa8): [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L267)
- [`GETCOLORS_BYBUF`](../../symbols/c3.md#sym-c356b17c80f4d98c835b69257379b79b894b0651): [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L302)
- [`GETPUTONITEMS_BYBUF`](../../symbols/f6.md#sym-f6cf23335515f39ec3ef028c3ffc48403985c4c6): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L285)
- [`GetCharID`](../../symbols/20.md#sym-20a27dcb58d13a5d443b3abb867880a16d750213): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L66), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L137)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L66), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L137)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L44)
- [`GetVehicle`](../../symbols/74.md#sym-74073f053ae7e4152ab5d95b64a54afc2bc24183): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L105)
- [`GetVehicleBattery`](../../symbols/6c.md#sym-6cf37b185f47b7e8eb5bc9c3bb5cccc6bbc4c4e1): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L220)
- [`InsertMsg`](../../symbols/c8.md#sym-c818362871dd8f6f21a94cbfce52bbb9f9abafa8): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L60), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L119), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L131), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L241)
- [`NATIVEID_NULL`](../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L70)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L133), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L143)
- [`SetVehicleBattery`](../../symbols/c4.md#sym-c4b0815dec5e708cddd5898708cb4c6021882230): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L192)
- [`SetVehicleBooster`](../../symbols/62.md#sym-62d11b21b06dddcac4a5c2519074765a5d2c6742): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L168)
- [`SetVehicleColor`](../../symbols/0c.md#sym-0caa63b35ab4e7f8c2013f86bca09e785eef3dbc): [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L307)
- [`SetVehicleInven`](../../symbols/8a.md#sym-8a4b48dcb07192b96ee9ea77e54607d68392c7bc): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L290)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L59), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L118), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L130), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L240)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L26) `const TCHAR* szVehicleName,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L41) `int CCreateVehicle::Execute(CServer* pServer)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L62) `else`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L84) `GLVEHICLE* pVehicle,`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L103) `int CGetVehicle::Execute(CServer* pServer)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L135) `else`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L166) `int CSetVehicleBooster::Execute(CServer* pServer)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L190) `int CSetVehicleBattery::Execute(CServer* pServer)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L217) `int CGetVehicleBattery::Execute(CServer* pServer)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L235) `else`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L265) `int CDeleteVehicle::Execute(CServer* pServer)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L279) `GLVEHICLE* pVehicle`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L288) `int CSetVehicleInven::Execute(CServer* pServer)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L297) `CSetVehicleColor::CSetVehicleColor( DWORD dwClientID, DWORD dwCharNum, int nVehicleNum, GLVEHICLE* pVehicle )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DbActionLogicVehicle.cpp#L305) `int CSetVehicleColor::Execute(CServer* pServer)`
