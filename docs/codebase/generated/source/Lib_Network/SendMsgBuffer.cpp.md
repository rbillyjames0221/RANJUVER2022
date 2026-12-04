# RanSource/Lib_Network/SendMsgBuffer.cpp

Source: [RanSource/Lib_Network/SendMsgBuffer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp)

- Encoding: `cp949`; lines: 174
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L2) `s_NetGlobal.h` — relative-exact: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L3) `SendMsgBuffer.h` — relative-exact: [RanSource/Lib_Network/SendMsgBuffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L7) `#endif`

## Function list
- [L9–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L9-L20) `CSendMsgBuffer::CSendMsgBuffer(/* CMinLzo* pMinLzo */) : m_dwPos(0) , m_pBuffer(NULL) , m_pSendBuffer(NULL) , m_usCount(0) // m_pMinLzo(pMinLzo)` → [`CSendMsgBuffer`](../../symbols/0b.md#sym-0b6db060ee30381d1c4b980073fe671bd9976f40)
- [L22–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L22-L37) `CSendMsgBuffer::~CSendMsgBuffer(void)` → [`~CSendMsgBuffer`](../../symbols/55.md#sym-55d7553e4fee07fae15b3bc25e029a0305aade8a)
- [L66–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L66-L114) `int CSendMsgBuffer::addMsg(void* pMsg, DWORD dwSize)` → [`addMsg`](../../symbols/35.md#sym-352a63286b9a5a03934d004f54cfd1de96cea6c2)
- [L116–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L116-L174) `int CSendMsgBuffer::getSendSize()` → [`getSendSize`](../../symbols/1e.md#sym-1e11d0bef3a0fd805e820b3b9beed88f5e2354d5)

### CSendMsgBuffer::CSendMsgBuffer — [L9–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L9-L20)

`CSendMsgBuffer::CSendMsgBuffer(/* CMinLzo* pMinLzo */) : m_dwPos(0) , m_pBuffer(NULL) , m_pSendBuffer(NULL) , m_usCount(0) // m_pMinLzo(pMinLzo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L16) **call_expression** `::InitializeCriticalSection(&m_CriticalSection)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L18) **assignment_expression** `m_pBuffer = new BYTE[CSendMsgBuffer::BUFFER_SIZE]`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L18) **new_expression** `new BYTE[CSendMsgBuffer::BUFFER_SIZE]`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L19) **assignment_expression** `m_pSendBuffer = new BYTE[CSendMsgBuffer::BUFFER_SIZE]`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L19) **new_expression** `new BYTE[CSendMsgBuffer::BUFFER_SIZE]`

### CSendMsgBuffer::~CSendMsgBuffer — [L22–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L22-L37)

`CSendMsgBuffer::~CSendMsgBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L24) **binary_expression** `m_pBuffer != NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L24) **if_statement** `if (m_pBuffer != NULL)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L26) **delete_expression** `delete [] m_pBuffer`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L27) **assignment_expression** `m_pBuffer = NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L30) **binary_expression** `m_pSendBuffer != NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L30) **if_statement** `if (m_pSendBuffer != NULL)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L32) **delete_expression** `delete [] m_pSendBuffer`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L33) **assignment_expression** `m_pSendBuffer = NULL`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L36) **call_expression** `::DeleteCriticalSection(&m_CriticalSection)`

### CSendMsgBuffer::addMsg — [L66–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L66-L114)

`int CSendMsgBuffer::addMsg(void* pMsg, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L68) **binary_expression** `dwSize > CSendMsgBuffer::MAX_PACKET_SIZE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L68) **binary_expression** `pMsg == NULL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L68) **binary_expression** `pMsg == NULL \|\| dwSize > CSendMsgBuffer::MAX_PACKET_SIZE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L68) **if_statement** `if (pMsg == NULL \|\| dwSize > CSendMsgBuffer::MAX_PACKET_SIZE)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L71) **return_statement** `return CSendMsgBuffer::BUFFER_ERROR;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L74) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L77) **binary_expression** `m_dwPos + dwSize`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L77) **init_declarator** `dwTotal = m_dwPos + dwSize`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L80) **binary_expression** `dwTotal < CSendMsgBuffer::COMPRESS_PACKET_SIZE`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L80) **if_statement** `if (dwTotal < CSendMsgBuffer::COMPRESS_PACKET_SIZE)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L85) **binary_expression** `m_pBuffer+m_dwPos`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L85) **call_expression** `memcpy(m_pBuffer+m_dwPos, pMsg, dwSize)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L86) **assignment_expression** `m_dwPos += dwSize`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L87) **update_expression** `m_usCount++`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L88) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L89) **return_statement** `return CSendMsgBuffer::BUFFER_ADDED;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L93) **binary_expression** `m_dwPos == 0`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L93) **if_statement** `if (m_dwPos == 0)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L99) **call_expression** `memcpy(m_pBuffer, pMsg, dwSize)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L100) **assignment_expression** `m_dwPos = dwSize`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L101) **update_expression** `m_usCount++`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L102) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L103) **return_statement** `return CSendMsgBuffer::BUFFER_SEND;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L110) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L111) **return_statement** `return CSendMsgBuffer::BUFFER_SEND_ADD;`

