# RanSource/Lib_Network/minUuid.cpp

Source: [RanSource/Lib_Network/minUuid.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp)

- Encoding: `utf-8-sig`; lines: 88
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L2) `strsafe.h` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L3) `minUuid.h` — relative-exact: [RanSource/Lib_Network/minUuid.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.h)

## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L16) `#ifdef UNICODE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L24) `#else`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L32) `#endif`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L52) `#ifdef UNICODE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L60) `#else`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L68) `#endif`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L74) `#ifdef UNICODE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L79) `#else`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L84) `#endif`

## Function list
- [L8–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L8-L35) `int getUUID(TCHAR* pszUUID, size_t cchUUID)` → [`getUUID`](../../symbols/dd.md#sym-dde99e3a63cbd040f4a4c62f740689c56db83979)
- [L37–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L37-L45) `int getUUID(UUID &_uuid)` → [`getUUID`](../../symbols/dd.md#sym-dde99e3a63cbd040f4a4c62f740689c56db83979)
- [L47–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L47-L70) `int uuidToString(UUID &_uuid, TCHAR* pszUUID)` → [`uuidToString`](../../symbols/42.md#sym-426b8513147ba013db3dcd1f08e08f58083da395)
- [L72–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L72-L86) `int stringToUUID(TCHAR* pszUUID, UUID &_uuid)` → [`stringToUUID`](../../symbols/f8.md#sym-f818b1ca16d7681f484cfa742cc34e7aa98b677c)

### getUUID — [L8–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L8-L35)

`int getUUID(TCHAR* pszUUID, size_t cchUUID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L10) **binary_expression** `pszUUID == NULL`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L10) **if_statement** `if (pszUUID == NULL)`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L10) **return_statement** `return UUID_ERROR;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L13) **binary_expression** `RPC_S_OK == ::UuidCreate(&id)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L13) **call_expression** `::UuidCreate(&id)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L13) **if_statement** `if (RPC_S_OK == ::UuidCreate(&id))`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L15) **init_declarator** `* tmpid = NULL`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L17) **call_expression** `::UuidToString(&id, reinterpret_cast<unsigned short**>(&tmpid))`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L17) **call_expression** `reinterpret_cast<unsigned short**>(&tmpid)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L17) **init_declarator** `rpcResult = ::UuidToString(&id, reinterpret_cast<unsigned short**>(&tmpid))`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L18) **binary_expression** `RPC_S_OUT_OF_MEMORY != rpcResult`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L18) **if_statement** `if (RPC_S_OUT_OF_MEMORY != rpcResult)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L20) **call_expression** `StringCchCopy(pszUUID, cchUUID, tmpid)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L21) **call_expression** `::RpcStringFree(reinterpret_cast<unsigned short**>(&tmpid))`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L21) **call_expression** `reinterpret_cast<unsigned short**>(&tmpid)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L22) **return_statement** `return UUID_SUCCESS;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L25) **call_expression** `::UuidToString(&id, reinterpret_cast<unsigned char**>(&tmpid))`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L25) **call_expression** `reinterpret_cast<unsigned char**>(&tmpid)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L25) **init_declarator** `rpcResult = ::UuidToString(&id, reinterpret_cast<unsigned char**>(&tmpid))`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L26) **binary_expression** `RPC_S_OUT_OF_MEMORY != rpcResult`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L26) **if_statement** `if (RPC_S_OUT_OF_MEMORY != rpcResult)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L28) **call_expression** `StringCchCopy(pszUUID, cchUUID, tmpid)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L29) **call_expression** `::RpcStringFree(reinterpret_cast<unsigned char**>(&tmpid))`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L29) **call_expression** `reinterpret_cast<unsigned char**>(&tmpid)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L30) **return_statement** `return UUID_SUCCESS;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L34) **return_statement** `return UUID_ERROR;`

### getUUID — [L37–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L37-L45)

`int getUUID(UUID &_uuid)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L39) **binary_expression** `RPC_S_OK == ::UuidCreate(&_uuid)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L39) **call_expression** `::UuidCreate(&_uuid)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L39) **if_statement** `if (RPC_S_OK == ::UuidCreate(&_uuid))`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L40) **return_statement** `return UUID_SUCCESS;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L43) **return_statement** `return UUID_ERROR;`

### uuidToString — [L47–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L47-L70)

