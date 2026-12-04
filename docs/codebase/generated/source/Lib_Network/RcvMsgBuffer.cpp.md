# RanSource/Lib_Network/RcvMsgBuffer.cpp

Source: [RanSource/Lib_Network/RcvMsgBuffer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp)

- Encoding: `cp949`; lines: 286
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L2) `s_NetGlobal.h` — relative-exact: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L3) `MinLzo.h` — relative-exact: [RanSource/Lib_Network/MinLzo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/MinLzo.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L4) `RcvMsgBuffer.h` — relative-exact: [RanSource/Lib_Network/RcvMsgBuffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L10-L11) **declaration** `const char* GARBAGE_DATA[] = { "<string>", "<string>", "<string>", "<string>", "<string>"/*, "<string>", "<string>", "<string>", "<string>", "<string>" */};`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L8) `#endif`

## Function list
- [L15–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L15-L26) `CRcvMsgBuffer::CRcvMsgBuffer() : m_pRcvBuffer(NULL) , m_pOneMsg(NULL) , m_pDecompressBuffer(NULL) , m_nRcvSize(0)` → [`CRcvMsgBuffer`](../../symbols/16.md#sym-1635091705410481a523a32517cde0cd4c21f576)
- [L28–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L28-L35) `CRcvMsgBuffer::~CRcvMsgBuffer(void)` → [`~CRcvMsgBuffer`](../../symbols/a0.md#sym-a058ccfa51921d7b3524e885ce887bb897b899af)
- [L42–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L42-L57) `int CRcvMsgBuffer::addRcvMsg(void* pMsg, int nSize)` → [`addRcvMsg`](../../symbols/71.md#sym-71b75baeb165d41475713cab379f69ad763ca9f8)
- [L87–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L87-L184) `void* CRcvMsgBuffer::getMsg(bool bClient)` → [`getMsg`](../../symbols/87.md#sym-870e0f80ac3ec2cfe3f78408655b8235f7abb0ae)
- [L186–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L186-L211) `int CRcvMsgBuffer::SetGarbageNum()` → [`SetGarbageNum`](../../symbols/68.md#sym-684c8b2a6c86a56f9fc4e1b9d874f18946d23f82)
- [L213–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L213-L268) `void* CRcvMsgBuffer::getOneMsg(bool bClient)` → [`getOneMsg`](../../symbols/23.md#sym-23a5a8dac2309552986fbbfd29137564a30ef1e5)
- [L270–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L270-L273) `void CRcvMsgBuffer::resetPosition()` → [`resetPosition`](../../symbols/af.md#sym-af3963e4431cf0eb86c925477804a86137f52e07)
- [L275–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L275-L278) `int CRcvMsgBuffer::getRcvSize()` → [`getRcvSize`](../../symbols/0f.md#sym-0fbdb7bdcd27c53e44f81edf5de4df45467b066f)
- [L280–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L280-L286) `void CRcvMsgBuffer::reset()` → [`reset`](../../symbols/91.md#sym-91ef0c1608b20c9c5bd9e003bbb600229c0dfeb1)

### CRcvMsgBuffer::CRcvMsgBuffer — [L15–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L15-L26)

`CRcvMsgBuffer::CRcvMsgBuffer() : m_pRcvBuffer(NULL) , m_pOneMsg(NULL) , m_pDecompressBuffer(NULL) , m_nRcvSize(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L21) **assignment_expression** `m_pRcvBuffer = new BYTE[NET_DATA_CLIENT_MSG_BUFSIZE]`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L21) **new_expression** `new BYTE[NET_DATA_CLIENT_MSG_BUFSIZE]`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L22) **assignment_expression** `m_pOneMsg = new BYTE[NET_DATA_BUFSIZE]`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L22) **new_expression** `new BYTE[NET_DATA_BUFSIZE]`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L23) **assignment_expression** `m_pDecompressBuffer = new BYTE[NET_DATA_BUFSIZE]`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L23) **new_expression** `new BYTE[NET_DATA_BUFSIZE]`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L25) **call_expression** `::InitializeCriticalSection(&m_CriticalSection)`

### CRcvMsgBuffer::~CRcvMsgBuffer — [L28–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L28-L35)

`CRcvMsgBuffer::~CRcvMsgBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L30) **call_expression** `SAFE_DELETE_ARRAY(m_pRcvBuffer)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L31) **call_expression** `SAFE_DELETE_ARRAY(m_pOneMsg)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L32) **call_expression** `SAFE_DELETE_ARRAY(m_pDecompressBuffer)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L34) **call_expression** `::DeleteCriticalSection(&m_CriticalSection)`

### CRcvMsgBuffer::addRcvMsg — [L42–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L42-L57)

`int CRcvMsgBuffer::addRcvMsg(void* pMsg, int nSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L44) **binary_expression** `nSize > CSendMsgBuffer::MAX_PACKET_SIZE`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L44) **binary_expression** `pMsg == NULL`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L44) **binary_expression** `pMsg == NULL \|\| nSize > CSendMsgBuffer::MAX_PACKET_SIZE`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L44) **if_statement** `if (pMsg == NULL \|\| nSize > CSendMsgBuffer::MAX_PACKET_SIZE)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L47) **return_statement** `return CSendMsgBuffer::BUFFER_ERROR;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L51) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L52) **binary_expression** `m_pRcvBuffer+m_nRcvSize`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L52) **call_expression** `memcpy(m_pRcvBuffer+m_nRcvSize, pMsg, nSize)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L53) **assignment_expression** `m_nRcvSize += nSize`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L54) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L55) **return_statement** `return m_nRcvSize;`

### CRcvMsgBuffer::getMsg — [L87–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L87-L184)

`void* CRcvMsgBuffer::getMsg(bool bClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L89) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L91) **cast_expression** `(NET_MSG_GENERIC*) m_pRcvBuffer`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L91) **init_declarator** `* pNmg = (NET_MSG_GENERIC*) m_pRcvBuffer`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L94) **binary_expression** `m_nRcvSize < sizeof(NET_MSG_GENERIC)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L94) **if_statement** `if ((m_nRcvSize < sizeof(NET_MSG_GENERIC)) \|\| (m_nRcvSize < (int) pNmg->dwSize))`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L94) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L94–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L94-L95) **binary_expression** `(m_nRcvSize < sizeof(NET_MSG_GENERIC)) \|\| (m_nRcvSize < (int) pNmg->dwSize)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L95) **binary_expression** `m_nRcvSize < (int) pNmg->dwSize`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L95) **cast_expression** `(int) pNmg->dwSize`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L99) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L100) **return_statement** `return NULL;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **binary_expression** `pNmg->dwSize < sizeof(NET_MSG_GENERIC)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **binary_expression** `pNmg->dwSize == 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **binary_expression** `pNmg->dwSize == 0 \|\| pNmg->dwSize > NET_DATA_BUFSIZE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **binary_expression** `pNmg->dwSize == 0 \|\| pNmg->dwSize > NET_DATA_BUFSIZE \|\| pNmg->dwSize < sizeof(NET_MSG_GENERIC)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **binary_expression** `pNmg->dwSize > NET_DATA_BUFSIZE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **if_statement** `if (pNmg->dwSize == 0 \|\| pNmg->dwSize > NET_DATA_BUFSIZE \|\| pNmg->dwSize < sizeof(NET_MSG_GENERIC) )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L104) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L107) **call_expression** `resetPosition()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L108) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L109) **return_statement** `return NULL;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L112) **binary_expression** `NET_MSG_COMPRESS == pNmg->nType`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L112) **if_statement** `if (NET_MSG_COMPRESS == pNmg->nType)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L114) **cast_expression** `(NET_COMPRESS*) pNmg`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L114) **init_declarator** `* pNmc = (NET_COMPRESS*) pNmg`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L116) **binary_expression** `true == pNmc->bCompress`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L116) **if_statement** `if (true == pNmc->bCompress)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L120) **cast_expression** `(int) pNmc->nmg.dwSize`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L120) **init_declarator** `nCompressSize = (int) pNmc->nmg.dwSize`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L123) **init_declarator** `nDeCompressSize = NET_DATA_BUFSIZE`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132) **binary_expression** `(byte*) pNmc+sizeof(NET_COMPRESS)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132) **call_expression** `CMinLzo::GetInstance()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132) **cast_expression** `(byte*) pNmc`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L132–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132-L135) **call_expression** `CMinLzo::GetInstance().lzoDeCompress((byte*) pNmc+sizeof(NET_COMPRESS), pNmc->nmg.dwSize-sizeof(NET_COMPRESS), m_pDecompressBuffer, nDeCompressSize)`
- [L132–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132-L135) **init_declarator** `nResult = CMinLzo::GetInstance().lzoDeCompress((byte*) pNmc+sizeof(NET_COMPRESS), pNmc->nmg.dwSize-sizeof(NET_COMPRESS), m_pDecompressBuffer, nDeCompressSize)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L133) **binary_expression** `pNmc->nmg.dwSize-sizeof(NET_COMPRESS)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L133) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L137) **binary_expression** `nResult == CMinLzo::MINLZO_SUCCESS`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L137) **if_statement** `if (nResult == CMinLzo::MINLZO_SUCCESS)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L140) **binary_expression** `m_nRcvSize - nCompressSize`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L140) **init_declarator** `nMoveSize = m_nRcvSize - nCompressSize`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L141) **binary_expression** `m_pRcvBuffer+nCompressSize`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L141) **binary_expression** `m_pRcvBuffer+nDeCompressSize`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L141) **call_expression** `::MoveMemory(m_pRcvBuffer+nDeCompressSize, m_pRcvBuffer+nCompressSize, nMoveSize)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L142) **call_expression** `::CopyMemory(m_pRcvBuffer, m_pDecompressBuffer, nDeCompressSize)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L143) **assignment_expression** `m_nRcvSize = nDeCompressSize + nMoveSize`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L143) **binary_expression** `nDeCompressSize + nMoveSize`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L149) **binary_expression** `m_nRcvSize-nCompressSize`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L149) **init_declarator** `nMoveSize = m_nRcvSize-nCompressSize`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L152) **binary_expression** `nMoveSize < 0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L152) **if_statement** `if ( nMoveSize < 0 )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L154) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L155) **return_statement** `return NULL;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L158) **binary_expression** `m_pRcvBuffer+nCompressSize`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L158) **call_expression** `::MoveMemory(m_pRcvBuffer, m_pRcvBuffer+nCompressSize, nMoveSize)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L159) **assignment_expression** `m_nRcvSize = nMoveSize`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L160) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L161) **return_statement** `return NULL;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L167) **binary_expression** `m_nRcvSize - (int) sizeof(NET_COMPRESS)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L167) **cast_expression** `(int) sizeof(NET_COMPRESS)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L167) **init_declarator** `nMoveSize = m_nRcvSize - (int) sizeof(NET_COMPRESS)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L167) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L170) **binary_expression** `nMoveSize < 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L170) **if_statement** `if ( nMoveSize < 0 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L172) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L173) **return_statement** `return NULL;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L176) **binary_expression** `m_pRcvBuffer+sizeof(NET_COMPRESS)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L176) **call_expression** `::MoveMemory(m_pRcvBuffer, m_pRcvBuffer+sizeof(NET_COMPRESS), nMoveSize)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L176) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L177) **assignment_expression** `m_nRcvSize = nMoveSize`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L181) **call_expression** `getOneMsg(bClient)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L181) **init_declarator** `* pOneMsg = getOneMsg(bClient)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L182) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L183) **return_statement** `return pOneMsg;`

### CRcvMsgBuffer::SetGarbageNum — [L186–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L186-L211)

`int CRcvMsgBuffer::SetGarbageNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L188) **call_expression** `ZeroMemory( m_szRecvGarbageMsg, 12 )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L189) **init_declarator** `dwHeaderSize = sizeof(NET_MSG_GENERIC)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L189) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L192) **assignment_expression** `i = 0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L192) **binary_expression** `i < 5`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L192) **for_statement** `for( i = 0; i < 5; i++ )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L192) **update_expression** `i++`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L194) **binary_expression** `m_pRcvBuffer[dwHeaderSize] == GARBAGE_DATA[i][0]`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L194) **if_statement** `if( m_pRcvBuffer[dwHeaderSize] == GARBAGE_DATA[i][0] )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L197) **call_expression** `ZeroMemory( szTempChar, 12 )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L198) **call_expression** `strlen(GARBAGE_DATA[i])`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L198) **call_expression** `strncpy( szTempChar, (char *)&m_pRcvBuffer[dwHeaderSize], strlen(GARBAGE_DATA[i]) )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L198) **cast_expression** `(char *)&m_pRcvBuffer[dwHeaderSize]`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L199) **binary_expression** `strcmp( GARBAGE_DATA[i], szTempChar ) == 0`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L199) **call_expression** `strcmp( GARBAGE_DATA[i], szTempChar )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L199) **if_statement** `if( strcmp( GARBAGE_DATA[i], szTempChar ) == 0 )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L200) **break_statement** `break;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L204) **binary_expression** `i != 5`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L204) **if_statement** `if( i != 5 )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L206) **call_expression** `strcpy( m_szRecvGarbageMsg, GARBAGE_DATA[i] )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L207) **call_expression** `strlen(m_szRecvGarbageMsg)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L207) **return_statement** `return strlen(m_szRecvGarbageMsg);`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L210) **return_statement** `return -1;`

### CRcvMsgBuffer::getOneMsg — [L213–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L213-L268)

`void* CRcvMsgBuffer::getOneMsg(bool bClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L215) **cast_expression** `(NET_MSG_GENERIC*) m_pRcvBuffer`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L215) **init_declarator** `* pNmg = (NET_MSG_GENERIC*) m_pRcvBuffer`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L218) **binary_expression** `m_nRcvSize < pNmg->dwSize`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L218) **binary_expression** `m_nRcvSize < sizeof(NET_MSG_GENERIC)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L218) **binary_expression** `m_nRcvSize < sizeof(NET_MSG_GENERIC) \|\| m_nRcvSize < pNmg->dwSize`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L218) **if_statement** `if ( m_nRcvSize < sizeof(NET_MSG_GENERIC) \|\| m_nRcvSize < pNmg->dwSize )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L218) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L219) **return_statement** `return NULL;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L221) **init_declarator** `nOneMsgSize = pNmg->dwSize`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L224) **binary_expression** `nOneMsgSize < sizeof(NET_MSG_GENERIC)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L224) **binary_expression** `nOneMsgSize > NET_DATA_BUFSIZE`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L224) **binary_expression** `nOneMsgSize > NET_DATA_BUFSIZE \|\| nOneMsgSize < sizeof(NET_MSG_GENERIC)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L224) **if_statement** `if ( nOneMsgSize > NET_DATA_BUFSIZE \|\| nOneMsgSize < sizeof(NET_MSG_GENERIC))`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L224) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L225) **return_statement** `return NULL;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L227) **init_declarator** `nGarbageLen = 0`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L230) **if_statement** `if( bClient )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L233) **assignment_expression** `nGarbageLen = SetGarbageNum()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L233) **call_expression** `SetGarbageNum()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L234) **binary_expression** `nGarbageLen != -1`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L234) **if_statement** `if( nGarbageLen != -1 )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L236) **init_declarator** `dwHeaderSize = sizeof(NET_MSG_GENERIC)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L236) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L237) **binary_expression** `nOneMsgSize-dwHeaderSize`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L237) **init_declarator** `dwBodySize = nOneMsgSize-dwHeaderSize`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L239) **init_declarator** `* pNmg2 = new NET_MSG_GENERIC`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L239) **new_expression** `new NET_MSG_GENERIC`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L240) **call_expression** `memcpy( pNmg2, m_pRcvBuffer, dwHeaderSize )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L241) **assignment_expression** `pNmg2->dwSize -= nGarbageLen`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L243) **call_expression** `memcpy( m_pOneMsg, pNmg2, dwHeaderSize )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L244) **binary_expression** `dwBodySize+1`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L244) **binary_expression** `dwHeaderSize+nGarbageLen`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L244) **call_expression** `memcpy( &m_pOneMsg[dwHeaderSize], &m_pRcvBuffer[dwHeaderSize+nGarbageLen], dwBodySize+1 )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L245) **call_expression** `SAFE_DELETE( pNmg2 )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L249) **call_expression** `::CopyMemory(m_pOneMsg, m_pRcvBuffer, nOneMsgSize)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L253) **binary_expression** `m_nRcvSize-nOneMsgSize`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L253) **init_declarator** `nMoveSize = m_nRcvSize-nOneMsgSize`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L254) **binary_expression** `nMoveSize > 0`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L254) **if_statement** `if (nMoveSize > 0)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L256) **binary_expression** `m_pRcvBuffer+nOneMsgSize`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L256) **call_expression** `::MoveMemory(m_pRcvBuffer, m_pRcvBuffer+nOneMsgSize, nMoveSize)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L261) **assignment_expression** `nMoveSize = 0`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L264) **assignment_expression** `m_nRcvSize = nMoveSize`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L265) **binary_expression** `bClient && nGarbageLen == -1`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L265) **binary_expression** `nGarbageLen == -1`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L265) **if_statement** `if( bClient && nGarbageLen == -1 )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L265) **return_statement** `return NULL;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L267) **return_statement** `return m_pOneMsg;`

