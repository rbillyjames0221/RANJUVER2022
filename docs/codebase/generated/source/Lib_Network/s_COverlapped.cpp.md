# RanSource/Lib_Network/s_COverlapped.cpp

Source: [RanSource/Lib_Network/s_COverlapped.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp)

- Encoding: `utf-8-sig`; lines: 71
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L2) `s_COverlapped.h` — relative-exact: [RanSource/Lib_Network/s_COverlapped.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L3) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L7) `#endif`

## Function list
- [L9–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L9-L16) `COverlapped::COverlapped(int nStartSize)` → [`COverlapped`](../../symbols/e0.md#sym-e09d6a1a8e220c5416c51291f14e483373971653)
- [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L18-L21) `COverlapped::~COverlapped()` → [`~COverlapped`](../../symbols/9d.md#sym-9d39ab75a65adb5919d0031192bb0bdd91e382b3)
- [L23–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L23-L50) `LPPER_IO_OPERATION_DATA COverlapped::GetFreeOverIO(int nType)` → [`GetFreeOverIO`](../../symbols/c4.md#sym-c4bb8c0befc3bdb8388ca4d9a217faf08b2020c0)
- [L52–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L52-L61) `void COverlapped::Release(LPPER_IO_OPERATION_DATA pElement)` → [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87)
- [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L63-L66) `int COverlapped::GetUseCount(void)` → [`GetUseCount`](../../symbols/22.md#sym-22d1a3cf5c0f4dbc8cfb48df0b36ad899e5e64f7)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L68-L71) `int COverlapped::GetUnUseCount(void)` → [`GetUnUseCount`](../../symbols/f9.md#sym-f9df4aee10907ec6f8cfb4ad69820f90b09b33eb)

### COverlapped::COverlapped — [L9–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L9-L16)

`COverlapped::COverlapped(int nStartSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L11) **init_declarator** `i = 0`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L12) **assignment_expression** `i=0`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L12) **binary_expression** `i<nStartSize`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L12) **for_statement** `for (i=0; i<nStartSize; ++i)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L12) **update_expression** `++i`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L14) **call_expression** `m_UnUse.AddTail()`

### COverlapped::~COverlapped — [L18–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L18-L21)

`COverlapped::~COverlapped()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### COverlapped::GetFreeOverIO — [L23–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L23-L50)

`LPPER_IO_OPERATION_DATA COverlapped::GetFreeOverIO(int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L25) **init_declarator** `pTemp = NULL`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L26) **init_declarator** `nSize = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L27) **init_declarator** `i = 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L29) **call_expression** `LockOn()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L31) **assignment_expression** `pTemp = (LPPER_IO_OPERATION_DATA) m_UnUse.Get()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L31) **call_expression** `m_UnUse.Get()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L31) **cast_expression** `(LPPER_IO_OPERATION_DATA) m_UnUse.Get()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L33) **binary_expression** `pTemp == NULL`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L33) **if_statement** `if (pTemp == NULL)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L35) **call_expression** `LockOff()`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L36) **return_statement** `return NULL;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L42) **assignment_expression** `pTemp->OperationType = nType`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L43) **assignment_expression** `pTemp->dwRcvBytes = 0`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L44) **assignment_expression** `pTemp->dwSndBytes = 0`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L45) **assignment_expression** `pTemp->dwTotalBytes = 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L46) **call_expression** `m_Use.AddTail((MEM_POOLER::NODE<PER_IO_OPERATION_DATA>*) pTemp)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L46) **cast_expression** `(MEM_POOLER::NODE<PER_IO_OPERATION_DATA>*) pTemp`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L47) **call_expression** `LockOff()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L48) **return_statement** `return pTemp;`

### COverlapped::Release — [L52–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L52-L61)

`void COverlapped::Release(LPPER_IO_OPERATION_DATA pElement)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L54) **call_expression** `LockOn()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L55) **if_statement** `if (pElement)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L57) **call_expression** `m_Use.Release ((MEM_POOLER::NODE<PER_IO_OPERATION_DATA>*) pElement)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L57) **cast_expression** `(MEM_POOLER::NODE<PER_IO_OPERATION_DATA>*) pElement`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L58) **call_expression** `m_UnUse.AddTail((MEM_POOLER::NODE<PER_IO_OPERATION_DATA>*) pElement)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L58) **cast_expression** `(MEM_POOLER::NODE<PER_IO_OPERATION_DATA>*) pElement`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L60) **call_expression** `LockOff()`

### COverlapped::GetUseCount — [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L63-L66)

`int COverlapped::GetUseCount(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L65) **call_expression** `m_Use.GetSize()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L65) **return_statement** `return m_Use.GetSize();`

### COverlapped::GetUnUseCount — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L68-L71)

`int COverlapped::GetUnUseCount(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L70) **call_expression** `m_UnUse.GetSize()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L70) **return_statement** `return m_UnUse.GetSize();`

## Call-name cross-reference candidates
- [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L14), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L46), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L58)
- [`Get`](../../symbols/bf.md#sym-bfffd736cddd08a4eee689949c3399cb61da773b): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L31)
- [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L65), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L70)
- [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L35), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L47), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L60)
- [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L29), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L54)
- [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L57)

## Lexical fallback (review macro or parser coverage)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COverlapped.cpp#L38) `else`
