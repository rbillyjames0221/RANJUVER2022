# RanSource/Lib_Network/NSPCID.cpp

Source: [RanSource/Lib_Network/NSPCID.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp)

- Encoding: `utf-8-sig`; lines: 87
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L2) `NSPCID.h` — relative-exact: [RanSource/Lib_Network/NSPCID.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L3) `Hash/MD52.h` — basename-candidate: [RanSource/Lib_Engine/Hash/MD52.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/MD52.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L10-L11) **preproc_def** `#define INFO_UINT_SIZE 10`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L11-L12) **preproc_def** `#define INFO_MACSTRING_SIZE 14`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L12-L13) **preproc_def** `#define INFO_BUFFER_SIZE 32767`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L8) `#endif`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L10) `#define INFO_UINT_SIZE 10`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L11) `#define INFO_MACSTRING_SIZE 14`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L12) `#define INFO_BUFFER_SIZE 32767`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L16-L22) `USHORT _getVolumeHash()` → [`_getVolumeHash`](../../symbols/81.md#sym-812a908e8c85c18157e9baca545ca90ce008ee11)
- [L36–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L36-L86) `std::string IDStringGet()` → [`IDStringGet`](../../symbols/31.md#sym-317c63c1357ca924111f13b73d6e22fdf7ce1b45)

### _getVolumeHash — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L16-L22)

`USHORT _getVolumeHash()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L18) **init_declarator** `serialNum = 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L19) **call_expression** `GetVolumeInformation( "<string>", NULL, 0, &serialNum, NULL, NULL, NULL, 0 )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L20) **binary_expression** `( serialNum + ( serialNum >> 16 )) & 0xFFFF`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L20) **binary_expression** `serialNum + ( serialNum >> 16 )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L20) **binary_expression** `serialNum >> 16`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L20) **call_expression** `(USHORT)(( serialNum + ( serialNum >> 16 )) & 0xFFFF )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L20) **init_declarator** `hash = (USHORT)(( serialNum + ( serialNum >> 16 )) & 0xFFFF )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L21) **return_statement** `return hash;`

### IDStringGet — [L36–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L36-L86)

`std::string IDStringGet()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L38) **init_declarator** `szINFO[INFO_BUFFER_SIZE] = {0}`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L42) **init_declarator** `dwBufLen = sizeof(AdapterInfo)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L42) **sizeof_expression** `sizeof(AdapterInfo)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L43) **call_expression** `GetAdaptersInfo( AdapterInfo, &dwBufLen )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L43) **init_declarator** `dwStatus = GetAdaptersInfo( AdapterInfo, &dwBufLen )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L44) **binary_expression** `dwStatus == NO_ERROR`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L44) **if_statement** `if(dwStatus == NO_ERROR)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L46) **init_declarator** `pAdapterInfo = AdapterInfo`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L47) **while_statement** `while( pAdapterInfo )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L49) **init_declarator** `szTemp[INFO_MACSTRING_SIZE] = {0}`
- [L50–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L50-L56) **call_expression** `sprintf( szTemp, "<string>", pAdapterInfo->Address[0], pAdapterInfo->Address[1], pAdapterInfo->Address[2], pAdapterInfo->Address[3], pAdapterInfo->Address[4], pAdapterInfo->Address[5])`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L58) **call_expression** `strcat( szINFO, szTemp )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L59) **assignment_expression** `pAdapterInfo = pAdapterInfo->Next`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L64) **init_declarator** `dwbufCharCount = INFO_BUFFER_SIZE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L68) **assignment_expression** `dwbufCharCount = INFO_BUFFER_SIZE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L69) **call_expression** `GetComputerName( szinfoBuf, &dwbufCharCount )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L69) **if_statement** `if( GetComputerName( szinfoBuf, &dwbufCharCount ) )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L70) **call_expression** `strcat( szINFO, szinfoBuf )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L74) **init_declarator** `szvolumeSerial[INFO_UINT_SIZE] = {0}`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L75) **call_expression** `_getVolumeHash()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L75) **call_expression** `sprintf( szvolumeSerial, "<string>", _getVolumeHash() )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L76) **call_expression** `strcat( szINFO, szvolumeSerial )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L84) **call_expression** `md5( szINFO, INFO_BUFFER_SIZE )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L84) **init_declarator** `strHash = md5( szINFO, INFO_BUFFER_SIZE )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L85) **return_statement** `return strHash;`

## Call-name cross-reference candidates
- [`GetAdaptersInfo`](../../symbols/5c.md#sym-5cfabb525bc55cf7c617dc3dda6e39c975d9e51c): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L43)
- [`GetComputerName`](../../symbols/7c.md#sym-7c4eed87daac5d83c692a567361c4d5566126e13): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L69)
- [`GetVolumeInformation`](../../symbols/dd.md#sym-ddb392651d25e429c1fc282e6e0508008703e7c9): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L19)
- [`USHORT`](../../symbols/63.md#sym-63e558d691ebae5862cec7aa8ac03ad3a1478cfc): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L20)
- [`_getVolumeHash`](../../symbols/81.md#sym-812a908e8c85c18157e9baca545ca90ce008ee11): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L75)
- [`md5`](../../symbols/c1.md#sym-c1ea94f7e524679d0cf34ab7b0b28abe41ba732b): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L84)
- [`sprintf`](../../symbols/28.md#sym-28e7617692334dfe7e5fa6201d64cc35b4288116): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L50), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L75)
- [`strcat`](../../symbols/4a.md#sym-4ad96f473a804e5077780e51723c447b2926c7e1): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L58), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L70), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/NSPCID.cpp#L76)
