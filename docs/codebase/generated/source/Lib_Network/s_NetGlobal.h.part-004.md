# RanSource/Lib_Network/s_NetGlobal.h — part 4

[Back to file index](s_NetGlobal.h.md)

- [L4393–4403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4393-L4403) `NET_UPDATE_TRACINGCHAR () : updateNum(0)` → [`NET_UPDATE_TRACINGCHAR`](../../symbols/e9.md#sym-e9e156b999c8ceb3a8021a5249b0eb4beb705930)
- [L4415–4422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4415-L4422) `NET_LOG_UPDATE_TRACINGCHAR () : nUserNum(-1)` → [`NET_LOG_UPDATE_TRACINGCHAR`](../../symbols/aa.md#sym-aa770d7c21798e9ac43823b3db505bee09db4a63)
- [L4431–4437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4431-L4437) `NET_TRACING_CHARACTER () : bTracingChar(FALSE)` → [`NET_TRACING_CHARACTER`](../../symbols/f8.md#sym-f8b390a59afd1ef6f3618924dbeabb06b7aac42b)
- [L4449–4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4449-L4455) `VIEWLOGITEMEXCHANGEMAX()` → [`VIEWLOGITEMEXCHANGEMAX`](../../symbols/c7.md#sym-c729a5c334d9d33acd09f8dc9cc898b393fad250)
- [L4468–4472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4468-L4472) `SHOPPURCHASE()` → [`SHOPPURCHASE`](../../symbols/0c.md#sym-0c5ef5365cb7594114d52eb98d32019581593f57)
- [L4474–4479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4474-L4479) `SHOPPURCHASE( const SHOPPURCHASE &value ) : strPurKey(value.strPurKey) , wItemMain(value.wItemMain) , wItemSub(value.wItemSub)` → [`SHOPPURCHASE`](../../symbols/0c.md#sym-0c5ef5365cb7594114d52eb98d32019581593f57)
- [L4481–4488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4481-L4488) `SHOPPURCHASE& operator= ( const SHOPPURCHASE &value )` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L4516–4522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4516-L4522) `NET_REGISTER_INIT() : bInit( false ) , nChannel(0)` → [`NET_REGISTER_INIT`](../../symbols/6f.md#sym-6fc1c6dd9aafdbc47672e96fd78a5e54719a426b)
- [L4538–4549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4538-L4549) `NET_REGISTER_ACTION() : nChannel(0)` → [`NET_REGISTER_ACTION`](../../symbols/ac.md#sym-ac48c949c6da77c87f4213a2855d42d3ec764452)
- [L4594–4600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4594-L4600) `NET_REGISTER_ACTION_FB() : nERRORVAR(0) , emFB(EMREGISTER_FB_ERROR_SERVER)` → [`NET_REGISTER_ACTION_FB`](../../symbols/15.md#sym-15785e1546b855a8c55316cdf15c82a0b380ad3e)
- [L4612–4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L4612-L4620) `NET_REGISTER_ACTION_FB2() : emFB(EMREGISTER_FB2_OK) , nClient(0)` → [`NET_REGISTER_ACTION_FB2`](../../symbols/75.md#sym-756a2f9f32f2cad46ec67a1c47beecdd989a6acd)


### CHA_FRIEND — [L352–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L352-L357)

`CHA_FRIEND() : nChaS(0) , nChaFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L356) **binary_expression** `CHR_ID_LENGTH+1`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L356) **binary_expression** `sizeof(TCHAR) * (CHR_ID_LENGTH+1)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L356) **call_expression** `memset( szCharName, 0, sizeof(TCHAR) * (CHR_ID_LENGTH+1) )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L356) **sizeof_expression** `sizeof(TCHAR)`


### CHA_FRIEND_SMS — [L369–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L369-L375)

`CHA_FRIEND_SMS() : nChaS(0) , nChaFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L373) **binary_expression** `CHR_ID_LENGTH+1`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L373) **binary_expression** `sizeof(TCHAR) * (CHR_ID_LENGTH+1)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L373) **call_expression** `memset( szCharName, 0, sizeof(TCHAR) * (CHR_ID_LENGTH+1) )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L373) **sizeof_expression** `sizeof(TCHAR)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L374) **binary_expression** `sizeof(TCHAR) * (SMS_RECEIVER)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L374) **call_expression** `memset( szPhoneNumber, 0, sizeof(TCHAR) * (SMS_RECEIVER) )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L374) **sizeof_expression** `sizeof(TCHAR)`


### USER_INFO_BASIC — [L388–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L388-L394)

`USER_INFO_BASIC()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L390) **assignment_expression** `nUserNum = 0`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L391) **assignment_expression** `nKeyDirection = 0`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L392) **assignment_expression** `nKey = 0`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L393) **binary_expression** `sizeof(TCHAR) * (GSP_USERID)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L393) **call_expression** `memset( szUserID, 0, sizeof(TCHAR) * (GSP_USERID) )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L393) **sizeof_expression** `sizeof(TCHAR)`


### PER_IO_OPERATION_DATA — [L409–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L409-L423)

`PER_IO_OPERATION_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L411) **assignment_expression** `Overlapped.Internal = 0`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L412) **assignment_expression** `Overlapped.InternalHigh = 0`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L413) **assignment_expression** `Overlapped.Offset = 0`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L414) **assignment_expression** `Overlapped.OffsetHigh = 0`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L415) **assignment_expression** `Overlapped.hEvent = 0`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L416) **assignment_expression** `DataBuf.buf = Buffer`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L417) **assignment_expression** `DataBuf.len = NET_DATA_BUFSIZE`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L418) **assignment_expression** `OperationType = NET_SEND_POSTED`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L419) **assignment_expression** `dwTotalBytes = 0`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L420) **assignment_expression** `dwSndBytes = 0`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L421) **assignment_expression** `dwRcvBytes = 0`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L422) **assignment_expression** `nRefCount = 0`


### Reset — [L425–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L425-L433)

`void Reset(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L427) **assignment_expression** `DataBuf.len = NET_DATA_BUFSIZE`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L428) **assignment_expression** `OperationType = NET_SEND_POSTED`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L429) **assignment_expression** `dwTotalBytes = 0`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L430) **assignment_expression** `dwSndBytes = 0`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L431) **assignment_expression** `dwRcvBytes = 0`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L432) **assignment_expression** `nRefCount = 0`


### G_SERVER_INFO — [L458–478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L458-L478)

`G_SERVER_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L460) **binary_expression** `SERVER_NAME_LENGTH+1`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L460) **binary_expression** `sizeof(char) * (SERVER_NAME_LENGTH+1)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L460) **call_expression** `memset( szServerName, 0, sizeof(char) * (SERVER_NAME_LENGTH+1) )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L460) **sizeof_expression** `sizeof(char)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L461) **binary_expression** `MAX_IP_LENGTH+1`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L461) **binary_expression** `sizeof(char) * (MAX_IP_LENGTH+1)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L461) **call_expression** `memset( szServerIP, 0, sizeof(char) * (MAX_IP_LENGTH+1) )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L461) **sizeof_expression** `sizeof(char)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L462) **binary_expression** `USR_ID_LENGTH+1`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L462) **binary_expression** `sizeof(char) * (USR_ID_LENGTH+1)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L462) **call_expression** `memset( szUserID, 0, sizeof(char) * (USR_ID_LENGTH+1) )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L462) **sizeof_expression** `sizeof(char)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L463) **binary_expression** `USR_PASS_LENGTH+1`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L463) **binary_expression** `sizeof(char) * (USR_PASS_LENGTH+1)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L463) **call_expression** `memset( szUserPass, 0, sizeof(char) * (USR_PASS_LENGTH+1) )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L463) **sizeof_expression** `sizeof(char)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L465) **assignment_expression** `ulServerIP = INADDR_NONE`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L466) **assignment_expression** `nServicePort = 0`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L467) **assignment_expression** `nControlPort = 0`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L468) **assignment_expression** `nServerType = 0`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L469) **assignment_expression** `nServerGroup = 0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L470) **assignment_expression** `nServerNumber = 0`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L471) **assignment_expression** `nServerField = 0`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L472) **assignment_expression** `nServerMaxClient = 0`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L473) **assignment_expression** `nServerCurrentClient = 0`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L474) **assignment_expression** `nServerChannel = 0`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L475) **assignment_expression** `nServerChannelNumber = 0`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L476) **assignment_expression** `nServerChannellMaxClient = 0`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L477) **assignment_expression** `bPk = true`


### operator== — [L480–491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L480-L491)

`bool operator==( const G_SERVER_INFO& lhs, const G_SERVER_INFO& rhs )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L482) **binary_expression** `::strcmp(lhs.szServerIP, rhs.szServerIP) == 0`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L482) **call_expression** `::strcmp(lhs.szServerIP, rhs.szServerIP)`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L482) **if_statement** `if ( (::strcmp(lhs.szServerIP, rhs.szServerIP) == 0) && (lhs.nServicePort == rhs.nServicePort) )`
- [L482–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L482-L483) **binary_expression** `(::strcmp(lhs.szServerIP, rhs.szServerIP) == 0) && (lhs.nServicePort == rhs.nServicePort)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L483) **binary_expression** `lhs.nServicePort == rhs.nServicePort`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L485) **return_statement** `return true;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L489) **return_statement** `return false;`


### G_SERVER_CUR_INFO — [L500–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L500-L504)

`G_SERVER_CUR_INFO() : nServerCurrentClient(0) , nServerMaxClient(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### G_SERVER_CUR_INFO_LOGIN — [L518–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L518-L527)

`G_SERVER_CUR_INFO_LOGIN() : nServicePort(0) , nServerGroup(0) , nServerNumber(0) , nServerCurrentClient(0) , nServerMaxClient(0) , bPK(true)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L526) **binary_expression** `MAX_IP_LENGTH+1`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L526) **binary_expression** `sizeof(char) * (MAX_IP_LENGTH+1)`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L526) **call_expression** `memset( szServerIP, 0, sizeof(char) * (MAX_IP_LENGTH+1) )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L526) **sizeof_expression** `sizeof(char)`


