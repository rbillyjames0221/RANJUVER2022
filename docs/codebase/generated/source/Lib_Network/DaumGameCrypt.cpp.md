# RanSource/Lib_Network/DaumGameCrypt.cpp

Source: [RanSource/Lib_Network/DaumGameCrypt.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp)

- Encoding: `utf-8-sig`; lines: 118
- Parsed function definitions: 7; syntax errors: 4
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L2) `DaumGameCrypt.h` — relative-exact: [RanSource/Lib_Network/DaumGameCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L4) `comutil.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L3) `#ifdef _WIN32`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L7) `#endif`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L11) `#endif`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L29) `#ifdef _WIN32`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L33) `#else`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L35) `#endif`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L36) `#endif`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L47) `#ifdef _WIN32`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L51) `#else`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L56) `#endif`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L57) `#endif`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L65) `#ifdef _WIN32`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L73) `#else`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L75) `#endif`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L76) `#endif`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L84) `#ifdef _WIN32`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L92) `#else`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L95) `#endif`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L96) `#endif`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L104) `#ifdef _WIN32`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L112) `#else`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L115) `#endif`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L116) `#endif`

## Function list
- [L13–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L13-L16) `CDaumGameCrypt::CDaumGameCrypt( void ) : m_bInit( FALSE )` → [`CDaumGameCrypt`](../../symbols/c5.md#sym-c573632960f64e732f0123e7315521367c398cb6)
- [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L18-L21) `CDaumGameCrypt::~CDaumGameCrypt( void )` → [`~CDaumGameCrypt`](../../symbols/cd.md#sym-cd2616a9946adf5fe22fe9eb58fc5af9d2c77726)
- [L23–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L23-L39) `BOOL CDaumGameCrypt::Init( void )` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L41–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L41-L59) `void CDaumGameCrypt::Destroy( void )` → [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L61–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L61-L78) `BOOL CDaumGameCrypt::SetKey( LPCTSTR szKey )` → [`SetKey`](../../symbols/81.md#sym-81c1073357ff2503d84765f70fdd93564d2d8025)
- [L80–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L80-L98) `BOOL CDaumGameCrypt::Encrypt( IN LPCTSTR szText, OUT LPTSTR szEncryptText, int nMaxSize )` → [`Encrypt`](../../symbols/9f.md#sym-9f726188c1cb1a38b9b77be49af7cfa14c360330)
- [L100–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L100-L118) `BOOL CDaumGameCrypt::Decrypt( IN LPCTSTR szEncryptedText, OUT LPTSTR szText, int nMaxSize )` → [`Decrypt`](../../symbols/72.md#sym-72c38db3971a6ea8814a247896137b5e9178d049)

### CDaumGameCrypt::CDaumGameCrypt — [L13–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L13-L16)

`CDaumGameCrypt::CDaumGameCrypt( void ) : m_bInit( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L15) **call_expression** `Init()`

### CDaumGameCrypt::~CDaumGameCrypt — [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L18-L21)

`CDaumGameCrypt::~CDaumGameCrypt( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L20) **call_expression** `Destroy()`

### CDaumGameCrypt::Init — [L23–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L23-L39)

`BOOL CDaumGameCrypt::Init( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L25) **binary_expression** `m_bInit == TRUE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L25) **if_statement** `if( m_bInit == TRUE )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L26) **return_statement** `return FALSE;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L27) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L30) **call_expression** `CoInitialize( NULL )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L31) **call_expression** `m_pEncrypt.CreateInstance( DAUM::CLSID_Encrypt, NULL, CLSCTX_INPROC_SERVER )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L32) **call_expression** `m_pDecrypt.CreateInstance( DAUM::CLSID_Decrypt, NULL, CLSCTX_INPROC_SERVER )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L34) **assignment_expression** `m_pCryptor = new ::daum_encrypt_type`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L34) **new_expression** `new ::daum_encrypt_type`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L37) **assignment_expression** `m_bInit = TRUE`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L38) **return_statement** `return TRUE;`

### CDaumGameCrypt::Destroy — [L41–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L41-L59)

`void CDaumGameCrypt::Destroy( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L43) **binary_expression** `m_bInit == FALSE`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L43) **if_statement** `if( m_bInit == FALSE )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L44) **return_statement** `return;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L45) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L48) **assignment_expression** `m_pEncrypt = NULL`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L49) **assignment_expression** `m_pDecrypt = NULL`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L50) **call_expression** `CoUninitialize()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L52) **if_statement** `if( m_pCryptor )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L53) **delete_expression** `delete m_pCryptor`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L54) **assignment_expression** `m_pCryptor = NULL`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L58) **assignment_expression** `m_bInit = FALSE`

### CDaumGameCrypt::SetKey — [L61–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L61-L78)

`BOOL CDaumGameCrypt::SetKey( LPCTSTR szKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L63) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L66) **try_statement** `try`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L67) **call_expression** `_bstr_t( szKey )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L67) **call_expression** `m_pEncrypt->Init( _bstr_t( szKey ) )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L68) **call_expression** `_bstr_t( szKey )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L68) **call_expression** `m_pDecrypt->Init( _bstr_t( szKey ) )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L70) **catch_clause** `catch( _com_error e )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L71) **return_statement** `return FALSE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L74) **call_expression** `daum_encrypt_init( m_pCryptor, (LPTSTR) szKey )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L74) **cast_expression** `(LPTSTR) szKey`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L77) **return_statement** `return TRUE;`

