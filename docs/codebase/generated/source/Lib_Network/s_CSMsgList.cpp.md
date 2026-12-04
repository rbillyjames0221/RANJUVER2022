# RanSource/Lib_Network/s_CSMsgList.cpp

Source: [RanSource/Lib_Network/s_CSMsgList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp)

- Encoding: `cp949`; lines: 241
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L2) `s_CSMsgList.h` — relative-exact: [RanSource/Lib_Network/s_CSMsgList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L3) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L7) `#endif`

## Function list
- [L9–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L9-L21) `CSMsgList::CSMsgList(int nStartSize) : m_pHead(NULL) , m_pTail(NULL) , m_pCurrent(NULL) , m_pRead(NULL) , m_nSize(0)` → [`CSMsgList`](../../symbols/37.md#sym-374b9c927623a5dbc59c5b4fce7eca4f77de946a)
- [L23–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L23-L32) `CSMsgList::~CSMsgList()` → [`~CSMsgList`](../../symbols/b7.md#sym-b7d980cf27418be8975f6d10571ef10e6afb7e46)
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L35-L38) `MSG_LIST* CSMsgList::GetHead()` → [`GetHead`](../../symbols/5e.md#sym-5e62b5749aac66287752761668371705dc7de953)
- [L40–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L40-L43) `MSG_LIST* CSMsgList::GetTail()` → [`GetTail`](../../symbols/04.md#sym-04c68268a522fd5e73e70eea6683ddda3406695f)
- [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L45-L48) `MSG_LIST* CSMsgList::GetCurrent()` → [`GetCurrent`](../../symbols/63.md#sym-636b53e4078a2c20a3ac4db47dfc5c6ad41bb854)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L50-L53) `MSG_LIST* CSMsgList::GetRead()` → [`GetRead`](../../symbols/3a.md#sym-3a5f25e25f26614e20d13d4a66007881c9a210ac)
- [L56–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L56-L60) `MSG_LIST* CSMsgList::GetNext(MSG_LIST* pElement)` → [`GetNext`](../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88)
- [L63–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L63-L90) `MSG_LIST* CSMsgList::AddTail()` → [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558)
- [L93–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L93-L120) `void CSMsgList::RemoveHead(void)` → [`RemoveHead`](../../symbols/0a.md#sym-0aff1942597ceb2f909c88d8a63a194a150160d4)
- [L122–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L122-L143) `void CSMsgList::AddMsg(DWORD dwClient, void* pBuffer, int nSize)` → [`AddMsg`](../../symbols/15.md#sym-15015c499cfa18c8d406423750f7f16654d7ed96)
- [L146–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L146-L160) `MSG_LIST* CSMsgList::GetMsg(void)` → [`GetMsg`](../../symbols/04.md#sym-04c08d13fce4f7d7632088f0b5f4ba703cbd798e)
- [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L163-L166) `INT CSMsgList::GetCount()` → [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L169–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L169-L172) `bool CSMsgList::IsEmpty()` → [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L175–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L175-L179) `void CSMsgList::Reset()` → [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L185–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L185-L193) `CSMsgManager::CSMsgManager(int nAmount) : m_pMsgFront(NULL), m_pMsgBack(NULL)` → [`CSMsgManager`](../../symbols/15.md#sym-154535157a2ea2adf91fb95582d9d5ae3ae29510)
- [L195–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L195-L199) `CSMsgManager::~CSMsgManager()` → [`~CSMsgManager`](../../symbols/0b.md#sym-0bf70b38f19714494e78209c1b8513b45119ee04)
- [L202–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L202-L211) `void CSMsgManager::MsgQueueFlip()` → [`MsgQueueFlip`](../../symbols/90.md#sym-908b52e7cdfa3354753184aa99dc50804daf6413)
- [L215–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L215-L229) `void CSMsgManager::MsgQueueInsert(int nClient, void* pMsg, int nSize)` → [`MsgQueueInsert`](../../symbols/47.md#sym-477bcf41322f69d8447fb85f524d560adf74b50b)
- [L232–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L232-L241) `MSG_LIST* CSMsgManager::GetMsg()` → [`GetMsg`](../../symbols/04.md#sym-04c08d13fce4f7d7632088f0b5f4ba703cbd798e)

### CSMsgList::CSMsgList — [L9–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L9-L21)

`CSMsgList::CSMsgList(int nStartSize) : m_pHead(NULL) , m_pTail(NULL) , m_pCurrent(NULL) , m_pRead(NULL) , m_nSize(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L16) **init_declarator** `i=0`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L17) **assignment_expression** `i=0`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L17) **binary_expression** `i<nStartSize`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L17) **for_statement** `for (i=0; i<nStartSize; ++i)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L17) **update_expression** `++i`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L19) **call_expression** `AddTail()`

### CSMsgList::~CSMsgList — [L23–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L23-L32)

`CSMsgList::~CSMsgList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L25) **init_declarator** `i=0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L26) **init_declarator** `nSize = m_nSize`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L28) **assignment_expression** `i=0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L28) **binary_expression** `i<nSize`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L28) **for_statement** `for (i=0; i<nSize; ++i)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L28) **update_expression** `++i`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L30) **call_expression** `RemoveHead()`

### CSMsgList::GetHead — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L35-L38)

`MSG_LIST* CSMsgList::GetHead()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L37) **return_statement** `return m_pHead;`

### CSMsgList::GetTail — [L40–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L40-L43)

`MSG_LIST* CSMsgList::GetTail()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L42) **return_statement** `return m_pTail;`

### CSMsgList::GetCurrent — [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L45-L48)

`MSG_LIST* CSMsgList::GetCurrent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L47) **return_statement** `return m_pCurrent;`

### CSMsgList::GetRead — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L50-L53)

`MSG_LIST* CSMsgList::GetRead()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L52) **return_statement** `return m_pRead;`

### CSMsgList::GetNext — [L56–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L56-L60)

`MSG_LIST* CSMsgList::GetNext(MSG_LIST* pElement)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L58) **binary_expression** `pElement != NULL`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L58) **if_statement** `if (pElement != NULL)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L58) **return_statement** `return pElement->next;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L59) **return_statement** `return NULL;`

### CSMsgList::AddTail — [L63–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L63-L90)

`MSG_LIST* CSMsgList::AddTail()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L65) **init_declarator** `* pNewElement = NULL`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L67) **call_expression** `GetProcessHeap()`
- [L67–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L67-L69) **assignment_expression** `pNewElement = (MSG_LIST*) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(MSG_LIST))`
- [L67–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L67-L69) **call_expression** `HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(MSG_LIST))`
- [L67–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L67-L69) **cast_expression** `(MSG_LIST*) HeapAlloc(GetProcessHeap(), HEAP_ZERO_MEMORY, sizeof(MSG_LIST))`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L69) **sizeof_expression** `sizeof(MSG_LIST)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L71) **binary_expression** `pNewElement == NULL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L71) **if_statement** `if (pNewElement == NULL)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L71) **return_statement** `return NULL;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L74) **binary_expression** `m_nSize == 0`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L74) **if_statement** `if (m_nSize == 0)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L76) **assignment_expression** `pNewElement->next = NULL`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L77) **assignment_expression** `m_pHead = pNewElement`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L78) **assignment_expression** `m_pTail = pNewElement`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L79) **assignment_expression** `m_pCurrent = m_pHead`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L80) **assignment_expression** `m_pRead = m_pHead`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L84) **assignment_expression** `pNewElement->next = NULL`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L85) **assignment_expression** `m_pTail->next = pNewElement`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L86) **assignment_expression** `m_pTail = pNewElement`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L88) **update_expression** `m_nSize++`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L89) **return_statement** `return m_pTail;`

### CSMsgList::RemoveHead — [L93–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L93-L120)

`void CSMsgList::RemoveHead(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L95) **init_declarator** `* pTemp = NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L98) **binary_expression** `m_pHead == NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L98) **if_statement** `if ( m_pHead == NULL )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L98) **return_statement** `return;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L100) **call_expression** `LockOn()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L101) **assignment_expression** `pTemp = m_pHead->next`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L104) **assignment_expression** `m_pCurrent = pTemp`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L104) **binary_expression** `m_pCurrent == m_pHead`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L104) **if_statement** `if ( m_pCurrent == m_pHead )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L105) **assignment_expression** `m_pCurrent = NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L107) **call_expression** `GetProcessHeap()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L107) **call_expression** `HeapFree(GetProcessHeap(), 0, m_pHead)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L109) **binary_expression** `pTemp == NULL`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L109) **if_statement** `if ( pTemp == NULL )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L111) **assignment_expression** `m_pHead = NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L112) **assignment_expression** `m_pTail = NULL`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L116) **assignment_expression** `m_pHead = pTemp`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L118) **update_expression** `m_nSize--`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L119) **call_expression** `LockOff()`

### CSMsgList::AddMsg — [L122–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L122-L143)

`void CSMsgList::AddMsg(DWORD dwClient, void* pBuffer, int nSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L124) **binary_expression** `pBuffer == NULL`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L124) **if_statement** `if (pBuffer == NULL)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L124) **return_statement** `return;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L126) **binary_expression** `m_pCurrent == NULL`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L126) **if_statement** `if (m_pCurrent == NULL)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L127) **assignment_expression** `m_pCurrent = AddTail()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L127) **call_expression** `AddTail()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L129) **binary_expression** `m_pCurrent == NULL`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L129) **if_statement** `if (m_pCurrent == NULL)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L130) **return_statement** `return;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L133) **binary_expression** `nSize<0`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L133) **if_statement** `if(nSize<0 )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L134) **call_expression** `CConsoleMessage::GetInstance()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L134) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nSize )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L134) **call_expression** `_T("<string>")`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L137) **assignment_expression** `m_pCurrent->dwClient = dwClient`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L140) **call_expression** `::CopyMemory(m_pCurrent->Buffer, pBuffer, nSize)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L141) **assignment_expression** `m_pCurrent = m_pCurrent->next`