### F_SERVER_INFO — [L540–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L540-L544)

`F_SERVER_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L542) **call_expression** `::memset( this, 0, sizeof(F_SERVER_INFO) )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L542) **sizeof_expression** `sizeof(F_SERVER_INFO)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L543) **assignment_expression** `ulServerIP = INADDR_NONE`


### operator== — [L546–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L546-L557)

`bool operator== ( const F_SERVER_INFO& lhs, const F_SERVER_INFO& rhs )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L548) **binary_expression** `::strcmp(lhs.szServerIP, rhs.szServerIP) == 0`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L548) **call_expression** `::strcmp(lhs.szServerIP, rhs.szServerIP)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L548) **if_statement** `if ( (::strcmp(lhs.szServerIP, rhs.szServerIP) == 0) && (lhs.nServicePort == rhs.nServicePort) )`
- [L548–549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L548-L549) **binary_expression** `(::strcmp(lhs.szServerIP, rhs.szServerIP) == 0) && (lhs.nServicePort == rhs.nServicePort)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L549) **binary_expression** `lhs.nServicePort == rhs.nServicePort`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L551) **return_statement** `return true;`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L555) **return_statement** `return false;`


### IsValid — [L559–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L559-L562)

`bool IsValid ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L561) **binary_expression** `szServerName[0] && szServerIP[0]`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L561) **binary_expression** `szServerName[0] && szServerIP[0] && nServicePort`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L561) **binary_expression** `szServerName[0] && szServerIP[0] && nServicePort && (ulServerIP!=INADDR_NONE)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L561) **binary_expression** `ulServerIP!=INADDR_NONE`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L561) **return_statement** `return ( szServerName[0] && szServerIP[0] && nServicePort && (ulServerIP!=INADDR_NONE) );`


### CHANNEL_INFO — [L570–573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L570-L573)

`CHANNEL_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L572) **assignment_expression** `bPK = true`


### NET_HEARTBEAT_CLIENT_REQ — [L2412–2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2412-L2416)

`NET_HEARTBEAT_CLIENT_REQ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2414) **assignment_expression** `nmg.dwSize = sizeof( NET_HEARTBEAT_CLIENT_REQ )`
- [L2414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2414) **sizeof_expression** `sizeof( NET_HEARTBEAT_CLIENT_REQ )`
- [L2415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2415) **assignment_expression** `nmg.nType = NET_MSG_HEARTBEAT_CLIENT_REQ`


### NET_HEARTBEAT_CLIENT_ANS — [L2425–2430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2425-L2430)

`NET_HEARTBEAT_CLIENT_ANS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2427) **assignment_expression** `nmg.dwSize = sizeof( NET_HEARTBEAT_CLIENT_ANS )`
- [L2427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2427) **sizeof_expression** `sizeof( NET_HEARTBEAT_CLIENT_ANS )`
- [L2428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2428) **assignment_expression** `nmg.nType = NET_MSG_HEARTBEAT_CLIENT_ANS`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2429) **binary_expression** `ENCRYPT_KEY+1`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2429) **binary_expression** `sizeof(CHAR) * (ENCRYPT_KEY+1)`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2429) **call_expression** `SecureZeroMemory(szEnCrypt, sizeof(CHAR) * (ENCRYPT_KEY+1))`
- [L2429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2429) **sizeof_expression** `sizeof(CHAR)`


### NET_HEARTBEAT_SERVER_REQ — [L2436–2440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2436-L2440)

`NET_HEARTBEAT_SERVER_REQ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2438) **assignment_expression** `nmg.dwSize = sizeof( NET_HEARTBEAT_SERVER_REQ )`
- [L2438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2438) **sizeof_expression** `sizeof( NET_HEARTBEAT_SERVER_REQ )`
- [L2439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2439) **assignment_expression** `nmg.nType = NET_MSG_HEARTBEAT_SERVER_REQ`


### NET_HEARTBEAT_SERVER_ANS — [L2446–2450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2446-L2450)

`NET_HEARTBEAT_SERVER_ANS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2448) **assignment_expression** `nmg.dwSize = sizeof( NET_HEARTBEAT_SERVER_ANS )`
- [L2448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2448) **sizeof_expression** `sizeof( NET_HEARTBEAT_SERVER_ANS )`
- [L2449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2449) **assignment_expression** `nmg.nType = NET_MSG_HEARTBEAT_SERVER_ANS`


### NET_IPFILTER_BLOCK_ADD_SESSION — [L2459–2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2459-L2465)

`NET_IPFILTER_BLOCK_ADD_SESSION() : nServerType( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2462) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2462) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2462) **sizeof_expression** `sizeof(CHAR)`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2463) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_BLOCK_ADD_SESSION )`
- [L2463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2463) **sizeof_expression** `sizeof( NET_IPFILTER_BLOCK_ADD_SESSION )`
- [L2464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2464) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_BLOCK_ADD_SESSION`


### NET_IPFILTER_BLOCK_ADD_SERVERS — [L2473–2478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2473-L2478)

`NET_IPFILTER_BLOCK_ADD_SERVERS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2475) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2475) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2475) **sizeof_expression** `sizeof(CHAR)`
- [L2476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2476) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_BLOCK_ADD_SERVERS )`
- [L2476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2476) **sizeof_expression** `sizeof( NET_IPFILTER_BLOCK_ADD_SERVERS )`
- [L2477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2477) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_BLOCK_ADD_SERVERS`


### NET_IPFILTER_BLOCK_DEL_SESSION — [L2487–2493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2487-L2493)

`NET_IPFILTER_BLOCK_DEL_SESSION() : nServerType( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2490) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2490) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2490) **sizeof_expression** `sizeof(CHAR)`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2491) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_BLOCK_DEL_SESSION )`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2491) **sizeof_expression** `sizeof( NET_IPFILTER_BLOCK_DEL_SESSION )`
- [L2492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2492) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_BLOCK_DEL_SESSION`


### NET_IPFILTER_BLOCK_DEL_SERVERS — [L2501–2506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2501-L2506)

`NET_IPFILTER_BLOCK_DEL_SERVERS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2503) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2503) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2503) **sizeof_expression** `sizeof(CHAR)`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2504) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_BLOCK_DEL_SERVERS )`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2504) **sizeof_expression** `sizeof( NET_IPFILTER_BLOCK_DEL_SERVERS )`
- [L2505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2505) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_BLOCK_DEL_SERVERS`


### NET_IPFILTER_KNOWN_ADD_SESSION — [L2515–2521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2515-L2521)

`NET_IPFILTER_KNOWN_ADD_SESSION() : nServerType( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2518) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2518) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2518) **sizeof_expression** `sizeof(CHAR)`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2519) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_KNOWN_ADD_SESSION )`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2519) **sizeof_expression** `sizeof( NET_IPFILTER_KNOWN_ADD_SESSION )`
- [L2520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2520) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_KNOWN_ADD_SESSION`


### NET_IPFILTER_KNOWN_ADD_SERVERS — [L2529–2534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2529-L2534)

`NET_IPFILTER_KNOWN_ADD_SERVERS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2531) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2531) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2531) **sizeof_expression** `sizeof(CHAR)`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2532) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_KNOWN_ADD_SERVERS )`
- [L2532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2532) **sizeof_expression** `sizeof( NET_IPFILTER_KNOWN_ADD_SERVERS )`
- [L2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2533) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_KNOWN_ADD_SERVERS`


### NET_IPFILTER_KNOWN_DEL_SESSION — [L2543–2549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2543-L2549)

`NET_IPFILTER_KNOWN_DEL_SESSION() : nServerType( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2546) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2546) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2546) **sizeof_expression** `sizeof(CHAR)`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2547) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_KNOWN_DEL_SESSION )`
- [L2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2547) **sizeof_expression** `sizeof( NET_IPFILTER_KNOWN_DEL_SESSION )`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2548) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_KNOWN_DEL_SESSION`


### NET_IPFILTER_KNOWN_DEL_SERVERS — [L2557–2562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2557-L2562)

`NET_IPFILTER_KNOWN_DEL_SERVERS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2559) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH)`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2559) **call_expression** `SecureZeroMemory( szIP, sizeof(CHAR) * (MAX_IP_LENGTH))`
- [L2559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2559) **sizeof_expression** `sizeof(CHAR)`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2560) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_KNOWN_DEL_SERVERS )`
- [L2560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2560) **sizeof_expression** `sizeof( NET_IPFILTER_KNOWN_DEL_SERVERS )`
- [L2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2561) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_KNOWN_DEL_SERVERS`


### NET_IPFILTER_LISTSAVE — [L2569–2573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2569-L2573)

