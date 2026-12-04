# RanSource/Lib_Network/MinLzo.cpp

Source: [RanSource/Lib_Network/MinLzo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp)

- Encoding: `utf-8-sig`; lines: 180
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L2) `minlzo.h` — relative-casefold: [RanSource/Lib_Network/MinLzo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L6) `portab.h` — basename-candidate: [RanSource/Tik/Include/portab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L5-L6) **preproc_def** `#define WANT_LZO_MALLOC 1`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L9-L10) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L5) `#define WANT_LZO_MALLOC 1`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L8) `#ifdef _DEBUG`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L9) `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L10) `#endif`

## Function list
- [L15–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L15-L19) `CMinLzo& CMinLzo::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L38–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L38-L43) `CMinLzo::CMinLzo(void) : m_pWorkmem(NULL) , m_bInit(false)` → [`CMinLzo`](../../symbols/8e.md#sym-8ec7284da914bc90843a838de986350d8444deb1)
- [L45–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L45-L53) `CMinLzo::~CMinLzo(void)` → [`~CMinLzo`](../../symbols/55.md#sym-553601b13a1ef95d4f71e2a357a0e59281d0059d)
- [L55–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L55-L93) `int CMinLzo::init()` → [`init`](../../symbols/fd.md#sym-fd62812fbd9ec4c7f99aa4f6253fead2388eb238)
- [L95–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L95-L138) `int CMinLzo::lzoCompress (byte* pInBuffer, int nInLength, byte* pOutBuffer, int &nOutLength)` → [`lzoCompress`](../../symbols/3e.md#sym-3e8536dcbf74572cd90b93146f60da02f34ab667)
- [L140–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L140-L175) `int CMinLzo::lzoDeCompress (byte* pOutBuffer, int nOutLength, byte* pInBuffer, int &nNewLength)` → [`lzoDeCompress`](../../symbols/33.md#sym-331ad88b4f8914c70624c7bba602b5b1e059794b)
- [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L177-L180) `std::string& CMinLzo::getErrorString()` → [`getErrorString`](../../symbols/de.md#sym-def380cb805ff3a10d374ce5b7577dc0556fc32e)

### CMinLzo::GetInstance — [L15–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L15-L19)

`CMinLzo& CMinLzo::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L18) **return_statement** `return Instance;`

### CMinLzo::CMinLzo — [L38–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L38-L43)

`CMinLzo::CMinLzo(void) : m_pWorkmem(NULL) , m_bInit(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L42) **call_expression** `::InitializeCriticalSection(&m_CriticalSection)`

### CMinLzo::~CMinLzo — [L45–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L45-L53)

`CMinLzo::~CMinLzo(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L47) **binary_expression** `m_pWorkmem != NULL`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L47) **if_statement** `if (m_pWorkmem != NULL)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L49) **call_expression** `lzo_free(m_pWorkmem)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L50) **assignment_expression** `m_pWorkmem = NULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L52) **call_expression** `::DeleteCriticalSection(&m_CriticalSection)`

### CMinLzo::init — [L55–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L55-L93)

`int CMinLzo::init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L57) **binary_expression** `m_bInit == true`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L57) **if_statement** `if (m_bInit == true)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L59) **return_statement** `return MINLZO_SUCCESS;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L62) **binary_expression** `lzo_init() != LZO_E_OK`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L62) **call_expression** `lzo_init()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L62) **if_statement** `if (lzo_init() != LZO_E_OK)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L64) **assignment_expression** `m_strError = "<string>"`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L65) **assignment_expression** `m_bInit = false`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L66) **return_statement** `return MINLZO_ERROR;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L73) **binary_expression** `m_pWorkmem != NULL`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L73) **if_statement** `if (m_pWorkmem != NULL)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L75) **call_expression** `lzo_free(m_pWorkmem)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L76) **assignment_expression** `m_pWorkmem = NULL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L78) **assignment_expression** `m_pWorkmem = (lzo_bytep) lzo_malloc(LZO1X_1_MEM_COMPRESS)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L78) **call_expression** `lzo_malloc(LZO1X_1_MEM_COMPRESS)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L78) **cast_expression** `(lzo_bytep) lzo_malloc(LZO1X_1_MEM_COMPRESS)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L81) **binary_expression** `m_pWorkmem == NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L81) **if_statement** `if (m_pWorkmem == NULL)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L83) **assignment_expression** `m_strError = "<string>"`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L84) **assignment_expression** `m_bInit = false`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L85) **return_statement** `return MINLZO_ERROR;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L89) **assignment_expression** `m_bInit = true`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L90) **return_statement** `return MINLZO_SUCCESS;`

### CMinLzo::lzoCompress — [L95–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L95-L138)