`int uuidToString(UUID &_uuid, TCHAR* pszUUID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L49) **binary_expression** `NULL == pszUUID`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L49) **if_statement** `if (NULL == pszUUID)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L49) **return_statement** `return UUID_ERROR;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L51) **init_declarator** `* tmpid = NULL`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L53) **call_expression** `::UuidToString(&_uuid, reinterpret_cast<unsigned short**>(&tmpid))`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L53) **call_expression** `reinterpret_cast<unsigned short**>(&tmpid)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L53) **init_declarator** `rpcResult = ::UuidToString(&_uuid, reinterpret_cast<unsigned short**>(&tmpid))`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L54) **binary_expression** `RPC_S_OUT_OF_MEMORY != rpcResult`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L54) **if_statement** `if (RPC_S_OUT_OF_MEMORY != rpcResult)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L56) **call_expression** `StringCchCopy(pszUUID, UUID_STR_LENGTH, tmpid)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L57) **call_expression** `::RpcStringFree(reinterpret_cast<unsigned short**>(&tmpid))`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L57) **call_expression** `reinterpret_cast<unsigned short**>(&tmpid)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L58) **return_statement** `return UUID_SUCCESS;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L61) **call_expression** `::UuidToString(&_uuid, reinterpret_cast<unsigned char**>(&tmpid))`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L61) **call_expression** `reinterpret_cast<unsigned char**>(&tmpid)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L61) **init_declarator** `rpcResult = ::UuidToString(&_uuid, reinterpret_cast<unsigned char**>(&tmpid))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L62) **binary_expression** `RPC_S_OUT_OF_MEMORY != rpcResult`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L62) **if_statement** `if (RPC_S_OUT_OF_MEMORY != rpcResult)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L64) **call_expression** `StringCchCopy(pszUUID, UUID_STR_LENGTH, tmpid)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L65) **call_expression** `::RpcStringFree(reinterpret_cast<unsigned char**>(&tmpid))`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L65) **call_expression** `reinterpret_cast<unsigned char**>(&tmpid)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L66) **return_statement** `return UUID_SUCCESS;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L69) **return_statement** `return UUID_ERROR;`

### stringToUUID — [L72–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L72-L86)

`int stringToUUID(TCHAR* pszUUID, UUID &_uuid)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L75) **binary_expression** `RPC_S_OK == ::UuidFromString(reinterpret_cast<unsigned short*>(pszUUID), &_uuid)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L75) **call_expression** `::UuidFromString(reinterpret_cast<unsigned short*>(pszUUID), &_uuid)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L75) **call_expression** `reinterpret_cast<unsigned short*>(pszUUID)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L75) **if_statement** `if (RPC_S_OK == ::UuidFromString(reinterpret_cast<unsigned short*>(pszUUID), &_uuid))`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L77) **return_statement** `return UUID_SUCCESS;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L80) **binary_expression** `RPC_S_OK == ::UuidFromString(reinterpret_cast<unsigned char*>(pszUUID), &_uuid)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L80) **call_expression** `::UuidFromString(reinterpret_cast<unsigned char*>(pszUUID), &_uuid)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L80) **call_expression** `reinterpret_cast<unsigned char*>(pszUUID)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L80) **if_statement** `if (RPC_S_OK == ::UuidFromString(reinterpret_cast<unsigned char*>(pszUUID), &_uuid))`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L82) **return_statement** `return UUID_SUCCESS;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L85) **return_statement** `return UUID_ERROR;`

## Call-name cross-reference candidates
- [`RpcStringFree`](../../symbols/01.md#sym-0171c377443f3d5329d05942c29e80fcf86faa27): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L21), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L29), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L57), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L65)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L20), [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L28), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L56), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L64)
- [`UuidCreate`](../../symbols/82.md#sym-82b92110494d88c3e76ce5ab6e6126bf0d3f7529): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L13), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L39)
- [`UuidFromString`](../../symbols/7e.md#sym-7eecc542f1843e76c2b287f45a333dfd78d251f5): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L75), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L80)
- [`UuidToString`](../../symbols/49.md#sym-497d55674ed56cfde451d23295d35f6c05f6ebf7): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L17), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L25), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L53), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L61)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L17), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L21), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L25), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L29), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L53), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L57), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L61), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L65), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L75), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L80)

## Lexical fallback (review macro or parser coverage)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L8) `int getUUID(TCHAR* pszUUID, size_t cchUUID)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L42) `else {`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L47) `int uuidToString(UUID &_uuid, TCHAR* pszUUID)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/minUuid.cpp#L72) `int stringToUUID(TCHAR* pszUUID, UUID &_uuid)`