`NET_IPFILTER_LISTSAVE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2571) **assignment_expression** `nmg.dwSize = sizeof( NET_IPFILTER_LISTSAVE )`
- [L2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2571) **sizeof_expression** `sizeof( NET_IPFILTER_LISTSAVE )`
- [L2572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2572) **assignment_expression** `nmg.nType = NET_MSG_IPFILTER_LISTSAVE`


### NET_COMPRESS — [L2582–2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2582-L2587)

`NET_COMPRESS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2584) **assignment_expression** `nmg.dwSize = sizeof(NET_COMPRESS)`
- [L2584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2584) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L2585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2585) **assignment_expression** `nmg.nType = NET_MSG_COMPRESS`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2586) **assignment_expression** `bCompress = true`


### NET_CONF — [L2596–2599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2596-L2599)

`NET_CONF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2598) **assignment_expression** `nmg.dwSize = sizeof(NET_CONF)`
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2598) **sizeof_expression** `sizeof(NET_CONF)`


### NET_FEEDBACK_DATA — [L2607–2610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2607-L2610)

`NET_FEEDBACK_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2609) **assignment_expression** `nmg.dwSize = sizeof(NET_FEEDBACK_DATA)`
- [L2609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2609) **sizeof_expression** `sizeof(NET_FEEDBACK_DATA)`


### CRYPT_KEY — [L2619–2623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2619-L2623)

`CRYPT_KEY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2621) **assignment_expression** `nKeyDirection = 0`
- [L2622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2622) **assignment_expression** `nKey = 0`


### NET_CRYPT_KEY — [L2632–2636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2632-L2636)

`NET_CRYPT_KEY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2634) **assignment_expression** `nmg.dwSize = sizeof(NET_CRYPT_KEY)`
- [L2634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2634) **sizeof_expression** `sizeof(NET_CRYPT_KEY)`
- [L2635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2635) **assignment_expression** `nmg.nType = NET_MSG_SND_CRYT_KEY`


### NET_RANDOMPASS_NUMBER — [L2645–2650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2645-L2650)

`NET_RANDOMPASS_NUMBER()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2647) **assignment_expression** `nmg.dwSize = sizeof(NET_RANDOMPASS_NUMBER)`
- [L2647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2647) **sizeof_expression** `sizeof(NET_RANDOMPASS_NUMBER)`
- [L2648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2648) **assignment_expression** `nmg.nType = NET_MSG_RANDOM_NUM`
- [L2649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2649) **assignment_expression** `nRandomNumber = 0`


### NET_SVR_CMD_CHANGE_STATE — [L2668–2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2668-L2677)

`NET_SVR_CMD_CHANGE_STATE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2670) **assignment_expression** `nmg.dwSize = sizeof(NET_SVR_CMD_CHANGE_STATE)`
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2670) **sizeof_expression** `sizeof(NET_SVR_CMD_CHANGE_STATE)`
- [L2671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2671) **assignment_expression** `nmg.nType = NET_MSG_SVR_CMD`
- [L2672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2672) **assignment_expression** `nCmdType = NET_MSG_SVR_RESTART`
- [L2673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2673) **assignment_expression** `nSvrType = -1`
- [L2674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2674) **assignment_expression** `nSvrGrp = -1`
- [L2675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2675) **assignment_expression** `nSvrNum = -1`
- [L2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2676) **assignment_expression** `nSvrField = -1`


### NET_LOGIN_DATA — [L2693–2702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2693-L2702)

`NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2695) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGIN_DATA)`
- [L2695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2695) **sizeof_expression** `sizeof(NET_LOGIN_DATA)`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2696) **assignment_expression** `nmg.nType = NET_MSG_LOGIN_2`
- [L2697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2697) **assignment_expression** `nChannel = 0`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2698) **binary_expression** `USR_ID_LENGTH+1`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2698) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2698) **call_expression** `SecureZeroMemory(szUserid, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L2698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2698) **sizeof_expression** `sizeof(CHAR)`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2699) **binary_expression** `USR_PASS_LENGTH+1`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2699) **binary_expression** `sizeof(CHAR) * (USR_PASS_LENGTH+1)`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2699) **call_expression** `SecureZeroMemory(szPassword, sizeof(CHAR) * (USR_PASS_LENGTH+<number>))`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2699) **sizeof_expression** `sizeof(CHAR)`
- [L2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2700) **binary_expression** `USR_RAND_PASS_LENGTH+1`
- [L2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2700) **binary_expression** `sizeof(CHAR) * (USR_RAND_PASS_LENGTH+1)`
- [L2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2700) **call_expression** `SecureZeroMemory(szRandomPassword, sizeof(CHAR) * (USR_RAND_PASS_LENGTH+<number>))`
- [L2700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2700) **sizeof_expression** `sizeof(CHAR)`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2701) **binary_expression** `ENCRYPT_KEY+1`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2701) **binary_expression** `sizeof(CHAR) * (ENCRYPT_KEY+1)`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2701) **call_expression** `SecureZeroMemory(szEnCrypt, sizeof(CHAR) * (ENCRYPT_KEY+1))`
- [L2701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2701) **sizeof_expression** `sizeof(CHAR)`


### CHINA_NET_LOGIN_DATA — [L2719–2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2719-L2727)

`CHINA_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2721) **assignment_expression** `nmg.dwSize = sizeof(CHINA_NET_LOGIN_DATA)`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2721) **sizeof_expression** `sizeof(CHINA_NET_LOGIN_DATA)`
- [L2722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2722) **assignment_expression** `nmg.nType = CHINA_NET_MSG_LOGIN`
- [L2723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2723) **assignment_expression** `nChannel = 0`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2724) **binary_expression** `USR_ID_LENGTH+RSA_ADD`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2724) **binary_expression** `USR_ID_LENGTH+RSA_ADD+1`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2724) **binary_expression** `sizeof(TCHAR) * (USR_ID_LENGTH+RSA_ADD+1)`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2724) **call_expression** `SecureZeroMemory( szUserid, sizeof(TCHAR) * (USR_ID_LENGTH+RSA_ADD+1) )`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2724) **sizeof_expression** `sizeof(TCHAR)`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2725) **binary_expression** `USR_PASS_LENGTH+RSA_ADD`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2725) **binary_expression** `USR_PASS_LENGTH+RSA_ADD+1`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2725) **binary_expression** `sizeof(TCHAR) * (USR_PASS_LENGTH+RSA_ADD+1)`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2725) **call_expression** `SecureZeroMemory( szPassword, sizeof(TCHAR) * (USR_PASS_LENGTH+RSA_ADD+<number>) )`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2725) **sizeof_expression** `sizeof(TCHAR)`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2726) **binary_expression** `USR_RAND_PASS_LENGTH+RSA_ADD`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2726) **binary_expression** `USR_RAND_PASS_LENGTH+RSA_ADD+1`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2726) **binary_expression** `sizeof(TCHAR) * (USR_RAND_PASS_LENGTH+RSA_ADD+1)`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2726) **call_expression** `SecureZeroMemory( szRandomPassword, sizeof(TCHAR) * (USR_RAND_PASS_LENGTH+RSA_ADD+<number>) )`
- [L2726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2726) **sizeof_expression** `sizeof(TCHAR)`


### THAI_NET_LOGIN_DATA — [L2741–2749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2741-L2749)

`THAI_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2743) **assignment_expression** `nmg.dwSize = sizeof(THAI_NET_LOGIN_DATA)`
- [L2743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2743) **sizeof_expression** `sizeof(THAI_NET_LOGIN_DATA)`
- [L2744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2744) **assignment_expression** `nmg.nType = THAI_NET_MSG_LOGIN`
- [L2745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2745) **assignment_expression** `nChannel = 0`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2746) **binary_expression** `USR_ID_LENGTH+1`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2746) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2746) **call_expression** `memset(szUserid, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L2746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2746) **sizeof_expression** `sizeof(CHAR)`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2747) **binary_expression** `USR_PASS_LENGTH+1`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2747) **binary_expression** `sizeof(CHAR) * (USR_PASS_LENGTH+1)`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2747) **call_expression** `memset(szPassword, <number>, sizeof(CHAR) * (USR_PASS_LENGTH+<number>))`
- [L2747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2747) **sizeof_expression** `sizeof(CHAR)`


### DAUM_NET_LOGIN_DATA — [L2778–2784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2778-L2784)

`DAUM_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2780) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_LOGIN_DATA)`
- [L2780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2780) **sizeof_expression** `sizeof(DAUM_NET_LOGIN_DATA)`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2781) **assignment_expression** `nmg.nType = DAUM_NET_MSG_LOGIN`
- [L2782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2782) **assignment_expression** `nChannel = 0`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2783) **binary_expression** `sizeof(TCHAR) * (UUID_STR_LENGTH)`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2783) **call_expression** `memset( szUUID, 0, sizeof(TCHAR) * (UUID_STR_LENGTH) )`
- [L2783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2783) **sizeof_expression** `sizeof(TCHAR)`


### TERRA_NET_LOGIN_DATA — [L2797–2803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2797-L2803)