### CSMsgList::GetMsg — [L146–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L146-L160)

`MSG_LIST* CSMsgList::GetMsg(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L148) **init_declarator** `* pTemp = NULL`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L150) **binary_expression** `m_pRead == NULL`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L150) **binary_expression** `m_pRead == m_pCurrent`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L150) **binary_expression** `m_pRead == m_pCurrent \|\| m_pRead == NULL`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L150) **if_statement** `if (m_pRead == m_pCurrent \|\| m_pRead == NULL)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L152) **return_statement** `return NULL;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L156) **assignment_expression** `pTemp = m_pRead`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L157) **assignment_expression** `m_pRead = m_pRead->next`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L158) **return_statement** `return pTemp;`

### CSMsgList::GetCount — [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L163-L166)

`INT CSMsgList::GetCount()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L165) **return_statement** `return m_nSize;`

### CSMsgList::IsEmpty — [L169–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L169-L172)

`bool CSMsgList::IsEmpty()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L171) **binary_expression** `m_nSize == 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L171) **conditional_expression** `m_nSize == 0 ? 1 : 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L171) **return_statement** `return m_nSize == 0 ? 1 : 0;`

### CSMsgList::Reset — [L175–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L175-L179)

`void CSMsgList::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L177) **assignment_expression** `m_pCurrent = m_pHead`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L178) **assignment_expression** `m_pRead = m_pHead`

