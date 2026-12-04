# RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h)

- Encoding: `utf-8-sig`; lines: 134
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L10–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L10-L23) **struct_specifier** `SNET_PASSENGER`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L12) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L14) **field_declaration** `DWORD dwTargetID;`
- [L26–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L26-L47) **struct_specifier** `SNET_PASSENGER_FB`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L28) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L30) **field_declaration** `DWORD dwDriverID;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L31) **field_declaration** `DWORD dwPassengerID;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L32) **field_declaration** `EMPASSENGER_ANS emAns;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L33) **field_declaration** `VEHICLE_TYPE emTYPE;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L34) **field_declaration** `SNATIVEID sVehicleID;`
- [L50–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L50-L68) **struct_specifier** `SNET_PASSENGER_BRD`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L52) **field_declaration** `DWORD dwDriverID;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L53) **field_declaration** `DWORD dwPassengerID;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L54) **field_declaration** `bool bActive;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L55) **field_declaration** `VEHICLE_TYPE emTYPE;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L56) **field_declaration** `SNATIVEID sVehicleID;`
- [L71–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L71-L84) **struct_specifier** `SNET_PASSENGER_TAR`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L73) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L75) **field_declaration** `DWORD dwMasterID;`
- [L87–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L87-L102) **struct_specifier** `SNET_PASSENGER_TAR_ANS`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L89) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L91) **field_declaration** `DWORD dwMasterID;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L92) **field_declaration** `EMPASSENGER_ANS emAns;`
- [L105–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L105-L115) **struct_specifier** `SNET_PASSENGER_CANCEL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L107) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L118–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L118-L130) **struct_specifier** `SNET_PASSENGER_CANCEL_TAR`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L120) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L121) **field_declaration** `EMPASSENGER_CANCEL_TAR emCancel;`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L16-L22) `SNET_PASSENGER () : dwTargetID(0)` → [`SNET_PASSENGER`](../../../symbols/55.md#sym-55bb9f21a84fff66384b61e2178d3d243a4e6513)
- [L36–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L36-L46) `SNET_PASSENGER_FB () : dwDriverID(0), dwPassengerID(0), emTYPE( VEHICLE_TYPE_NONE ), sVehicleID ( NATIVEID_NULL() ), emAns(EMPASSENGER_OK)` → [`SNET_PASSENGER_FB`](../../../symbols/27.md#sym-2705e7540e2e168050cb7793abe41fe4cad6b4f2)
- [L58–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L58-L67) `SNET_PASSENGER_BRD () : dwDriverID(0), dwPassengerID(0), emTYPE( VEHICLE_TYPE_NONE ), sVehicleID ( NATIVEID_NULL() ), bActive(false)` → [`SNET_PASSENGER_BRD`](../../../symbols/d6.md#sym-d6b6ea7723395659e71da8119daf2fdb54d094d3)
- [L77–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L77-L83) `SNET_PASSENGER_TAR () : dwMasterID(0)` → [`SNET_PASSENGER_TAR`](../../../symbols/90.md#sym-908885e5f9b0aacd73ded4a60b891ecf987cb26a)
- [L94–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L94-L101) `SNET_PASSENGER_TAR_ANS () : dwMasterID(0), emAns(EMPASSENGER_OK)` → [`SNET_PASSENGER_TAR_ANS`](../../../symbols/98.md#sym-98f362c825f5eb0bc1871f1fbe7231976ee27411)
- [L109–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L109-L114) `SNET_PASSENGER_CANCEL ()` → [`SNET_PASSENGER_CANCEL`](../../../symbols/45.md#sym-45f67dbe9515bdfd1822f1070005dc26a2827488)
- [L123–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L123-L129) `SNET_PASSENGER_CANCEL_TAR () : emCancel(EMPASSENGER_CANCEL_NORMAL)` → [`SNET_PASSENGER_CANCEL_TAR`](../../../symbols/a4.md#sym-a49f0e21c7367aa95261159d97cc94ac71724d3f)

### SNET_PASSENGER — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L16-L22)

`SNET_PASSENGER () : dwTargetID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L19) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L19) **sizeof_expression** `sizeof(*this)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L20) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L21) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L21) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PASSENGER_FB — [L36–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L36-L46)

`SNET_PASSENGER_FB () : dwDriverID(0), dwPassengerID(0), emTYPE( VEHICLE_TYPE_NONE ), sVehicleID ( NATIVEID_NULL() ), emAns(EMPASSENGER_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L40) **call_expression** `NATIVEID_NULL()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L43) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L43) **sizeof_expression** `sizeof(*this)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L44) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER_FB`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L45) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L45) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PASSENGER_BRD — [L58–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L58-L67)

`SNET_PASSENGER_BRD () : dwDriverID(0), dwPassengerID(0), emTYPE( VEHICLE_TYPE_NONE ), sVehicleID ( NATIVEID_NULL() ), bActive(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L62) **call_expression** `NATIVEID_NULL()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L65) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L65) **sizeof_expression** `sizeof(*this)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L66) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER_BRD`

### SNET_PASSENGER_TAR — [L77–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L77-L83)

`SNET_PASSENGER_TAR () : dwMasterID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L80) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L80) **sizeof_expression** `sizeof(*this)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L81) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER_TAR`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L82) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L82) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PASSENGER_TAR_ANS — [L94–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L94-L101)

`SNET_PASSENGER_TAR_ANS () : dwMasterID(0), emAns(EMPASSENGER_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L98) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L98) **sizeof_expression** `sizeof(*this)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L99) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER_TAR_ANS`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L100) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L100) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PASSENGER_CANCEL — [L109–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L109-L114)

`SNET_PASSENGER_CANCEL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L111) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L111) **sizeof_expression** `sizeof(*this)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L112) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER_CANCEL`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L113) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L113) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_PASSENGER_CANCEL_TAR — [L123–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L123-L129)

`SNET_PASSENGER_CANCEL_TAR () : emCancel(EMPASSENGER_CANCEL_NORMAL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L126) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L126) **sizeof_expression** `sizeof(*this)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L127) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PASSENGER_CANCEL_TAR`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L128) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L128) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L21), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L45), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L82), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L100), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L113), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L128)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L40), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPassengerMsg.h#L62)