### CSendMsgBuffer::getSendSize — [L116–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L116-L174)

`int CSendMsgBuffer::getSendSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L119) **binary_expression** `m_dwPos == 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L119) **if_statement** `if (m_dwPos == 0)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L121) **return_statement** `return 0;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L124) **call_expression** `::EnterCriticalSection(&m_CriticalSection)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L126) **init_declarator** `nOutLength = 0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L127) **init_declarator** `nCompressResult = 0`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L128) **init_declarator** `* pNmc = NULL`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L129) **init_declarator** `dwSendSize = 0`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L138) **call_expression** `CMinLzo::GetInstance()`
- [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L138-L141) **assignment_expression** `nCompressResult = CMinLzo::GetInstance().lzoCompress(m_pBuffer, m_dwPos, m_pSendBuffer+sizeof(NET_COMPRESS), nOutLength)`
- [L138–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L138-L141) **call_expression** `CMinLzo::GetInstance().lzoCompress(m_pBuffer, m_dwPos, m_pSendBuffer+sizeof(NET_COMPRESS), nOutLength)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L140) **binary_expression** `m_pSendBuffer+sizeof(NET_COMPRESS)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L140) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L142) **binary_expression** `nCompressResult == CMinLzo::MINLZO_SUCCESS`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L142) **if_statement** `if (nCompressResult == CMinLzo::MINLZO_SUCCESS)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L145) **assignment_expression** `pNmc = (NET_COMPRESS*) m_pSendBuffer`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L145) **cast_expression** `(NET_COMPRESS*) m_pSendBuffer`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L146) **assignment_expression** `pNmc->nmg.nType = NET_MSG_COMPRESS`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L148) **assignment_expression** `dwSendSize = sizeof(NET_COMPRESS) + nOutLength`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L148) **binary_expression** `sizeof(NET_COMPRESS) + nOutLength`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L148) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L149) **assignment_expression** `pNmc->nmg.dwSize = dwSendSize`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L150) **assignment_expression** `pNmc->bCompress = true`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L156) **binary_expression** `m_pSendBuffer+sizeof(NET_COMPRESS)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L156) **call_expression** `memcpy(m_pSendBuffer+sizeof(NET_COMPRESS), m_pBuffer, m_dwPos)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L156) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L158) **assignment_expression** `pNmc = (NET_COMPRESS*) m_pSendBuffer`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L158) **cast_expression** `(NET_COMPRESS*) m_pSendBuffer`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L159) **assignment_expression** `pNmc->nmg.nType = NET_MSG_COMPRESS`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L161) **assignment_expression** `dwSendSize = sizeof(NET_COMPRESS) + m_dwPos`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L161) **binary_expression** `sizeof(NET_COMPRESS) + m_dwPos`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L161) **sizeof_expression** `sizeof(NET_COMPRESS)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L162) **assignment_expression** `pNmc->nmg.dwSize = dwSendSize`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L163) **assignment_expression** `pNmc->bCompress = false`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L168) **assignment_expression** `m_dwPos = 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L169) **assignment_expression** `m_usCount = 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L171) **call_expression** `::LeaveCriticalSection(&m_CriticalSection)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L173) **cast_expression** `(int) dwSendSize`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L173) **return_statement** `return (int) dwSendSize;`

## Call-name cross-reference candidates
- [`DeleteCriticalSection`](../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L36)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L74), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L124)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L138)
- [`InitializeCriticalSection`](../../symbols/a6.md#sym-a6e6dca0c3cf7cefd1bc2d438c51763c7bb09902): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L16)
- [`LeaveCriticalSection`](../../symbols/26.md#sym-262a4d36379fa349b233efe075332b0a78a9ed05): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L88), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L102), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L110), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L171)
- [`lzoCompress`](../../symbols/3e.md#sym-3e8536dcbf74572cd90b93146f60da02f34ab667): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L138)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L85), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L99), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L156)

## Lexical fallback (review macro or parser coverage)
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L66) `int CSendMsgBuffer::addMsg(void* pMsg, DWORD dwSize)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L91) `else`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L105) `else`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.cpp#L152) `else`