`TERRA_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2799) **assignment_expression** `nmg.dwSize = sizeof(TERRA_NET_LOGIN_DATA)`
- [L2799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2799) **sizeof_expression** `sizeof(TERRA_NET_LOGIN_DATA)`
- [L2800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2800) **assignment_expression** `nmg.nType = TERRA_NET_MSG_LOGIN`
- [L2801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2801) **assignment_expression** `nChannel = 0`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2802) **binary_expression** `TERRA_TID_ENCODE+1`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2802) **binary_expression** `sizeof(TCHAR) * (TERRA_TID_ENCODE+1)`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2802) **call_expression** `memset(szTID, 0, sizeof(TCHAR) * (TERRA_TID_ENCODE+1))`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2802) **sizeof_expression** `sizeof(TCHAR)`


### GSP_NET_LOGIN_DATA — [L2814–2820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2814-L2820)

`GSP_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2816) **assignment_expression** `nmg.dwSize = sizeof(GSP_NET_LOGIN_DATA)`
- [L2816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2816) **sizeof_expression** `sizeof(GSP_NET_LOGIN_DATA)`
- [L2817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2817) **assignment_expression** `nmg.nType = GSP_NET_MSG_LOGIN`
- [L2818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2818) **assignment_expression** `nChannel = 0`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2819) **binary_expression** `sizeof(TCHAR) * (UUID_STR_LENGTH)`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2819) **call_expression** `memset( szUUID, 0, sizeof(TCHAR) * (UUID_STR_LENGTH) )`
- [L2819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2819) **sizeof_expression** `sizeof(TCHAR)`


### TERRA_NET_PASSCHECK_DATA — [L2834–2841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2834-L2841)

`TERRA_NET_PASSCHECK_DATA() : nCheckFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2837) **assignment_expression** `nmg.dwSize = sizeof(TERRA_NET_PASSCHECK_DATA)`
- [L2837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2837) **sizeof_expression** `sizeof(TERRA_NET_PASSCHECK_DATA)`
- [L2838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2838) **assignment_expression** `nmg.nType = TERRA_NET_MSG_PASSCHECK`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2839) **binary_expression** `TERRA_TLOGIN_NAME+1`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2839) **binary_expression** `sizeof(TCHAR) * (TERRA_TLOGIN_NAME+1)`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2839) **call_expression** `memset(szTLoginName, 0, sizeof(TCHAR) * (TERRA_TLOGIN_NAME+1))`
- [L2839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2839) **sizeof_expression** `sizeof(TCHAR)`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2840) **binary_expression** `TERRA_USERPASS+1`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2840) **binary_expression** `sizeof(TCHAR) * (TERRA_USERPASS+1)`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2840) **call_expression** `memset(szUserPass, 0, sizeof(TCHAR) * (TERRA_USERPASS+1))`
- [L2840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2840) **sizeof_expression** `sizeof(TCHAR)`


### DAUM_NET_PASSCHECK_DATA — [L2853–2860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2853-L2860)

`DAUM_NET_PASSCHECK_DATA() : nCheckFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2856) **assignment_expression** `nmg.nType = DAUM_NET_MSG_PASSCHECK`
- [L2857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2857) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_PASSCHECK_DATA)`
- [L2857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2857) **sizeof_expression** `sizeof(DAUM_NET_PASSCHECK_DATA)`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2858) **call_expression** `memset(szDaumGID, 0, sizeof(szDaumGID))`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2858) **sizeof_expression** `sizeof(szDaumGID)`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2859) **call_expression** `memset(szUserPass, 0, sizeof(szUserPass))`
- [L2859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2859) **sizeof_expression** `sizeof(szUserPass)`


### GSP_NET_LOGIN_FEEDBACK_DATA2 — [L2880–2894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2880-L2894)

`GSP_NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2882) **assignment_expression** `nmg.dwSize = sizeof(GSP_NET_LOGIN_FEEDBACK_DATA2)`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2882) **sizeof_expression** `sizeof(GSP_NET_LOGIN_FEEDBACK_DATA2)`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2883) **binary_expression** `sizeof(TCHAR) * (GSP_USERID)`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2883) **call_expression** `memset( szGspUserID, 0, sizeof(TCHAR) * (GSP_USERID) )`
- [L2883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2883) **sizeof_expression** `sizeof(TCHAR)`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2884) **binary_expression** `sizeof(TCHAR) * (GSP_USERIP)`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2884) **call_expression** `memset( szIp, 0, sizeof(TCHAR) * (GSP_USERIP) )`
- [L2884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2884) **sizeof_expression** `sizeof(TCHAR)`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2885) **binary_expression** `sizeof(TCHAR) * (UUID_STR_LENGTH)`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2885) **call_expression** `memset( szUUID, 0, sizeof(TCHAR) * (UUID_STR_LENGTH) )`
- [L2885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2885) **sizeof_expression** `sizeof(TCHAR)`
- [L2886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2886) **assignment_expression** `nClient = 0`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2887) **assignment_expression** `nResult = 0`
- [L2888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2888) **assignment_expression** `nUserNum = 0`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2889) **assignment_expression** `nUserType = 0`
- [L2890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2890) **assignment_expression** `uChaRemain = 0`
- [L2891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2891) **assignment_expression** `uChaTestRemain = 0`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2892) **assignment_expression** `tPremiumTime = 0`
- [L2893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2893) **assignment_expression** `tChatBlockTime = 0`


### EXCITE_NET_LOGIN_DATA — [L2907–2915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2907-L2915)

`EXCITE_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2909) **assignment_expression** `nmg.dwSize = sizeof(EXCITE_NET_LOGIN_DATA)`
- [L2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2909) **sizeof_expression** `sizeof(EXCITE_NET_LOGIN_DATA)`
- [L2910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2910) **assignment_expression** `nmg.nType = EXCITE_NET_MSG_LOGIN`
- [L2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2911) **assignment_expression** `nChannel = 0`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2912) **binary_expression** `EXCITE_USER_ID+1`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2912) **binary_expression** `sizeof(CHAR) * (EXCITE_USER_ID+1)`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2912) **call_expression** `memset(szUID, 0, sizeof(CHAR) * (EXCITE_USER_ID+1))`
- [L2912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2912) **sizeof_expression** `sizeof(CHAR)`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2913) **binary_expression** `EXCITE_TDATE+1`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2913) **binary_expression** `sizeof(CHAR) * (EXCITE_TDATE+1)`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2913) **call_expression** `memset(szTDATE, 0, sizeof(CHAR) * (EXCITE_TDATE+1))`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2913) **sizeof_expression** `sizeof(CHAR)`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2914) **binary_expression** `EXCITE_MD5+1`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2914) **binary_expression** `sizeof(CHAR) * (EXCITE_MD5+1)`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2914) **call_expression** `memset(szMD5, 0, sizeof(CHAR) * (EXCITE_MD5+1))`
- [L2914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2914) **sizeof_expression** `sizeof(CHAR)`


### EXCITE_NET_PASSCHECK_DATA — [L2928–2935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2928-L2935)

`EXCITE_NET_PASSCHECK_DATA() : nCheckFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2931) **assignment_expression** `nmg.nType = EXCITE_NET_MSG_PASSCHECK`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2932) **assignment_expression** `nmg.dwSize = sizeof(EXCITE_NET_PASSCHECK_DATA)`
- [L2932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2932) **sizeof_expression** `sizeof(EXCITE_NET_PASSCHECK_DATA)`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2933) **call_expression** `memset(szExciteUserID, 0, sizeof(szExciteUserID))`
- [L2933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2933) **sizeof_expression** `sizeof(szExciteUserID)`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2934) **call_expression** `memset(szUserPass, 0, sizeof(szUserPass))`
- [L2934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2934) **sizeof_expression** `sizeof(szUserPass)`


### EXCITE_NET_PASSCHECK_FEEDBACK_DATA2 — [L2948–2955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2948-L2955)

`EXCITE_NET_PASSCHECK_FEEDBACK_DATA2() : nClient(0) , nResult(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2952) **call_expression** `memset(this, 0, sizeof( EXCITE_NET_PASSCHECK_FEEDBACK_DATA2 ))`
- [L2952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2952) **sizeof_expression** `sizeof( EXCITE_NET_PASSCHECK_FEEDBACK_DATA2 )`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2953) **assignment_expression** `nmg.dwSize = sizeof(EXCITE_NET_PASSCHECK_FEEDBACK_DATA2)`
- [L2953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2953) **sizeof_expression** `sizeof(EXCITE_NET_PASSCHECK_FEEDBACK_DATA2)`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2954) **call_expression** `memset(szExciteUserID, 0, sizeof( szExciteUserID ))`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2954) **sizeof_expression** `sizeof( szExciteUserID )`


### JAPAN_NET_LOGIN_DATA — [L2967–2975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2967-L2975)

`JAPAN_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2969) **assignment_expression** `nmg.dwSize = sizeof(JAPAN_NET_LOGIN_DATA)`
- [L2969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2969) **sizeof_expression** `sizeof(JAPAN_NET_LOGIN_DATA)`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2970) **assignment_expression** `nmg.nType = JAPAN_NET_MSG_LOGIN`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2971) **assignment_expression** `nChannel = 0`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2972) **binary_expression** `JAPAN_USER_ID+1`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2972) **binary_expression** `sizeof(CHAR) * (JAPAN_USER_ID+1)`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2972) **call_expression** `SecureZeroMemory(szUserid, sizeof(CHAR) * (JAPAN_USER_ID+1))`
- [L2972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2972) **sizeof_expression** `sizeof(CHAR)`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2973) **binary_expression** `JAPAN_USER_PASS+1`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2973) **binary_expression** `sizeof(CHAR) * (JAPAN_USER_PASS+1)`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2973) **call_expression** `SecureZeroMemory(szPassword, sizeof(CHAR) * (JAPAN_USER_PASS+<number>))`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2973) **sizeof_expression** `sizeof(CHAR)`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2974) **binary_expression** `ENCRYPT_KEY+1`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2974) **binary_expression** `sizeof(CHAR) * (ENCRYPT_KEY+1)`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2974) **call_expression** `SecureZeroMemory(szEnCrypt, sizeof(CHAR) * (ENCRYPT_KEY+1))`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2974) **sizeof_expression** `sizeof(CHAR)`