### CSMsgManager::CSMsgManager — [L185–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L185-L193)

`CSMsgManager::CSMsgManager(int nAmount) : m_pMsgFront(NULL), m_pMsgBack(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L191) **assignment_expression** `m_pMsgFront = new CSMsgList(nAmount)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L191) **new_expression** `new CSMsgList(nAmount)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L192) **assignment_expression** `m_pMsgBack = new CSMsgList(nAmount)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L192) **new_expression** `new CSMsgList(nAmount)`

### CSMsgManager::~CSMsgManager — [L195–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L195-L199)

`CSMsgManager::~CSMsgManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L197) **call_expression** `SAFE_DELETE(m_pMsgFront)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L198) **call_expression** `SAFE_DELETE(m_pMsgBack)`

### CSMsgManager::MsgQueueFlip — [L202–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L202-L211)

`void CSMsgManager::MsgQueueFlip()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L204) **call_expression** `LockOn()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L205) **init_declarator** `* pTemp = NULL`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L206) **assignment_expression** `pTemp = m_pMsgFront`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L207) **assignment_expression** `m_pMsgFront = m_pMsgBack`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L208) **assignment_expression** `m_pMsgBack = pTemp`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L209) **call_expression** `m_pMsgFront->Reset()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L210) **call_expression** `LockOff()`

### CSMsgManager::MsgQueueInsert — [L215–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L215-L229)

`void CSMsgManager::MsgQueueInsert(int nClient, void* pMsg, int nSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L217) **binary_expression** `pMsg == NULL`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L217) **if_statement** `if (pMsg == NULL)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L219) **call_expression** `CConsoleMessage::GetInstance()`
- [L219–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L219-L220) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L220) **call_expression** `_T("<string>")`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L221) **return_statement** `return;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L225) **call_expression** `LockOn()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L226) **call_expression** `m_pMsgFront->AddMsg(nClient, pMsg, nSize)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L227) **call_expression** `LockOff()`