### CDaumGameCrypt::Encrypt — [L80–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L80-L98)

`BOOL CDaumGameCrypt::Encrypt( IN LPCTSTR szText, OUT LPTSTR szEncryptText, int nMaxSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L82) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L85) **try_statement** `try`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L86) **call_expression** `_bstr_t( szText )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L86) **call_expression** `m_pEncrypt->PutInput( _bstr_t( szText ) )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87) **call_expression** `_bstr_t( m_pEncrypt->GetOutput() )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87) **call_expression** `_tcsncpy( szEncryptText, (LPCTSTR) _bstr_t( m_pEncrypt->GetOutput() ), nMaxSize )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87) **call_expression** `m_pEncrypt->GetOutput()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87) **cast_expression** `(LPCTSTR) _bstr_t( m_pEncrypt->GetOutput() )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L89) **catch_clause** `catch( _com_error e )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L90) **return_statement** `return FALSE;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93) **binary_expression** `daum_encrypt( m_pCryptor, (LPTSTR) szText, _tcslen( szText ), szEncryptText, &nMaxSize ) != 0`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93) **call_expression** `_tcslen( szText )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93) **call_expression** `daum_encrypt( m_pCryptor, (LPTSTR) szText, _tcslen( szText ), szEncryptText, &nMaxSize )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93) **cast_expression** `(LPTSTR) szText`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93) **if_statement** `if( daum_encrypt( m_pCryptor, (LPTSTR) szText, _tcslen( szText ), szEncryptText, &nMaxSize ) != 0 )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L94) **return_statement** `return FALSE;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L97) **return_statement** `return TRUE;`

### CDaumGameCrypt::Decrypt — [L100–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L100-L118)

`BOOL CDaumGameCrypt::Decrypt( IN LPCTSTR szEncryptedText, OUT LPTSTR szText, int nMaxSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L102) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L105) **try_statement** `try`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L106) **call_expression** `_bstr_t( szEncryptedText )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L106) **call_expression** `m_pDecrypt->PutInput( _bstr_t( szEncryptedText ) )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107) **call_expression** `_bstr_t( m_pDecrypt->GetOutput() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107) **call_expression** `_tcsncpy( szText, (LPCTSTR) _bstr_t( m_pDecrypt->GetOutput() ), nMaxSize )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107) **call_expression** `m_pDecrypt->GetOutput()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107) **cast_expression** `(LPCTSTR) _bstr_t( m_pDecrypt->GetOutput() )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L109) **catch_clause** `catch( _com_error e )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L110) **return_statement** `return FALSE;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113) **binary_expression** `daum_decrypt( m_pCryptor, (LPTSTR) szEncryptedText, _tcslen( szEncryptedText ), szText, &nMaxSize ) != 0`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113) **call_expression** `_tcslen( szEncryptedText )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113) **call_expression** `daum_decrypt( m_pCryptor, (LPTSTR) szEncryptedText, _tcslen( szEncryptedText ), szText, &nMaxSize )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113) **cast_expression** `(LPTSTR) szEncryptedText`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113) **if_statement** `if( daum_decrypt( m_pCryptor, (LPTSTR) szEncryptedText, _tcslen( szEncryptedText ), szText, &nMaxSize ) != 0 )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L114) **return_statement** `return FALSE;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L117) **return_statement** `return TRUE;`

## Call-name cross-reference candidates
- [`CoInitialize`](../../symbols/91.md#sym-917f6579adbee60c1246df416b972d3ee90c05fb): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L30)
- [`CoUninitialize`](../../symbols/0d.md#sym-0d3e14386c2443b6f4c7fce6cdbe90a0c36085e9): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L50)
- [`CreateInstance`](../../symbols/37.md#sym-379eb91cbdbdca10d34d48efabfbba43d54681a7): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L31), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L32)
- [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L20)
- [`GetOutput`](../../symbols/6f.md#sym-6f77a7ab96f907ebf62dce2036f7c20df57bca32): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107)
- [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L15), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L68)
- [`PutInput`](../../symbols/18.md#sym-187d2bc21664e25e75ec2d0c2acb9d079c753f0e): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L86), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L106)
- [`_bstr_t`](../../symbols/e6.md#sym-e62b5c4c8ef3026d3de67badd174a6183cf903a5): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L68), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L86), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L106), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113)
- [`_tcsncpy`](../../symbols/b8.md#sym-b8db05501e1f95bc2668cae719d975f97137c354): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L87), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L107)
- [`daum_decrypt`](../../symbols/f3.md#sym-f37d672a9ebaae875457b753061868454d3a8eda): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L113)
- [`daum_encrypt`](../../symbols/03.md#sym-0358b6e6cca01a5ed74559d64c61aed5511b494a): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L93)
- [`daum_encrypt_init`](../../symbols/e9.md#sym-e99157bc255aff4ea1191b5dba3f87f92d110e80): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L74)

## Parser issue locations
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L80) ERROR
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L80) ERROR
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L100) ERROR
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.cpp#L100) ERROR