### GS_NET_LOGIN_DATA — [L2987–2995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2987-L2995)

`GS_NET_LOGIN_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2989) **assignment_expression** `nmg.dwSize = sizeof(GS_NET_LOGIN_DATA)`
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2989) **sizeof_expression** `sizeof(GS_NET_LOGIN_DATA)`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2990) **assignment_expression** `nmg.nType = GS_NET_MSG_LOGIN`
- [L2991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2991) **assignment_expression** `nChannel = 0`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2992) **binary_expression** `GS_USER_ID+1`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2992) **binary_expression** `sizeof(CHAR) * (GS_USER_ID+1)`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2992) **call_expression** `SecureZeroMemory(szUserid, sizeof(CHAR) * (GS_USER_ID+1))`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2992) **sizeof_expression** `sizeof(CHAR)`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2993) **binary_expression** `GS_USER_PASS+1`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2993) **binary_expression** `sizeof(CHAR) * (GS_USER_PASS+1)`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2993) **call_expression** `SecureZeroMemory(szPassword, sizeof(CHAR) * (GS_USER_PASS+<number>))`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2993) **sizeof_expression** `sizeof(CHAR)`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2994) **binary_expression** `ENCRYPT_KEY+1`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2994) **binary_expression** `sizeof(CHAR) * (ENCRYPT_KEY+1)`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2994) **call_expression** `SecureZeroMemory(szEnCrypt, sizeof(CHAR) * (ENCRYPT_KEY+1))`
- [L2994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L2994) **sizeof_expression** `sizeof(CHAR)`


### NET_LOGIN_DATA2 — [L3007–3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3007-L3015)

`NET_LOGIN_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3009) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3009) **call_expression** `EMNET_MSG(0)`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3010) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGIN_DATA2)`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3010) **sizeof_expression** `sizeof(NET_LOGIN_DATA2)`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3011) **binary_expression** `USR_ID_LENGTH+1`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3011) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3011) **call_expression** `memset(szUserid, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3011) **sizeof_expression** `sizeof(CHAR)`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3012) **binary_expression** `USR_PASS_LENGTH+1`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3012) **binary_expression** `sizeof(CHAR) * (USR_PASS_LENGTH+1)`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3012) **call_expression** `memset(szPassword, <number>, sizeof(CHAR) * (USR_PASS_LENGTH+<number>))`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3012) **sizeof_expression** `sizeof(CHAR)`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3013) **binary_expression** `MAX_IP_LENGTH+1`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3013) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3013) **call_expression** `memset(szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3013) **sizeof_expression** `sizeof(CHAR)`
- [L3014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3014) **assignment_expression** `nClient = 0`


### DAUM_NET_LOGIN_DATA2 — [L3029–3039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3029-L3039)

`DAUM_NET_LOGIN_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3031) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3031) **call_expression** `EMNET_MSG(0)`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3032) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_LOGIN_DATA2)`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3032) **sizeof_expression** `sizeof(DAUM_NET_LOGIN_DATA2)`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3033) **binary_expression** `DAUM_MAX_GID_LENGTH+1`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3033) **binary_expression** `sizeof(CHAR) * (DAUM_MAX_GID_LENGTH+1)`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3033) **call_expression** `memset(szDaumGID, 0, sizeof(CHAR) * (DAUM_MAX_GID_LENGTH+1))`
- [L3033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3033) **sizeof_expression** `sizeof(CHAR)`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3034) **binary_expression** `DAUM_MAX_UID_LENGTH+1`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3034) **binary_expression** `sizeof(CHAR) * (DAUM_MAX_UID_LENGTH+1)`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3034) **call_expression** `memset(szDaumUID, 0, sizeof(CHAR) * (DAUM_MAX_UID_LENGTH+1))`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3034) **sizeof_expression** `sizeof(CHAR)`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3035) **binary_expression** `DAUM_MAX_SSNHEAD_LENGTH+1`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3035) **binary_expression** `sizeof(CHAR) * (DAUM_MAX_SSNHEAD_LENGTH+1)`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3035) **call_expression** `memset(szDaumSSNHEAD, 0, sizeof(CHAR) * (DAUM_MAX_SSNHEAD_LENGTH+1))`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3035) **sizeof_expression** `sizeof(CHAR)`
- [L3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3036) **binary_expression** `DAUM_MAX_SEX_LENGTH+1`
- [L3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3036) **binary_expression** `sizeof(CHAR) * (DAUM_MAX_SEX_LENGTH+1)`
- [L3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3036) **call_expression** `memset(szDaumSEX, 0, sizeof(CHAR) * (DAUM_MAX_SEX_LENGTH+1))`
- [L3036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3036) **sizeof_expression** `sizeof(CHAR)`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3037) **binary_expression** `MAX_IP_LENGTH+1`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3037) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3037) **call_expression** `memset(szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3037) **sizeof_expression** `sizeof(CHAR)`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3038) **assignment_expression** `nClient = 0`


### NET_LOGIN_FEEDBACK_DATA — [L3056–3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3056-L3068)

`NET_LOGIN_FEEDBACK_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3058) **call_expression** `memset(this, 0, sizeof(NET_LOGIN_FEEDBACK_DATA))`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3058) **sizeof_expression** `sizeof(NET_LOGIN_FEEDBACK_DATA)`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3059) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGIN_FEEDBACK_DATA)`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3059) **sizeof_expression** `sizeof(NET_LOGIN_FEEDBACK_DATA)`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3060) **call_expression** `memset(szDaumGID, 0, sizeof(szDaumGID))`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3060) **sizeof_expression** `sizeof(szDaumGID)`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3061) **assignment_expression** `nResult = EM_LOGIN_FB_SUB_FAIL`
- [L3062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3062) **assignment_expression** `nPatchProgramVer = 0`
- [L3063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3063) **assignment_expression** `nGameProgramVer = 0`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3064) **assignment_expression** `uChaRemain = 0`
- [L3065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3065) **assignment_expression** `nExtremeM = 0`
- [L3066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3066) **assignment_expression** `nExtremeW = 0`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3067) **assignment_expression** `nCheckFlag = 0`


### NET_LOGIN_FEEDBACK_DATA2 — [L3098–3123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3098-L3123)

`NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3100) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGIN_FEEDBACK_DATA2)`
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3100) **sizeof_expression** `sizeof(NET_LOGIN_FEEDBACK_DATA2)`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3101) **binary_expression** `USR_ID_LENGTH+1`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3101) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3101) **call_expression** `memset (szUserid, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3101) **sizeof_expression** `sizeof(CHAR)`
- [L3102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3102) **binary_expression** `MAX_IP_LENGTH+1`
- [L3102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3102) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3102) **call_expression** `memset (szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3102) **sizeof_expression** `sizeof(CHAR)`
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3103) **assignment_expression** `nClient = 0`
- [L3104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3104) **assignment_expression** `nResult = 0`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3105) **assignment_expression** `nUserNum = 0`
- [L3106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3106) **assignment_expression** `nUserType = 0`
- [L3107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3107) **assignment_expression** `nExtremeM = 0`
- [L3108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3108) **assignment_expression** `nExtremeW = 0`
- [L3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3109) **assignment_expression** `uChaRemain = 0`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3110) **assignment_expression** `uChaTestRemain = 0`
- [L3111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3111) **assignment_expression** `tPremiumTime = 0`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3112) **assignment_expression** `tChatBlockTime = 0`
- [L3113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3113) **assignment_expression** `wThaiPlayTime = 0`
- [L3114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3114) **assignment_expression** `wThaiFlag = 0`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3115) **assignment_expression** `nCheckFlag = 0`
- [L3116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3116) **assignment_expression** `nCheckFlag = 0`
- [L3117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3117) **assignment_expression** `nThaiCC_Class = 0`
- [L3118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3118) **assignment_expression** `nChinaGameTime = 0`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3119) **assignment_expression** `nChinaOfflineTime = 0`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3120) **assignment_expression** `tLastLoginTime = 0`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3121) **assignment_expression** `nChinaUserAge = 0`
- [L3122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3122) **assignment_expression** `nVTGameTime = 0`


### DAUM_NET_LOGIN_FEEDBACK_DATA2 — [L3148–3166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3148-L3166)

`DAUM_NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3150) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_LOGIN_FEEDBACK_DATA2)`
- [L3150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3150) **sizeof_expression** `sizeof(DAUM_NET_LOGIN_FEEDBACK_DATA2)`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3151) **call_expression** `memset(szDaumGID, 0, sizeof(szDaumGID))`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3151) **sizeof_expression** `sizeof(szDaumGID)`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3152) **binary_expression** `sizeof(TCHAR) * (UUID_STR_LENGTH)`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3152) **call_expression** `memset( szUUID, 0, sizeof(TCHAR) * (UUID_STR_LENGTH) )`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3152) **sizeof_expression** `sizeof(TCHAR)`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3154) **call_expression** `memset(szIp, 0, sizeof(szIp))`
- [L3154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3154) **sizeof_expression** `sizeof(szIp)`
- [L3155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3155) **assignment_expression** `nClient = 0`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3156) **assignment_expression** `nResult = 0`
- [L3157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3157) **assignment_expression** `nUserNum = 0`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3158) **assignment_expression** `nUserType = 0`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3159) **assignment_expression** `nExtremeM = 0`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3160) **assignment_expression** `nExtremeW = 0`
- [L3161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3161) **assignment_expression** `uChaRemain = 0`
- [L3162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3162) **assignment_expression** `uChaTestRemain = 0`
- [L3163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3163) **assignment_expression** `tPremiumTime = 0`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3164) **assignment_expression** `tChatBlockTime = 0`
- [L3165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3165) **assignment_expression** `nCheckFlag = 0`