### CSMsgManager::GetMsg — [L232–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L232-L241)

`MSG_LIST* CSMsgManager::GetMsg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L240) **call_expression** `m_pMsgBack->GetMsg()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L240) **return_statement** `return m_pMsgBack->GetMsg();`

## Call-name cross-reference candidates
- [`AddMsg`](../../symbols/15.md#sym-15015c499cfa18c8d406423750f7f16654d7ed96): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L226)
- [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L19), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L127)
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L140)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L134), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L219)
- [`GetMsg`](../../symbols/04.md#sym-04c08d13fce4f7d7632088f0b5f4ba703cbd798e): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L240)
- [`GetProcessHeap`](../../symbols/50.md#sym-50308d73ab38d64149141f1b57cbf1302204e8e8): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L67), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L107)
- [`HeapAlloc`](../../symbols/ce.md#sym-ce156f6ccd786294c7907593cfec65544c801753): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L67)
- [`HeapFree`](../../symbols/8a.md#sym-8ab43f3d377ae70ff4d1cc8918e71588bd66197e): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L107)
- [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L119), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L210), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L227)
- [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L100), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L204), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L225)
- [`RemoveHead`](../../symbols/0a.md#sym-0aff1942597ceb2f909c88d8a63a194a150160d4): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L30)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L209)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L197), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L198)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L134), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L219)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L134), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L220)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L35) `MSG_LIST* CSMsgList::GetHead()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L40) `MSG_LIST* CSMsgList::GetTail()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L45) `MSG_LIST* CSMsgList::GetCurrent()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L50) `MSG_LIST* CSMsgList::GetRead()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L56) `MSG_LIST* CSMsgList::GetNext(MSG_LIST* pElement)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L63) `MSG_LIST* CSMsgList::AddTail()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L82) `else`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L114) `else`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L122) `void CSMsgList::AddMsg(DWORD dwClient, void* pBuffer, int nSize)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L132) `else {`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L146) `MSG_LIST* CSMsgList::GetMsg(void)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L154) `else`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L215) `void CSMsgManager::MsgQueueInsert(int nClient, void* pMsg, int nSize)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L223) `else`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSMsgList.cpp#L232) `MSG_LIST* CSMsgManager::GetMsg()`
