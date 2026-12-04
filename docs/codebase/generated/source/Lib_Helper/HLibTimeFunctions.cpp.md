# RanSource/Lib_Helper/HLibTimeFunctions.cpp

Source: [RanSource/Lib_Helper/HLibTimeFunctions.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp)

- Encoding: `utf-8-sig`; lines: 64
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L2) `HLibTimeFunctions.h` — relative-exact: [RanSource/Lib_Helper/HLibTimeFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L6) `#endif`

## Function list
- [L10–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L10-L53) `BOOL timestamp_correction( TIMESTAMP_STRUCT& _tsTime )` → [`timestamp_correction`](../../symbols/ad.md#sym-ad9b6b55dff7d1213f5457722605e4a218084648)
- [L55–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L55-L63) `__time64_t timestamp_timet64( TIMESTAMP_STRUCT _tsTime )` → [`timestamp_timet64`](../../symbols/34.md#sym-34d0c5c03baa07182db87fc90068a11a37df468e)

### timestamp_correction — [L10–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L10-L53)

`BOOL timestamp_correction( TIMESTAMP_STRUCT& _tsTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L12) **init_declarator** `tOrig = _tsTime`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L14) **binary_expression** `_tsTime.year < 1970`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L14) **binary_expression** `_tsTime.year < 1970 \|\| _tsTime.year >= 2999`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L14) **binary_expression** `_tsTime.year >= 2999`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L14) **if_statement** `if (_tsTime.year < 1970 \|\| _tsTime.year >= 2999)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L15) **assignment_expression** `_tsTime.year = 1970`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L16) **assignment_expression** `_tsTime.month = 2`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L17) **assignment_expression** `_tsTime.day = 1`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L18) **assignment_expression** `_tsTime.hour = 1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L19) **assignment_expression** `_tsTime.minute = 1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L20) **assignment_expression** `_tsTime.second = 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L23) **binary_expression** `_tsTime.month <= 0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L23) **binary_expression** `_tsTime.month <= 0 \|\| _tsTime.month > 12`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L23) **binary_expression** `_tsTime.month > 12`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L23) **if_statement** `if (_tsTime.month <= 0 \|\| _tsTime.month > 12)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L24) **assignment_expression** `_tsTime.month = 2`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L27) **binary_expression** `_tsTime.day <= 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L27) **binary_expression** `_tsTime.day <= 0 \|\| _tsTime.day > 31`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L27) **binary_expression** `_tsTime.day > 31`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L27) **if_statement** `if (_tsTime.day <= 0 \|\| _tsTime.day > 31)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L28) **assignment_expression** `_tsTime.day = 1`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L31) **binary_expression** `_tsTime.hour < 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L31) **binary_expression** `_tsTime.hour < 0 \|\| _tsTime.hour > 23`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L31) **binary_expression** `_tsTime.hour > 23`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L31) **if_statement** `if (_tsTime.hour < 0 \|\| _tsTime.hour > 23 )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L32) **assignment_expression** `_tsTime.hour = 1`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L35) **binary_expression** `_tsTime.minute < 0`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L35) **binary_expression** `_tsTime.minute < 0 \|\| _tsTime.minute > 59`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L35) **binary_expression** `_tsTime.minute > 59`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L35) **if_statement** `if (_tsTime.minute < 0 \|\| _tsTime.minute > 59 )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L36) **assignment_expression** `_tsTime.minute = 1`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L39) **binary_expression** `_tsTime.second < 0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L39) **binary_expression** `_tsTime.second < 0 \|\| _tsTime.second > 59`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L39) **binary_expression** `_tsTime.second > 59`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L39) **if_statement** `if (_tsTime.second < 0 \|\| _tsTime.second > 59 )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L40) **assignment_expression** `_tsTime.second = 1`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43) **binary_expression** `tOrig.year != _tsTime.year`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43) **if_statement** `if ( tOrig.year != _tsTime.year \|\| tOrig.month != _tsTime.month \|\| tOrig.day != _tsTime.day \|\| tOrig.hour != _tsTime.hour \|\| tOrig.minute != _tsTime.minute \|\| tOrig.second != _tsTime.second )`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43-L44) **binary_expression** `tOrig.year != _tsTime.year \|\| tOrig.month != _tsTime.month`
- [L43–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43-L45) **binary_expression** `tOrig.year != _tsTime.year \|\| tOrig.month != _tsTime.month \|\| tOrig.day != _tsTime.day`
- [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43-L46) **binary_expression** `tOrig.year != _tsTime.year \|\| tOrig.month != _tsTime.month \|\| tOrig.day != _tsTime.day \|\| tOrig.hour != _tsTime.hour`
- [L43–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43-L47) **binary_expression** `tOrig.year != _tsTime.year \|\| tOrig.month != _tsTime.month \|\| tOrig.day != _tsTime.day \|\| tOrig.hour != _tsTime.hour \|\| tOrig.minute != _tsTime.minute`
- [L43–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L43-L48) **binary_expression** `tOrig.year != _tsTime.year \|\| tOrig.month != _tsTime.month \|\| tOrig.day != _tsTime.day \|\| tOrig.hour != _tsTime.hour \|\| tOrig.minute != _tsTime.minute \|\| tOrig.second != _tsTime.second`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L44) **binary_expression** `tOrig.month != _tsTime.month`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L45) **binary_expression** `tOrig.day != _tsTime.day`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L46) **binary_expression** `tOrig.hour != _tsTime.hour`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L47) **binary_expression** `tOrig.minute != _tsTime.minute`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L48) **binary_expression** `tOrig.second != _tsTime.second`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L49) **return_statement** `return FALSE;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L52) **return_statement** `return TRUE;`

### timestamp_timet64 — [L55–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L55-L63)

`__time64_t timestamp_timet64( TIMESTAMP_STRUCT _tsTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L57) **call_expression** `timestamp_correction( _tsTime )`
- [L59–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L59-L60) **init_declarator** `cTime( _tsTime.year, _tsTime.month, _tsTime.day, _tsTime.hour, _tsTime.minute, _tsTime.second )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L62) **call_expression** `cTime.GetTime()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L62) **return_statement** `return cTime.GetTime();`

## Call-name cross-reference candidates
- [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L62)
- [`timestamp_correction`](../../symbols/ad.md#sym-ad9b6b55dff7d1213f5457722605e4a218084648): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.cpp#L57)