### TERRA_NET_LOGIN_FEEDBACK_DATA2 — [L3191–3211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3191-L3211)

`TERRA_NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3193) **assignment_expression** `nmg.dwSize = sizeof(TERRA_NET_LOGIN_FEEDBACK_DATA2)`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3193) **sizeof_expression** `sizeof(TERRA_NET_LOGIN_FEEDBACK_DATA2)`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3194) **binary_expression** `TERRA_TLOGIN_NAME+1`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3194) **binary_expression** `sizeof(CHAR) * (TERRA_TLOGIN_NAME+1)`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3194) **call_expression** `memset(szTerraTLoginName, 0, sizeof(CHAR) * (TERRA_TLOGIN_NAME+1))`
- [L3194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3194) **sizeof_expression** `sizeof(CHAR)`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3195) **binary_expression** `MAX_IP_LENGTH+1`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3195) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3195) **call_expression** `memset(szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3195) **sizeof_expression** `sizeof(CHAR)`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3196) **binary_expression** `TERRA_TID_DECODE+1`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3196) **binary_expression** `sizeof(CHAR) * (TERRA_TID_DECODE+1)`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3196) **call_expression** `memset(szTerraDecodedTID, 0, sizeof(CHAR) * (TERRA_TID_DECODE+1))`
- [L3196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3196) **sizeof_expression** `sizeof(CHAR)`
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3197) **assignment_expression** `nClient = 0`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3198) **assignment_expression** `nResult = 0`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3199) **assignment_expression** `nUserNum = 0`
- [L3200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3200) **assignment_expression** `nUserType = 0`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3201) **assignment_expression** `nExtremeM = 0`
- [L3202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3202) **assignment_expression** `nExtremeW = 0`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3203) **assignment_expression** `nCheckFlag = 0`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3204) **assignment_expression** `uChaRemain = 0`
- [L3205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3205) **assignment_expression** `uChaTestRemain = 0`
- [L3206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3206) **assignment_expression** `tPremiumTime = 0`
- [L3207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3207) **assignment_expression** `tChatBlockTime = 0`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3208) **assignment_expression** `nVTGameTime = 0`
- [L3209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3209) **assignment_expression** `tLastLoginTime = 0`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3210) **assignment_expression** `nMyCC_Class = 0`


### NET_PASSCHECK_FEEDBACK_DATA — [L3221–3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3221-L3228)

`NET_PASSCHECK_FEEDBACK_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3223) **call_expression** `memset(this, 0, sizeof( NET_PASSCHECK_FEEDBACK_DATA ))`
- [L3223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3223) **sizeof_expression** `sizeof( NET_PASSCHECK_FEEDBACK_DATA )`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3224) **assignment_expression** `nmg.nType = NET_MSG_PASSCHECK_FB`
- [L3225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3225) **assignment_expression** `nmg.dwSize = sizeof( NET_PASSCHECK_FEEDBACK_DATA )`
- [L3225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3225) **sizeof_expression** `sizeof( NET_PASSCHECK_FEEDBACK_DATA )`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3226) **assignment_expression** `nClient = 0`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3227) **assignment_expression** `nResult = 0`


### TERRA_NET_PASSCHECK_FEEDBACK_DATA2 — [L3239–3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3239-L3246)

`TERRA_NET_PASSCHECK_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3241) **binary_expression** `TERRA_TLOGIN_NAME+1`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3241) **binary_expression** `sizeof(CHAR) * (TERRA_TLOGIN_NAME+1)`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3241) **call_expression** `memset(szTerraTLoginName, 0, sizeof(CHAR) * (TERRA_TLOGIN_NAME+1))`
- [L3241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3241) **sizeof_expression** `sizeof(CHAR)`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3242) **call_expression** `memset(this, 0, sizeof( TERRA_NET_PASSCHECK_FEEDBACK_DATA2 ))`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3242) **sizeof_expression** `sizeof( TERRA_NET_PASSCHECK_FEEDBACK_DATA2 )`
- [L3243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3243) **assignment_expression** `nmg.dwSize = sizeof(TERRA_NET_PASSCHECK_FEEDBACK_DATA2)`
- [L3243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3243) **sizeof_expression** `sizeof(TERRA_NET_PASSCHECK_FEEDBACK_DATA2)`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3244) **assignment_expression** `nClient = 0`
- [L3245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3245) **assignment_expression** `nResult = 0`


### DAUM_NET_PASSCHECK_FEEDBACK_DATA2 — [L3257–3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3257-L3264)

`DAUM_NET_PASSCHECK_FEEDBACK_DATA2() : nClient(0) , nResult(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3261) **call_expression** `memset(this, 0, sizeof( DAUM_NET_PASSCHECK_FEEDBACK_DATA2 ))`
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3261) **sizeof_expression** `sizeof( DAUM_NET_PASSCHECK_FEEDBACK_DATA2 )`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3262) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_PASSCHECK_FEEDBACK_DATA2)`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3262) **sizeof_expression** `sizeof(DAUM_NET_PASSCHECK_FEEDBACK_DATA2)`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3263) **call_expression** `memset(szDaumGID, 0, sizeof( szDaumGID ))`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3263) **sizeof_expression** `sizeof( szDaumGID )`


### EXCITE_NET_LOGIN_FEEDBACK_DATA2 — [L3284–3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3284-L3298)

`EXCITE_NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3286) **assignment_expression** `nmg.dwSize = sizeof(EXCITE_NET_LOGIN_FEEDBACK_DATA2)`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3286) **sizeof_expression** `sizeof(EXCITE_NET_LOGIN_FEEDBACK_DATA2)`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3287) **binary_expression** `EXCITE_USER_ID+1`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3287) **binary_expression** `sizeof(CHAR) * (EXCITE_USER_ID+1)`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3287) **call_expression** `memset(szExciteUserID, 0, sizeof(CHAR) * (EXCITE_USER_ID+1))`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3287) **sizeof_expression** `sizeof(CHAR)`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3288) **binary_expression** `MAX_IP_LENGTH+1`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3288) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3288) **call_expression** `memset(szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3288) **sizeof_expression** `sizeof(CHAR)`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3289) **assignment_expression** `nClient = 0`
- [L3290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3290) **assignment_expression** `nResult = 0`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3291) **assignment_expression** `nUserNum = 0`
- [L3292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3292) **assignment_expression** `nUserType = 0`
- [L3293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3293) **assignment_expression** `nCheckFlag = 0`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3294) **assignment_expression** `uChaRemain = 0`
- [L3295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3295) **assignment_expression** `uChaTestRemain = 0`
- [L3296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3296) **assignment_expression** `tPremiumTime = 0`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3297) **assignment_expression** `tChatBlockTime = 0`


### JAPAN_NET_LOGIN_FEEDBACK_DATA2 — [L3319–3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3319-L3334)

`JAPAN_NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3321) **assignment_expression** `nmg.dwSize = sizeof(JAPAN_NET_LOGIN_FEEDBACK_DATA2)`
- [L3321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3321) **sizeof_expression** `sizeof(JAPAN_NET_LOGIN_FEEDBACK_DATA2)`
- [L3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3322) **binary_expression** `JAPAN_USER_ID+1`
- [L3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3322) **binary_expression** `sizeof(CHAR) * (JAPAN_USER_ID+1)`
- [L3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3322) **call_expression** `memset(JapanUserID, 0, sizeof(CHAR) * (JAPAN_USER_ID+1))`
- [L3322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3322) **sizeof_expression** `sizeof(CHAR)`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3323) **binary_expression** `MAX_IP_LENGTH+1`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3323) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3323) **call_expression** `memset(szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3323) **sizeof_expression** `sizeof(CHAR)`
- [L3324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3324) **assignment_expression** `nClient = 0`
- [L3325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3325) **assignment_expression** `nResult = 0`
- [L3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3326) **assignment_expression** `nUserNum = 0`
- [L3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3327) **assignment_expression** `nUserType = 0`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3328) **assignment_expression** `nExtremeM = 0`
- [L3329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3329) **assignment_expression** `nExtremeW = 0`
- [L3330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3330) **assignment_expression** `uChaRemain = 0`
- [L3331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3331) **assignment_expression** `uChaTestRemain = 0`
- [L3332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3332) **assignment_expression** `tPremiumTime = 0`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3333) **assignment_expression** `tChatBlockTime = 0`


### JAPAN_NET_LOGIN_UUID — [L3343–3348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3343-L3348)

