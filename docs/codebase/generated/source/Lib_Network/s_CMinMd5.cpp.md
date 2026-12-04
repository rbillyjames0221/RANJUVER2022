# RanSource/Lib_Network/s_CMinMd5.cpp

Source: [RanSource/Lib_Network/s_CMinMd5.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp)

- Encoding: `cp949`; lines: 177
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L2) `s_CMinMd5.h` — relative-exact: [RanSource/Lib_Network/s_CMinMd5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L6) `#endif`

## Function list
- [L10–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L10-L15) `CMinMd5::CMinMd5(void) : m_hCryptProv(NULL) , m_dwHashLen(16)` → [`CMinMd5`](../../symbols/0b.md#sym-0b7d958c67a73b705155c4e3afc188f071ecb49c)
- [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L17-L21) `CMinMd5::~CMinMd5(void)` → [`~CMinMd5`](../../symbols/13.md#sym-13308444d3f1de46d0433ddda081ee0c65c44bf3)
- [L23–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L23-L66) `bool CMinMd5::Init()` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L68–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L68-L104) `bool CMinMd5::GetMd5(CString& strSource, CString& strTarget)` → [`GetMd5`](../../symbols/c0.md#sym-c03248c2421cc2f17aec1ff5767b72dde7f19ae0)
- [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L106-L109) `void CMinMd5::ExciteSetSecretKey(const char* szSecretKey)` → [`ExciteSetSecretKey`](../../symbols/29.md#sym-292dbbf4f730d563b17ae3db300b998308fd1422)
- [L111–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L111-L139) `bool CMinMd5::ExciteGetMd5(const char* szU, const char* szT, const char* szMd5)` → [`ExciteGetMd5`](../../symbols/8f.md#sym-8f856d01f119e08d60232e3afd2d4057524fbaf4)
- [L141–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L141-L176) `bool CMinMd5::ExciteCheckDate(CString& strDate)` → [`ExciteCheckDate`](../../symbols/4a.md#sym-4a4f181b52fdc3c727a95611c26535c85de98099)

### CMinMd5::CMinMd5 — [L10–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L10-L15)

`CMinMd5::CMinMd5(void) : m_hCryptProv(NULL) , m_dwHashLen(16)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L14) **call_expression** `Init()`

### CMinMd5::~CMinMd5 — [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L17-L21)

`CMinMd5::~CMinMd5(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L19) **if_statement** `if (m_hCryptProv)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L20) **call_expression** `CryptReleaseContext(m_hCryptProv, 0)`

### CMinMd5::Init — [L23–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L23-L66)

`bool CMinMd5::Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L32) **if_statement** `if (!CryptAcquireContext(&m_hCryptProv, NULL, NULL, PROV_RSA_FULL, 0))`
- [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L32-L36) **call_expression** `CryptAcquireContext(&m_hCryptProv, NULL, NULL, PROV_RSA_FULL, 0)`
- [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L32-L36) **unary_expression** `!CryptAcquireContext(&m_hCryptProv, NULL, NULL, PROV_RSA_FULL, 0)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L38) **call_expression** `GetLastError()`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L38) **init_declarator** `nRetCode = GetLastError()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L41) **binary_expression** `nRetCode == NTE_BAD_KEYSET`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L41) **if_statement** `if (nRetCode == NTE_BAD_KEYSET)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L43) **if_statement** `if (!CryptAcquireContext(&m_hCryptProv, NULL, NULL, PROV_RSA_FULL, CRYPT_NEWKEYSET))`
- [L43–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L43-L47) **call_expression** `CryptAcquireContext(&m_hCryptProv, NULL, NULL, PROV_RSA_FULL, CRYPT_NEWKEYSET)`
- [L43–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L43-L47) **unary_expression** `!CryptAcquireContext(&m_hCryptProv, NULL, NULL, PROV_RSA_FULL, CRYPT_NEWKEYSET)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L49) **assignment_expression** `nRetCode = GetLastError()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L49) **call_expression** `GetLastError()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L50) **return_statement** `return false;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L54) **return_statement** `return true;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L59) **return_statement** `return false;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L64) **return_statement** `return true;`

### CMinMd5::GetMd5 — [L68–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L68-L104)

`bool CMinMd5::GetMd5(CString& strSource, CString& strTarget)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L70) **init_declarator** `hHash = NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L72) **call_expression** `strSource.GetLength()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L72) **init_declarator** `dwContent = strSource.GetLength()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L73) **call_expression** `strSource.GetString()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L73) **cast_expression** `(const BYTE*) strSource.GetString()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L73) **init_declarator** `* pbContent = (const BYTE*) strSource.GetString()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L75) **call_expression** `strTarget.Empty()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L77) **call_expression** `CryptCreateHash(m_hCryptProv, CALG_MD5, 0, 0, &hHash)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L77) **if_statement** `if (!CryptCreateHash(m_hCryptProv, CALG_MD5, 0, 0, &hHash))`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L77) **unary_expression** `!CryptCreateHash(m_hCryptProv, CALG_MD5, 0, 0, &hHash)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L79) **call_expression** `GetLastError()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L79) **init_declarator** `nError = GetLastError()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L80) **return_statement** `return false;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L83) **call_expression** `CryptHashData(hHash, pbContent, dwContent, 0)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L83) **if_statement** `if (!CryptHashData(hHash, pbContent, dwContent, 0))`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L83) **unary_expression** `!CryptHashData(hHash, pbContent, dwContent, 0)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L85) **call_expression** `CryptDestroyHash(hHash)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L85) **if_statement** `if (hHash)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L86) **return_statement** `return false;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L89) **call_expression** `CryptGetHashParam(hHash, HP_HASHVAL, bHash, &m_dwHashLen, 0)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L89) **if_statement** `if (!CryptGetHashParam(hHash, HP_HASHVAL, bHash, &m_dwHashLen, 0))`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L89) **unary_expression** `!CryptGetHashParam(hHash, HP_HASHVAL, bHash, &m_dwHashLen, 0)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L91) **call_expression** `CryptDestroyHash(hHash)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L91) **if_statement** `if (hHash)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L92) **return_statement** `return false;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L96) **binary_expression** `i<16`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L96) **for_statement** `for (int i=0; i<16; i++)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L96) **init_declarator** `i=0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L96) **update_expression** `i++`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L98) **call_expression** `strTemp.Format("<string>", bHash[i])`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L99) **assignment_expression** `strTarget += strTemp`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L102) **call_expression** `CryptDestroyHash(hHash)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L102) **if_statement** `if (hHash)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L103) **return_statement** `return true;`

