# RanSource/Lib_Network/DaumGameAuth.cpp

Source: [RanSource/Lib_Network/DaumGameAuth.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp)

- Encoding: `utf-8-sig`; lines: 76
- Parsed function definitions: 6; syntax errors: 2
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L2) `DaumGameAuth.h` — relative-exact: [RanSource/Lib_Network/DaumGameAuth.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L3) `stdlib.h` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L4) `time.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L11-L12) **preproc_function_def** `#define SAFE_DELETE(p) if( p ) { delete (p); (p) = NULL; }`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L8) `#endif`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L10) `#ifndef SAFE_DELETE`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L11) `#define SAFE_DELETE(p) if( p ) { delete (p); (p) = NULL; }`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L12) `#endif`

## Function list
- [L14–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L14-L16) `CDaumGameAuth::CDaumGameAuth( void ) : m_pCryptor( NULL )` → [`CDaumGameAuth`](../../symbols/6c.md#sym-6c376f3c0958070aca226f0eb7f0744482c062ac)
- [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L18-L21) `CDaumGameAuth::~CDaumGameAuth( void )` → [`~CDaumGameAuth`](../../symbols/6e.md#sym-6eec21c54f1122ceaa5a7aabe234b8e49fd6ec47)
- [L23–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L23-L29) `BOOL CDaumGameAuth::Init( LPCTSTR szKey )` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L31-L36) `BOOL CDaumGameAuth::SetSource( LPCTSTR szSourceString )` → [`SetSource`](../../symbols/97.md#sym-97b2a399b543ac14d10c129f2fdf76e6912dc58e)
- [L38–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L38-L64) `BOOL CDaumGameAuth::GetData( IN LPCTSTR szKeyName, OUT LPTSTR szBuffer, int nMaxLength )` → [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L66–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L66-L75) `BOOL CDaumGameAuth::IsTimeExpired( void )` → [`IsTimeExpired`](../../symbols/86.md#sym-8687b81a9b63bedb7f6476b8abfc369c4e743314)

### CDaumGameAuth::CDaumGameAuth — [L14–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L14-L16)

`CDaumGameAuth::CDaumGameAuth( void ) : m_pCryptor( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDaumGameAuth::~CDaumGameAuth — [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L18-L21)

`CDaumGameAuth::~CDaumGameAuth( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L20) **call_expression** `SAFE_DELETE( m_pCryptor )`

### CDaumGameAuth::Init — [L23–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L23-L29)

`BOOL CDaumGameAuth::Init( LPCTSTR szKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L25) **call_expression** `SAFE_DELETE( m_pCryptor )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L26) **assignment_expression** `m_pCryptor = new CDaumGameCrypt`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L26) **new_expression** `new CDaumGameCrypt`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L27) **call_expression** `m_pCryptor->SetKey( szKey )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L28) **return_statement** `return TRUE;`

### CDaumGameAuth::SetSource — [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L31-L36)

`BOOL CDaumGameAuth::SetSource( LPCTSTR szSourceString )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L33) **binary_expression** `m_pCryptor->Decrypt( szSourceString, m_szSourceString, MAX_SOURCE_LENGTH ) == FALSE`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L33) **call_expression** `m_pCryptor->Decrypt( szSourceString, m_szSourceString, MAX_SOURCE_LENGTH )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L33) **if_statement** `if( m_pCryptor->Decrypt( szSourceString, m_szSourceString, MAX_SOURCE_LENGTH ) == FALSE )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L34) **return_statement** `return FALSE;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L35) **return_statement** `return TRUE;`

### CDaumGameAuth::GetData — [L38–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L38-L64)

`BOOL CDaumGameAuth::GetData( IN LPCTSTR szKeyName, OUT LPTSTR szBuffer, int nMaxLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L44) **assignment_expression** `*szBuffer = "<string>"`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L46) **call_expression** `_tcscpy( szFullKeyName, szKeyName )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L47) **call_expression** `_tcscat( szFullKeyName, "<string>" )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L49) **assignment_expression** `pData = _tcsstr( m_szSourceString, szFullKeyName )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L49) **call_expression** `_tcsstr( m_szSourceString, szFullKeyName )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L50) **binary_expression** `pData == NULL`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L50) **if_statement** `if( pData == NULL )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L51) **return_statement** `return FALSE;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L52) **assignment_expression** `pData += _tcslen( szFullKeyName )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L52) **call_expression** `_tcslen( szFullKeyName )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L53) **assignment_expression** `pDestData = _tcschr( pData, "<string>" )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L53) **binary_expression** `(pDestData = _tcschr( pData, "<string>" )) == NULL`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L53) **call_expression** `_tcschr( pData, "<string>" )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L53) **if_statement** `if( (pDestData = _tcschr( pData, "<string>" )) == NULL )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L54) **assignment_expression** `pDestData = pData + _tcslen( pData )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L54) **binary_expression** `pData + _tcslen( pData )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L54) **call_expression** `_tcslen( pData )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56) **assignment_expression** `nBufferSize = (int) (INT_PTR) ((TCHAR *) pDestData - (TCHAR *) pData)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56) **binary_expression** `(TCHAR *) pDestData - (TCHAR *) pData`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56) **call_expression** `(INT_PTR) ((TCHAR *) pDestData - (TCHAR *) pData)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56) **cast_expression** `(TCHAR *) pData`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56) **cast_expression** `(TCHAR *) pDestData`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56) **cast_expression** `(int) (INT_PTR) ((TCHAR *) pDestData - (TCHAR *) pData)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L58) **binary_expression** `nMaxLength <= nBufferSize`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L58) **if_statement** `if( nMaxLength <= nBufferSize )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L59) **assignment_expression** `nBufferSize = nMaxLength - 1`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L59) **binary_expression** `nMaxLength - 1`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L60) **call_expression** `_tcsncpy( szBuffer, pData, nBufferSize )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L61) **assignment_expression** `*(szBuffer + nBufferSize) = "<string>"`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L61) **binary_expression** `szBuffer + nBufferSize`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L63) **return_statement** `return TRUE;`

### CDaumGameAuth::IsTimeExpired — [L66–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L66-L75)

`BOOL CDaumGameAuth::IsTimeExpired( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L70) **binary_expression** `GetData( _T("<string>"), szTime, 256 ) == FALSE`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L70) **call_expression** `GetData( _T("<string>"), szTime, 256 )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L70) **call_expression** `_T("<string>")`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L70) **if_statement** `if( GetData( _T("<string>"), szTime, 256 ) == FALSE )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L71) **return_statement** `return TRUE;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72) **binary_expression** `_ttoi( szTime ) <= (time( NULL ) - EXPIRED_SECS)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72) **binary_expression** `time( NULL ) - EXPIRED_SECS`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72) **call_expression** `_ttoi( szTime )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72) **call_expression** `time( NULL )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72) **if_statement** `if( _ttoi( szTime ) <= (time( NULL ) - EXPIRED_SECS) )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L73) **return_statement** `return TRUE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L74) **return_statement** `return FALSE;`