`JAPAN_NET_LOGIN_UUID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3345) **assignment_expression** `nmg.nType = JAPAN_NET_MSG_UUID`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3346) **assignment_expression** `nmg.dwSize = sizeof(JAPAN_NET_LOGIN_UUID)`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3346) **sizeof_expression** `sizeof(JAPAN_NET_LOGIN_UUID)`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3347) **binary_expression** `sizeof(CHAR) * UUID_STR_LENGTH`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3347) **call_expression** `memset( szUUID, 0, sizeof(CHAR) * UUID_STR_LENGTH )`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3347) **sizeof_expression** `sizeof(CHAR)`


### GS_NET_LOGIN_FEEDBACK_DATA2 — [L3367–3382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3367-L3382)

`GS_NET_LOGIN_FEEDBACK_DATA2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3369) **assignment_expression** `nmg.dwSize = sizeof(GS_NET_LOGIN_FEEDBACK_DATA2)`
- [L3369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3369) **sizeof_expression** `sizeof(GS_NET_LOGIN_FEEDBACK_DATA2)`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3370) **binary_expression** `GS_USER_ID+1`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3370) **binary_expression** `sizeof(CHAR) * (GS_USER_ID+1)`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3370) **call_expression** `memset (szUserid, 0, sizeof(CHAR) * (GS_USER_ID+1))`
- [L3370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3370) **sizeof_expression** `sizeof(CHAR)`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3371) **binary_expression** `MAX_IP_LENGTH+1`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3371) **binary_expression** `sizeof(CHAR) * (MAX_IP_LENGTH+1)`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3371) **call_expression** `memset (szIp, 0, sizeof(CHAR) * (MAX_IP_LENGTH+1))`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3371) **sizeof_expression** `sizeof(CHAR)`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3372) **assignment_expression** `nClient = 0`
- [L3373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3373) **assignment_expression** `nResult = 0`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3374) **assignment_expression** `nUserNum = 0`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3375) **assignment_expression** `nUserType = 0`
- [L3376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3376) **assignment_expression** `nExtremeM = 0`
- [L3377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3377) **assignment_expression** `nExtremeW = 0`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3378) **assignment_expression** `uChaRemain = 0`
- [L3379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3379) **assignment_expression** `uChaTestRemain = 0`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3380) **assignment_expression** `tPremiumTime = 0`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3381) **assignment_expression** `tChatBlockTime = 0`


### NET_LOGIN_FEEDBACK_DATA3 — [L3395–3401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3395-L3401)

`NET_LOGIN_FEEDBACK_DATA3()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3397) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3397) **call_expression** `EMNET_MSG(0)`
- [L3398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3398) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGIN_FEEDBACK_DATA3)`
- [L3398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3398) **sizeof_expression** `sizeof(NET_LOGIN_FEEDBACK_DATA3)`
- [L3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3399) **assignment_expression** `nUserNum = 0`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3400) **binary_expression** `USR_ID_LENGTH+1`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3400) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3400) **call_expression** `memset(szUserid, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3400) **sizeof_expression** `sizeof(CHAR)`


### NET_LOGOUT_DATA — [L3413–3421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3413-L3421)

`NET_LOGOUT_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3415) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3415) **call_expression** `EMNET_MSG(0)`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3416) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGOUT_DATA)`
- [L3416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3416) **sizeof_expression** `sizeof(NET_LOGOUT_DATA)`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3417) **binary_expression** `USR_ID_LENGTH+1`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3417) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3417) **call_expression** `memset(szUserID, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3417) **sizeof_expression** `sizeof(CHAR)`
- [L3418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3418) **assignment_expression** `nGameTime = 0`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3419) **assignment_expression** `nUserNum = -1`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3420) **assignment_expression** `nChaNum = 0`


### DAUM_NET_LOGOUT_DATA — [L3433–3441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3433-L3441)

`DAUM_NET_LOGOUT_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3435) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3435) **call_expression** `EMNET_MSG(0)`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3436) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_LOGOUT_DATA)`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3436) **sizeof_expression** `sizeof(DAUM_NET_LOGOUT_DATA)`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3437) **binary_expression** `DAUM_MAX_UID_LENGTH+1`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3437) **binary_expression** `sizeof(CHAR) * (DAUM_MAX_UID_LENGTH+1)`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3437) **call_expression** `memset(szUID, 0, sizeof(CHAR) * (DAUM_MAX_UID_LENGTH+1))`
- [L3437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3437) **sizeof_expression** `sizeof(CHAR)`
- [L3438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3438) **assignment_expression** `nGameTime = 0`
- [L3439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3439) **assignment_expression** `nUserNum = -1`
- [L3440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3440) **assignment_expression** `nChaNum = 0`


### NET_LOGOUT_DATA_SIMPLE — [L3450–3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3450-L3455)

`NET_LOGOUT_DATA_SIMPLE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3452) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3452) **call_expression** `EMNET_MSG(0)`
- [L3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3453) **assignment_expression** `nmg.dwSize = sizeof(NET_LOGOUT_DATA_SIMPLE)`
- [L3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3453) **sizeof_expression** `sizeof(NET_LOGOUT_DATA_SIMPLE)`
- [L3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3454) **binary_expression** `USR_ID_LENGTH+1`
- [L3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3454) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3454) **call_expression** `memset(szUserID, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3454) **sizeof_expression** `sizeof(CHAR)`


### NET_CHARACTER_INC_DEC — [L3464–3469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3464-L3469)

`NET_CHARACTER_INC_DEC()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3466) **assignment_expression** `nmg.dwSize = sizeof(NET_CHARACTER_INC_DEC)`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3466) **sizeof_expression** `sizeof(NET_CHARACTER_INC_DEC)`
- [L3467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3467) **assignment_expression** `nmg.nType = NET_MSG_CHA_DECREASE`
- [L3468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3468) **assignment_expression** `nUserNum = 0`


### NET_CREATE_ACCOUNT_DATA — [L3480–3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3480-L3487)

`NET_CREATE_ACCOUNT_DATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3482) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3482) **call_expression** `EMNET_MSG(0)`
- [L3483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3483) **assignment_expression** `nmg.dwSize = sizeof(NET_CREATE_ACCOUNT_DATA)`
- [L3483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3483) **sizeof_expression** `sizeof(NET_CREATE_ACCOUNT_DATA)`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3484) **binary_expression** `USR_ID_LENGTH+1`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3484) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3484) **call_expression** `memset(szAccountName, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3484) **sizeof_expression** `sizeof(CHAR)`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3485) **binary_expression** `USR_PASS_LENGTH+1`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3485) **binary_expression** `sizeof(CHAR) * (USR_PASS_LENGTH+1)`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3485) **call_expression** `memset(szPassword, <number>, sizeof(CHAR) * (USR_PASS_LENGTH+<number>))`
- [L3485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3485) **sizeof_expression** `sizeof(CHAR)`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3486) **binary_expression** `USR_ID_LENGTH+1`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3486) **binary_expression** `sizeof(CHAR) * (USR_ID_LENGTH+1)`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3486) **call_expression** `memset(szUserName, 0, sizeof(CHAR) * (USR_ID_LENGTH+1))`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3486) **sizeof_expression** `sizeof(CHAR)`


### NET_CLIENT_VERSION — [L3497–3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3497-L3503)

`NET_CLIENT_VERSION() : nPatchProgramVer(0) , nGameProgramVer(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3501) **call_expression** `memset( this, 0, sizeof(NET_CLIENT_VERSION) )`
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3501) **sizeof_expression** `sizeof(NET_CLIENT_VERSION)`
- [L3502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3502) **assignment_expression** `nmg.dwSize = sizeof(NET_CLIENT_VERSION)`
- [L3502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3502) **sizeof_expression** `sizeof(NET_CLIENT_VERSION)`


### NET_REQ_RAND_KEY — [L3510–3514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3510-L3514)

`NET_REQ_RAND_KEY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3512) **assignment_expression** `nmg.dwSize = sizeof(NET_REQ_RAND_KEY)`
- [L3512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3512) **sizeof_expression** `sizeof(NET_REQ_RAND_KEY)`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3513) **assignment_expression** `nmg.nType = NET_MSG_REQ_RAND_KEY`


### NET_ENCRYPT_KEY — [L3525–3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3525-L3531)

`NET_ENCRYPT_KEY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3527) **assignment_expression** `nmg.dwSize = sizeof(NET_ENCRYPT_KEY)`
- [L3527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3527) **sizeof_expression** `sizeof(NET_ENCRYPT_KEY)`
- [L3528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3528) **assignment_expression** `nmg.nType = NET_MSG_SND_ENCRYPT_KEY`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3530) **binary_expression** `ENCRYPT_KEY+1`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3530) **binary_expression** `sizeof(CHAR) * (ENCRYPT_KEY+1)`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3530) **call_expression** `memset(szEncryptKey, 0, sizeof(CHAR) * (ENCRYPT_KEY+1))`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3530) **sizeof_expression** `sizeof(CHAR)`


### NET_SERVER_INFO — [L3553–3557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3553-L3557)

`NET_SERVER_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3555) **call_expression** `memset(this, 0, sizeof(NET_SERVER_INFO))`
- [L3555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3555) **sizeof_expression** `sizeof(NET_SERVER_INFO)`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3556) **assignment_expression** `nmg.dwSize = sizeof(NET_SERVER_INFO)`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3556) **sizeof_expression** `sizeof(NET_SERVER_INFO)`


### NET_SERVER_CUR_INFO — [L3565–3569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3565-L3569)

`NET_SERVER_CUR_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3567) **call_expression** `memset(this, 0, sizeof(NET_SERVER_CUR_INFO))`
- [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3567) **sizeof_expression** `sizeof(NET_SERVER_CUR_INFO)`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3568) **assignment_expression** `nmg.dwSize = sizeof(NET_SERVER_CUR_INFO)`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3568) **sizeof_expression** `sizeof(NET_SERVER_CUR_INFO)`