`int CMinLzo::lzoCompress (byte* pInBuffer, int nInLength, byte* pOutBuffer, int &nOutLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L100) **binary_expression** `pInBuffer == NULL`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L100) **if_statement** `if (pInBuffer == NULL \|\| nInLength == 0 \|\| pOutBuffer == NULL)`
- [L100–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L100-L101) **binary_expression** `pInBuffer == NULL \|\| nInLength == 0`
- [L100–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L100-L102) **binary_expression** `pInBuffer == NULL \|\| nInLength == 0 \|\| pOutBuffer == NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L101) **binary_expression** `nInLength == 0`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L102) **binary_expression** `pOutBuffer == NULL`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L104) **assignment_expression** `m_strError = "<string>"`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L105) **return_statement** `return MINLZO_INPUT_DATA_ERROR;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L108) **init_declarator** `nReturn = 0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L110) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`
- [L112–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L112-L116) **assignment_expression** `nReturn = lzo1x_1_compress(pInBuffer, nInLength, pOutBuffer, (lzo_uint*) &nOutLength, m_pWorkmem)`
- [L112–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L112-L116) **call_expression** `lzo1x_1_compress(pInBuffer, nInLength, pOutBuffer, (lzo_uint*) &nOutLength, m_pWorkmem)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L115) **cast_expression** `(lzo_uint*) &nOutLength`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L118) **binary_expression** `nReturn == LZO_E_OK`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L118) **if_statement** `if (nReturn == LZO_E_OK)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L120) **binary_expression** `nOutLength >= nInLength`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L120) **if_statement** `if (nOutLength >= nInLength)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L122) **assignment_expression** `m_strError = "<string>"`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L123) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L124) **return_statement** `return MINLZO_CAN_NOT_COMPRESS;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L128) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L129) **return_statement** `return MINLZO_SUCCESS;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L134) **assignment_expression** `m_strError = "<string>"`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L135) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L136) **return_statement** `return MINLZO_INTERNAL_ERROR;`

### CMinLzo::lzoDeCompress — [L140–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L140-L175)

`int CMinLzo::lzoDeCompress (byte* pOutBuffer, int nOutLength, byte* pInBuffer, int &nNewLength)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L145) **binary_expression** `pOutBuffer == NULL`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L145) **if_statement** `if (pOutBuffer == NULL \|\| nOutLength == 0 \|\| pInBuffer == NULL)`
- [L145–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L145-L146) **binary_expression** `pOutBuffer == NULL \|\| nOutLength == 0`
- [L145–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L145-L147) **binary_expression** `pOutBuffer == NULL \|\| nOutLength == 0 \|\| pInBuffer == NULL`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L146) **binary_expression** `nOutLength == 0`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L147) **binary_expression** `pInBuffer == NULL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L149) **assignment_expression** `m_strError = "<string>"`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L150) **return_statement** `return MINLZO_INPUT_DATA_ERROR;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L153) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L154) **init_declarator** `nReturn = 0`
- [L158–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L158-L162) **assignment_expression** `nReturn = lzo1x_decompress_safe(pOutBuffer, nOutLength, pInBuffer, (lzo_uint*) &nNewLength, NULL)`
- [L158–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L158-L162) **call_expression** `lzo1x_decompress_safe(pOutBuffer, nOutLength, pInBuffer, (lzo_uint*) &nNewLength, NULL)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L161) **cast_expression** `(lzo_uint*) &nNewLength`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L164) **binary_expression** `nNewLength >= nOutLength`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L164) **binary_expression** `nReturn == LZO_E_OK`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L164) **binary_expression** `nReturn == LZO_E_OK && nNewLength >= nOutLength`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L164) **if_statement** `if (nReturn == LZO_E_OK && nNewLength >= nOutLength)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L166) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L167) **return_statement** `return MINLZO_SUCCESS;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L171) **assignment_expression** `m_strError = "<string>"`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L172) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L173) **return_statement** `return MINLZO_ERROR;`

### CMinLzo::getErrorString — [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L177-L180)

`std::string& CMinLzo::getErrorString()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L179) **return_statement** `return m_strError;`

## Call-name cross-reference candidates
- [`DeleteCriticalSection`](../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L52)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L110), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L153)
- [`InitializeCriticalSection`](../../symbols/a6.md#sym-a6e6dca0c3cf7cefd1bc2d438c51763c7bb09902): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L42)
- [`LeaveCriticalSection`](../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L123), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L128), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L135), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L166), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L172)
- [`lzo1x_1_compress`](../../symbols/7c.md#sym-7c53eceb097d0f201cad536ed3a08c569c9ce131): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L112)
- [`lzo1x_decompress_safe`](../../symbols/ef.md#sym-efe3aaeed2b685821ad3a73fae231656c0d6a5ea): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L158)
- [`lzo_free`](../../symbols/02.md#sym-0212b15cad0866b7f6273367a46bf60ae0b65c74): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L49), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L75)
- [`lzo_init`](../../symbols/7f.md#sym-7fbfc1af488d860aa09a5ea5cb8b550b306c3af0): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L62)
- [`lzo_malloc`](../../symbols/e6.md#sym-e6e0ac4b338fec527f6b8524bee29e69408f11b0): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L78)

## Lexical fallback (review macro or parser coverage)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L68) `else`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L87) `else`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L95) `int CMinLzo::lzoCompress (byte* pInBuffer,`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L97) `byte* pOutBuffer,`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L126) `else`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L132) `else`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L140) `int CMinLzo::lzoDeCompress (byte* pOutBuffer,`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L142) `byte* pInBuffer,`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.cpp#L169) `else`