### CMinMd5::ExciteSetSecretKey — [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L106-L109)

`void CMinMd5::ExciteSetSecretKey(const char* szSecretKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L108) **assignment_expression** `m_strSecretKey = szSecretKey`

### CMinMd5::ExciteGetMd5 — [L111–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L111-L139)

`bool CMinMd5::ExciteGetMd5(const char* szU, const char* szT, const char* szMd5)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L115) **binary_expression** `szMd5 == NULL`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L115) **binary_expression** `szT == NULL`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L115) **binary_expression** `szU == NULL`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L115) **binary_expression** `szU == NULL \|\| szT == NULL`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L115) **binary_expression** `szU == NULL \|\| szT == NULL \|\| szMd5 == NULL`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L115) **if_statement** `if (szU == NULL \|\| szT == NULL \|\| szMd5 == NULL)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L116) **return_statement** `return false;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L118) **init_declarator** `strU = szU`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L119) **init_declarator** `strT = szT`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L120) **binary_expression** `strU + strT`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L120) **binary_expression** `strU + strT + m_strSecretKey`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L120) **init_declarator** `strTemp = strU + strT + m_strSecretKey`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L121) **init_declarator** `strMd5Source = szMd5`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L124) **binary_expression** `GetMd5(strTemp, strMd5Target) == false`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L124) **call_expression** `GetMd5(strTemp, strMd5Target)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L124) **if_statement** `if (GetMd5(strTemp, strMd5Target) == false)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L126) **return_statement** `return false;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L130) **binary_expression** `strMd5Source.CompareNoCase(strMd5Target) == 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L130) **call_expression** `strMd5Source.CompareNoCase(strMd5Target)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L130) **if_statement** `if (strMd5Source.CompareNoCase(strMd5Target) == 0)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L132) **return_statement** `return true;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L136) **return_statement** `return false;`

### CMinMd5::ExciteCheckDate — [L141–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L141-L176)

`bool CMinMd5::ExciteCheckDate(CString& strDate)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L143) **binary_expression** `strDate.GetLength() != 14`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L143) **call_expression** `strDate.GetLength()`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L143) **if_statement** `if (strDate.GetLength() != 14)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L144) **return_statement** `return false;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L146) **call_expression** `CTime::GetCurrentTime()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L146) **init_declarator** `tNow = CTime::GetCurrentTime()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152) **assignment_expression** `nYear = atoi(strDate.Mid( 0, 4).GetString())`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152) **call_expression** `atoi(strDate.Mid( 0, 4).GetString())`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152) **call_expression** `strDate.Mid( 0, 4)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152) **call_expression** `strDate.Mid( 0, 4).GetString()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153) **assignment_expression** `nMonth = atoi(strDate.Mid( 4, 2).GetString())`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153) **call_expression** `atoi(strDate.Mid( 4, 2).GetString())`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153) **call_expression** `strDate.Mid( 4, 2)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153) **call_expression** `strDate.Mid( 4, 2).GetString()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154) **assignment_expression** `nDay = atoi(strDate.Mid( 6, 2).GetString())`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154) **call_expression** `atoi(strDate.Mid( 6, 2).GetString())`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154) **call_expression** `strDate.Mid( 6, 2)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154) **call_expression** `strDate.Mid( 6, 2).GetString()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155) **assignment_expression** `nHour = atoi(strDate.Mid( 8, 2).GetString())`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155) **call_expression** `atoi(strDate.Mid( 8, 2).GetString())`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155) **call_expression** `strDate.Mid( 8, 2)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155) **call_expression** `strDate.Mid( 8, 2).GetString()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156) **assignment_expression** `nMin = atoi(strDate.Mid(10, 2).GetString())`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156) **call_expression** `atoi(strDate.Mid(10, 2).GetString())`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156) **call_expression** `strDate.Mid(10, 2)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156) **call_expression** `strDate.Mid(10, 2).GetString()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157) **assignment_expression** `nSec = atoi(strDate.Mid(12, 2).GetString())`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157) **call_expression** `atoi(strDate.Mid(12, 2).GetString())`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157) **call_expression** `strDate.Mid(12, 2)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157) **call_expression** `strDate.Mid(12, 2).GetString()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L161) **binary_expression** `nYear < 1971`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L161) **binary_expression** `nYear < 1971 \|\| nYear > 2037`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L161) **binary_expression** `nYear > 2037`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L161) **if_statement** `if (nYear < 1971 \|\| nYear > 2037)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L161) **return_statement** `return false;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L162) **binary_expression** `nMonth < 1`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L162) **binary_expression** `nMonth < 1 \|\| nMonth > 12`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L162) **binary_expression** `nMonth > 12`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L162) **if_statement** `if (nMonth < 1 \|\| nMonth > 12)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L162) **return_statement** `return false;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L163) **binary_expression** `nDay < 1`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L163) **binary_expression** `nDay < 1 \|\| nDay > 31`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L163) **binary_expression** `nDay > 31`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L163) **if_statement** `if (nDay < 1 \|\| nDay > 31)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L163) **return_statement** `return false;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L164) **binary_expression** `nHour < 0`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L164) **binary_expression** `nHour < 0 \|\| nHour > 23`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L164) **binary_expression** `nHour > 23`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L164) **if_statement** `if (nHour < 0 \|\| nHour > 23)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L164) **return_statement** `return false;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L165) **binary_expression** `nMin < 0`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L165) **binary_expression** `nMin < 0 \|\| nMin > 59`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L165) **binary_expression** `nMin > 59`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L165) **if_statement** `if (nMin < 0 \|\| nMin > 59)`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L165) **return_statement** `return false;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L166) **binary_expression** `nSec < 0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L166) **binary_expression** `nSec < 0 \|\| nSec > 59`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L166) **binary_expression** `nSec > 59`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L166) **if_statement** `if (nSec < 0 \|\| nSec > 59)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L166) **return_statement** `return false;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L170) **binary_expression** `tFireTime.GetTime() - tNow.GetTime()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L170) **call_expression** `tFireTime.GetTime()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L170) **call_expression** `tNow.GetTime()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L170) **init_declarator** `diffTime = tFireTime.GetTime() - tNow.GetTime()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L172) **binary_expression** `diffTime > 0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L172) **if_statement** `if (diffTime > 0)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L173) **return_statement** `return true;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L175) **return_statement** `return false;`

## Call-name cross-reference candidates
- [`CompareNoCase`](../../symbols/0f.md#sym-0f9d215bc32599e5cb12b78acbf5688f8753cbc3): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L130)
- [`CryptAcquireContext`](../../symbols/b5.md#sym-b58449d1525017934eb7e3d37bd81ff729861858): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L32), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L43)
- [`CryptCreateHash`](../../symbols/91.md#sym-91dec56df8320f3592fd1fdd6a4a19d8127bdfb2): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L77)
- [`CryptDestroyHash`](../../symbols/da.md#sym-dad1f995b44bbac5f9ff09422c17627739ba3f19): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L85), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L91), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L102)
- [`CryptGetHashParam`](../../symbols/c3.md#sym-c3519b031dd812aa2c01fcc99884062348bfb32e): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L89)
- [`CryptHashData`](../../symbols/71.md#sym-719684483429c037220ae14c4601a9afcb30da57): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L83)
- [`CryptReleaseContext`](../../symbols/9d.md#sym-9d089bb57c2338ca91203d204f728ff93e7f0873): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L20)
- [`Empty`](../../symbols/31.md#sym-3159fe421b3221381b3c778dc1c3c26e4540be37): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L75)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L98)
- [`GetCurrentTime`](../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L146)
- [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L38), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L49), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L79)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L72), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L143)
- [`GetMd5`](../../symbols/c0.md#sym-c03248c2421cc2f17aec1ff5767b72dde7f19ae0): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L124)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L73), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157)
- [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L170)
- [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L14)
- [`Mid`](../../symbols/9a.md#sym-9a6af7cd96b7e433741fe9ab5647c15b471e4708): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157)
- [`atoi`](../../symbols/00.md#sym-0053a5b8229aa8aa86017f0e8b3e05ac9bca0235): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L152), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L154), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L155), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L156), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L157)

## Lexical fallback (review macro or parser coverage)
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L52) `else`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L57) `else`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L62) `else`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L106) `void CMinMd5::ExciteSetSecretKey(const char* szSecretKey)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L111) `bool CMinMd5::ExciteGetMd5(const char* szU,`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L112) `const char* szT,`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L113) `const char* szMd5)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L128) `else`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L134) `else`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMinMd5.cpp#L174) `else`