### CRcvMsgBuffer::resetPosition — [L270–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L270-L273)

`void CRcvMsgBuffer::resetPosition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L272) **assignment_expression** `m_nRcvSize = 0`

### CRcvMsgBuffer::getRcvSize — [L275–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L275-L278)

`int CRcvMsgBuffer::getRcvSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L277) **return_statement** `return m_nRcvSize;`

### CRcvMsgBuffer::reset — [L280–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L280-L286)

`void CRcvMsgBuffer::reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L282) **assignment_expression** `m_nRcvSize = 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L283) **call_expression** `::SecureZeroMemory(m_pRcvBuffer, NET_DATA_CLIENT_MSG_BUFSIZE)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L284) **call_expression** `::SecureZeroMemory(m_pOneMsg, NET_DATA_BUFSIZE)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L285) **call_expression** `::SecureZeroMemory(m_pDecompressBuffer, NET_DATA_BUFSIZE)`

## Global, member initializer and inline expression evidence
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L10-L11) **init_declarator** `* GARBAGE_DATA[] = { "<string>", "<string>", "<string>", "<string>", "<string>"/*, "<string>", "<string>", "<string>", "<string>", "<string>" */}`

## Call-name cross-reference candidates
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L142), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L249)
- [`DeleteCriticalSection`](../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L34)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L51), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L89)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132)
- [`InitializeCriticalSection`](../../symbols/a6.md#sym-a6e6dca0c3cf7cefd1bc2d438c51763c7bb09902): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L25)
- [`LeaveCriticalSection`](../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L54), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L99), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L108), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L154), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L160), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L172), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L182)
- [`MoveMemory`](../../symbols/70.md#sym-7075bd549f333e69f3cd7cdcc4ae53fdae690fc9): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L141), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L158), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L176), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L256)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L245)
- [`SAFE_DELETE_ARRAY`](../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L30), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L31), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L32)
- [`SecureZeroMemory`](../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L283), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L284), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L285)
- [`SetGarbageNum`](../../symbols/68.md#sym-684c8b2a6c86a56f9fc4e1b9d874f18946d23f82): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L233)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L188), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L197)
- [`getOneMsg`](../../symbols/23.md#sym-23a5a8dac2309552986fbbfd29137564a30ef1e5): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L181)
- [`lzoDeCompress`](../../symbols/33.md#sym-331ad88b4f8914c70624c7bba602b5b1e059794b): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L132)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L52), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L240), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L243), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L244)
- [`resetPosition`](../../symbols/af.md#sym-af3963e4431cf0eb86c925477804a86137f52e07): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L107)
- [`strcmp`](../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L199)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L206)
- [`strlen`](../../symbols/6c.md#sym-6c19df52f4536474beeb594b4c186a34750bfbba): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L198), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L207)
- [`strncpy`](../../symbols/97.md#sym-97769ab411139b6b8a2dec456364fa5186a4a091): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L198)

## Lexical fallback (review macro or parser coverage)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L42) `int CRcvMsgBuffer::addRcvMsg(void* pMsg, int nSize)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L49) `else`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L87) `void* CRcvMsgBuffer::getMsg(bool bClient)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L145) `else`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L164) `else`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L213) `void* CRcvMsgBuffer::getOneMsg(bool bClient)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L247) `}else{`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.cpp#L258) `else`