### NET_SERVER_CHANNEL_INFO — [L3582–3592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3582-L3592)

`NET_SERVER_CHANNEL_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3584) **assignment_expression** `nmg.nType = NET_MSG_SND_CHANNEL_STATE`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3585) **assignment_expression** `nmg.dwSize = sizeof(NET_SERVER_CHANNEL_INFO)`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3585) **sizeof_expression** `sizeof(NET_SERVER_CHANNEL_INFO)`
- [L3587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3587) **assignment_expression** `nServerGroup = 0`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3588) **assignment_expression** `nChannel = 0`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3589) **assignment_expression** `nChannelCurrentUser = 0`
- [L3590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3590) **assignment_expression** `nChannelMaxUser = 0`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3591) **assignment_expression** `bPk = true`


### NET_SERVER_CHANNEL_FULL_INFO — [L3604–3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3604-L3613)

`NET_SERVER_CHANNEL_FULL_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3606) **assignment_expression** `nmg.nType = NET_MSG_SND_CHANNEL_FULL_STATE`
- [L3607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3607) **assignment_expression** `nmg.dwSize = sizeof(NET_SERVER_CHANNEL_FULL_INFO)`
- [L3607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3607) **sizeof_expression** `sizeof(NET_SERVER_CHANNEL_FULL_INFO)`
- [L3609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3609) **assignment_expression** `nServerGroup = 0`
- [L3610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3610) **assignment_expression** `nChannel = 0`
- [L3611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3611) **assignment_expression** `bChannelFull = FALSE`
- [L3612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3612) **assignment_expression** `nChannelCurrentUser = 0`


### NET_CUR_INFO_LOGIN — [L3621–3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3621-L3625)

`NET_CUR_INFO_LOGIN()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3623) **assignment_expression** `nmg.nType = EMNET_MSG(0)`
- [L3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3623) **call_expression** `EMNET_MSG(0)`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3624) **assignment_expression** `nmg.dwSize = sizeof(NET_CUR_INFO_LOGIN)`
- [L3624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3624) **sizeof_expression** `sizeof(NET_CUR_INFO_LOGIN)`


### NET_RECONNECT_FILED — [L3632–3636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3632-L3636)

`NET_RECONNECT_FILED()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3634) **assignment_expression** `nmg.dwSize = sizeof(NET_RECONNECT_FILED)`
- [L3634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3634) **sizeof_expression** `sizeof(NET_RECONNECT_FILED)`
- [L3635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3635) **assignment_expression** `nmg.nType = NET_MSG_RECONNECT_FIELD`


### NET_NEW_CHA — [L3653–3665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3653-L3665)

`NET_NEW_CHA() : nIndex(0), wSchool(0), wFace(0), wHair(0), wHairColor(0), wSex(0), fScaleRange( 1.0f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3662) **assignment_expression** `nmg.dwSize = sizeof(NET_NEW_CHA)`
- [L3662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3662) **sizeof_expression** `sizeof(NET_NEW_CHA)`
- [L3663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3663) **assignment_expression** `nmg.nType = NET_MSG_CHA_NEW`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3664) **binary_expression** `CHR_ID_LENGTH+1`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3664) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3664) **call_expression** `memset(szChaName, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3664) **sizeof_expression** `sizeof(char)`


### NET_NEW_CHA_FB — [L3677–3683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3677-L3683)

`NET_NEW_CHA_FB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3679) **assignment_expression** `nmg.dwSize = sizeof(NET_NEW_CHA_FB)`
- [L3679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3679) **sizeof_expression** `sizeof(NET_NEW_CHA_FB)`
- [L3680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3680) **assignment_expression** `nmg.nType = NET_MSG_CHA_NEW_FB`
- [L3681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3681) **assignment_expression** `nChaNum = 0`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3682) **assignment_expression** `wChaRemain = 0`


### NET_CHA_REQ_BA_INFO — [L3693–3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3693-L3698)

`NET_CHA_REQ_BA_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3695) **assignment_expression** `nmg.dwSize = sizeof(NET_CHA_REQ_BA_INFO)`
- [L3695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3695) **sizeof_expression** `sizeof(NET_CHA_REQ_BA_INFO)`
- [L3696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3696) **assignment_expression** `nmg.nType = NET_MSG_REQ_CHA_BAINFO`


### NET_CHA_BBA_INFO — [L3708–3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3708-L3713)

`NET_CHA_BBA_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3710) **call_expression** `memset(this, 0, sizeof(NET_CHA_BBA_INFO))`
- [L3710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3710) **sizeof_expression** `sizeof(NET_CHA_BBA_INFO)`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3711) **assignment_expression** `nmg.dwSize = sizeof(NET_CHA_BBA_INFO)`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3711) **sizeof_expression** `sizeof(NET_CHA_BBA_INFO)`
- [L3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3712) **assignment_expression** `nChaSNum = 0`


### NET_CHA_BA_INFO — [L3722–3726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3722-L3726)

`NET_CHA_BA_INFO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3724) **assignment_expression** `nmg.dwSize = sizeof(NET_CHA_BA_INFO)`
- [L3724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3724) **sizeof_expression** `sizeof(NET_CHA_BA_INFO)`
- [L3725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3725) **assignment_expression** `nChaNum = 0`


### NET_CHA_DEL — [L3735–3740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3735-L3740)

`NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3737) **assignment_expression** `nmg.dwSize = sizeof(NET_CHA_DEL)`
- [L3737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3737) **sizeof_expression** `sizeof(NET_CHA_DEL)`
- [L3738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3738) **assignment_expression** `nChaNum = 0`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3739) **binary_expression** `USR_PASS_LENGTH+1`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3739) **binary_expression** `sizeof(char) * (USR_PASS_LENGTH+1)`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3739) **call_expression** `memset(szPass2, 0, sizeof(char) * (USR_PASS_LENGTH+1))`
- [L3739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3739) **sizeof_expression** `sizeof(char)`


### DAUM_NET_CHA_DEL — [L3749–3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3749-L3753)

`DAUM_NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3751) **assignment_expression** `nmg.dwSize = sizeof(DAUM_NET_CHA_DEL)`
- [L3751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3751) **sizeof_expression** `sizeof(DAUM_NET_CHA_DEL)`
- [L3752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3752) **assignment_expression** `nChaNum = 0`


### TERRA_NET_CHA_DEL — [L3766–3770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3766-L3770)

`TERRA_NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3768) **assignment_expression** `nmg.dwSize = sizeof(TERRA_NET_CHA_DEL)`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3768) **sizeof_expression** `sizeof(TERRA_NET_CHA_DEL)`
- [L3769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3769) **assignment_expression** `nChaNum = 0`


### GSP_NET_CHA_DEL — [L3783–3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3783-L3788)

`GSP_NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3785) **assignment_expression** `nmg.dwSize = sizeof(GSP_NET_CHA_DEL)`
- [L3785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3785) **sizeof_expression** `sizeof(GSP_NET_CHA_DEL)`
- [L3786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3786) **assignment_expression** `nmg.nType = GSP_NET_MSG_CHA_DEL`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3787) **assignment_expression** `nChaNum = 0`


### EXCITE_NET_CHA_DEL — [L3801–3805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3801-L3805)

`EXCITE_NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3803) **assignment_expression** `nmg.dwSize = sizeof(EXCITE_NET_CHA_DEL)`
- [L3803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3803) **sizeof_expression** `sizeof(EXCITE_NET_CHA_DEL)`
- [L3804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3804) **assignment_expression** `nChaNum = 0`


### JAPAN_NET_CHA_DEL — [L3818–3822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3818-L3822)

`JAPAN_NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3820) **assignment_expression** `nmg.dwSize = sizeof(JAPAN_NET_CHA_DEL)`
- [L3820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3820) **sizeof_expression** `sizeof(JAPAN_NET_CHA_DEL)`
- [L3821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3821) **assignment_expression** `nChaNum = 0`


### GS_NET_CHA_DEL — [L3836–3841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3836-L3841)

`GS_NET_CHA_DEL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3838) **assignment_expression** `nmg.dwSize = sizeof(GS_NET_CHA_DEL)`
- [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3838) **sizeof_expression** `sizeof(GS_NET_CHA_DEL)`
- [L3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3839) **assignment_expression** `nChaNum = 0`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3840) **binary_expression** `GS_USER_PASS+1`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3840) **binary_expression** `sizeof(char) * (GS_USER_PASS+1)`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3840) **call_expression** `memset(szPass2, 0, sizeof(char) * (GS_USER_PASS+1))`
- [L3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3840) **sizeof_expression** `sizeof(char)`


### NET_CHA_DEL_FB — [L3852–3859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3852-L3859)

`NET_CHA_DEL_FB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3854) **assignment_expression** `nmg.dwSize = sizeof(NET_CHA_DEL_FB)`
- [L3854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3854) **sizeof_expression** `sizeof(NET_CHA_DEL_FB)`
- [L3855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3855) **assignment_expression** `nChaNum = 0`
- [L3856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3856) **assignment_expression** `wChaRemain = 0`
- [L3857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3857) **assignment_expression** `nExtremeM = 0`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h#L3858) **assignment_expression** `nExtremeW = 0`
