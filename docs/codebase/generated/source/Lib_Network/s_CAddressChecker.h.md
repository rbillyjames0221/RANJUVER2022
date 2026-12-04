# RanSource/Lib_Network/s_CAddressChecker.h

Source: [RanSource/Lib_Network/s_CAddressChecker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h)

- Encoding: `cp949`; lines: 165
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L3) `afxcoll.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L2-L3) **preproc_def** `#define S_ADDRESS_CHECKER_H_`
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L7-L8) **preproc_def** `#define MAX_IP_LENGTH 20 // IP 번호 문자열 최대값`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L11-L12) **preproc_function_def** `#define SAFE_DELETE(p) if( p ) { delete (p); (p) = NULL; }`
- [L41–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L41-L53) **struct_specifier** `ADDRESS_INFO`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L43) **field_declaration** `_TCHAR szAddress[MAX_IP_LENGTH+1];`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L44) **field_declaration** `int nRefCount;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L45) **field_declaration** `DWORD dwTime;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L54) **type_definition** `typedef ADDRESS_INFO* LPADDRESS_INFO;`
- [L79–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L79-L162) **class_specifier** `CAddressChecker`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L82) **field_declaration** `static CAddressChecker* GetInstance();`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L83) **field_declaration** `static void ReleaseInstance();`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L86) **declaration** `CAddressChecker(int nBlockCount=10);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L87) **declaration** `~CAddressChecker(void);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L89) **field_declaration** `static CAddressChecker* SelfInstance;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L92) **field_declaration** `CMapStringToPtr m_AddressMap;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L93) **field_declaration** `CMapStringToPtr m_KnownAddress;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L94) **field_declaration** `CMapStringToPtr m_BlockAddress;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L96) **field_declaration** `int m_nBlockCount;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L98) **field_declaration** `CRITICAL_SECTION m_CriticalSection;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L104) **field_declaration** `void setBlockCount(int nBlockCount);`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L108) **field_declaration** `int save();`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L113) **field_declaration** `int addKnownAddress(const _TCHAR* szAddress);`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L120) **field_declaration** `int addBlockAddress(const _TCHAR* szAddress, DWORD dwBlockTime=0);`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L125) **field_declaration** `bool isKnownAddress (CString strAddress);`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L130) **field_declaration** `bool isBlock(const _TCHAR* szAddress, DWORD dwCurrentTime=0);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L135) **field_declaration** `int deleteAddress(const _TCHAR* szAddress);`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L139) **field_declaration** `int resetBlockAddress();`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L144) **field_declaration** `bool deleteBlockAddress(const _TCHAR* szAddress);`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L147) **field_declaration** `LPADDRESS_INFO findAddress(CString strAddress);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L151) **field_declaration** `int insertAddress(const _TCHAR* szAddress);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L153) **field_declaration** `int deleteAll();`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L155) **field_declaration** `int deleteKnownAddressAll();`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L156) **field_declaration** `int deleteBlockAddressAll();`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L158) **field_declaration** `bool isBlockAddress(CString strAddress, DWORD dwCurrentTime=0);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L160) **field_declaration** `int getRefCount(const _TCHAR* szAddress);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L161) **field_declaration** `int setRefCount(const _TCHAR* szAddress, int nCount=0);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L1) `#ifndef S_ADDRESS_CHECKER_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L2) `#define S_ADDRESS_CHECKER_H_`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L6) `#ifndef MAX_IP_LENGTH`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L7) `#define MAX_IP_LENGTH 20`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L8) `#endif`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L10) `#ifndef SAFE_DELETE`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L11) `#define SAFE_DELETE(p) if( p ) { delete (p); (p) = NULL; }`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L12) `#endif`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L165) `#endif`

## Function list
- [L47–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L47-L52) `ADDRESS_INFO() : nRefCount(0) , dwTime(0)` → [`ADDRESS_INFO`](../../symbols/a6.md#sym-a653290b9874d1ee600c43f048d751910a882d29)

### ADDRESS_INFO — [L47–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L47-L52)

`ADDRESS_INFO() : nRefCount(0) , dwTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L51) **binary_expression** `MAX_IP_LENGTH+1`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L51) **binary_expression** `sizeof(_TCHAR) * (MAX_IP_LENGTH+1)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L51) **call_expression** `memset(szAddress, 0, sizeof(_TCHAR) * (MAX_IP_LENGTH+1))`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L51) **sizeof_expression** `sizeof(_TCHAR)`

## Global, member initializer and inline expression evidence
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L43) **binary_expression** `MAX_IP_LENGTH+1`

## Call-name cross-reference candidates
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L51)

## Lexical fallback (review macro or parser coverage)
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L54) `typedef ADDRESS_INFO* LPADDRESS_INFO;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L82) `static CAddressChecker* GetInstance();`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L89) `static CAddressChecker* SelfInstance;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L113) `int addKnownAddress(const _TCHAR* szAddress);`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L120) `int addBlockAddress(const _TCHAR* szAddress, DWORD dwBlockTime=0);`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L130) `bool isBlock(const _TCHAR* szAddress, DWORD dwCurrentTime=0);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L135) `int deleteAddress(const _TCHAR* szAddress);`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L144) `bool deleteBlockAddress(const _TCHAR* szAddress);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L151) `int insertAddress(const _TCHAR* szAddress);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L160) `int getRefCount(const _TCHAR* szAddress);`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAddressChecker.h#L161) `int setRefCount(const _TCHAR* szAddress, int nCount=0);`