## Call-name cross-reference candidates
- [`Decrypt`](../../symbols/72.md#sym-72c38db3971a6ea8814a247896137b5e9178d049): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L33)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L70)
- [`INT_PTR`](../../symbols/68.md#sym-68e53a5693c9fc9b9b1250288b7552cd0ff0e2f9): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L56)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L20), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L25)
- [`SetKey`](../../symbols/81.md#sym-81c1073357ff2503d84765f70fdd93564d2d8025): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L27)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L70)
- [`_tcscat`](../../symbols/61.md#sym-613c265b216a6b5d06e96c994c26154ff7db0509): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L47)
- [`_tcschr`](../../symbols/06.md#sym-0614ea1ef1bbe99090dd10d9c2d553e739829347): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L53)
- [`_tcscpy`](../../symbols/5f.md#sym-5fa71536d517bcefdcb02c1fdf23f89dc912d81a): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L46)
- [`_tcslen`](../../symbols/34.md#sym-34a2517e6dd24e3885de3a7ea3e52c73651e95ab): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L52), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L54)
- [`_tcsncpy`](../../symbols/b8.md#sym-b8db05501e1f95bc2668cae719d975f97137c354): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L60)
- [`_tcsstr`](../../symbols/06.md#sym-0623f413b25e826ee105aca0bd570b08948c38dd): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L49)
- [`_ttoi`](../../symbols/05.md#sym-05ae6b287d2993c6488811f4776b031daf891621): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72)
- [`time`](../../symbols/71.md#sym-714eea0f4c980736bde0065fe73f573487f08e3a): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L72)

## Lexical fallback (review macro or parser coverage)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L41) `TCHAR *pData, *pDestData;`

## Parser issue locations
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L38) ERROR
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameAuth.cpp#L38) ERROR
