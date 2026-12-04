# RanSource/BugTrap/InterfacePtr.h

Source: [RanSource/BugTrap/InterfacePtr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h)

- Encoding: `utf-8-sig`; lines: 89
- Parsed function definitions: 30; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L18–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L18-L64) **class_specifier** `CInterfacePtr`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L53) **field_declaration** `HRESULT CreateInstance(LPCOLESTR szProgID, LPUNKNOWN pUnkOuter = NULL, DWORD dwClsContext = CLSCTX_ALL);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L56) **declaration** `bool IsEqualObject(INTERFACE2* ptr2) const;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L63) **field_declaration** `INTERFACE* m_ptr;`

## Function list
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L21) `CInterfacePtr(void)` → [`CInterfacePtr`](../../symbols/74.md#sym-747b0bfe915255b9180d22092c4adf7b4b5d0a0f)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L22) `CInterfacePtr(int iNull)` → [`CInterfacePtr`](../../symbols/74.md#sym-747b0bfe915255b9180d22092c4adf7b4b5d0a0f)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L23) `CInterfacePtr(INTERFACE* ptr)` → [`CInterfacePtr`](../../symbols/74.md#sym-747b0bfe915255b9180d22092c4adf7b4b5d0a0f)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L24) `CInterfacePtr(const CInterfacePtr& iptr)` → [`CInterfacePtr`](../../symbols/74.md#sym-747b0bfe915255b9180d22092c4adf7b4b5d0a0f)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L25) `~CInterfacePtr(void)` → [`~CInterfacePtr`](../../symbols/5e.md#sym-5e46a53be7bfa6acda1c08dba5973bd3075a7bd8)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26) `const CInterfacePtr& operator=(INTERFACE* ptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27) `const CInterfacePtr& operator=(const CInterfacePtr& iptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L29) `INTERFACE** operator&(void)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L30) `INTERFACE& operator*(void) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L31) `INTERFACE* operator->(void) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L32) `bool operator!(void) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L33) `operator INTERFACE*(void) const` → [`INTERFACE`](../../symbols/6f.md#sym-6f436e25f27f33e27c6053472309a17baa61d133)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L35) `bool operator==(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L36) `bool operator!=(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L37) `bool operator<(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L38) `bool operator<=(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L39) `bool operator>(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L40) `bool operator>=(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43) `HRESULT QueryInterface(INTERFACE2*& ptr) const` → [`QueryInterface`](../../symbols/e0.md#sym-e0905a933a3f10834e2d58cddd1bfbace4c6ce1e)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) `HRESULT QueryInterface(CInterfacePtr<INTERFACE2>& iptr2) const` → [`QueryInterface`](../../symbols/e0.md#sym-e0905a933a3f10834e2d58cddd1bfbace4c6ce1e)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L47) `bool IsNull(void) const` → [`IsNull`](../../symbols/ac.md#sym-accaed01010f56d422eef5c33bfb4384f7eeeed3)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L48) `void Release(void)` → [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L49) `void Attach(INTERFACE* ptr)` → [`Attach`](../../symbols/1a.md#sym-1afff0157ce3602cca97d4aee826ff3bb0a1d284)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L50) `INTERFACE* Detach(void)` → [`Detach`](../../symbols/3a.md#sym-3a095fef14a405d511c23851e4cbef7c3d327c1e)
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) `HRESULT CreateInstance(REFCLSID rclsid, LPUNKNOWN pUnkOuter = NULL, DWORD dwClsContext = CLSCTX_ALL)` → [`CreateInstance`](../../symbols/37.md#sym-379eb91cbdbdca10d34d48efabfbba43d54681a7)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L58) `bool IsEqualObject(const CInterfacePtr<INTERFACE2>& iptr2) const` → [`IsEqualObject`](../../symbols/9e.md#sym-9e9f731ae6dbaf8ad321a1d925c9538c160fbb6e)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L61) `void Assign(INTERFACE* ptr)` → [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L62) `void Free(void) const` → [`Free`](../../symbols/75.md#sym-75f527181b574f84568f33f67adc3b267a6fef9c)
- [L68–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L68-L81) `bool CInterfacePtr<INTERFACE>::IsEqualObject(INTERFACE2* ptr2) const` → [`IsEqualObject`](../../symbols/9e.md#sym-9e9f731ae6dbaf8ad321a1d925c9538c160fbb6e)
- [L84–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L84-L89) `HRESULT CInterfacePtr<INTERFACE>::CreateInstance(LPCOLESTR szProgID, LPUNKNOWN pUnkOuter, DWORD dwClsContext)` → [`CreateInstance`](../../symbols/37.md#sym-379eb91cbdbdca10d34d48efabfbba43d54681a7)

### CInterfacePtr — [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L21)

`CInterfacePtr(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L21) **assignment_expression** `m_ptr = NULL`

### CInterfacePtr — [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L22)

`CInterfacePtr(int iNull)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L22) **assignment_expression** `m_ptr = NULL`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L22) **binary_expression** `iNull == 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L22) **call_expression** `_ASSERTE(iNull == 0)`

### CInterfacePtr — [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L23)

`CInterfacePtr(INTERFACE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L23) **call_expression** `Assign(ptr)`

### CInterfacePtr — [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L24)

`CInterfacePtr(const CInterfacePtr& iptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L24) **call_expression** `Assign(iptr.m_ptr)`

### ~CInterfacePtr — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L25)

`~CInterfacePtr(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L25) **call_expression** `Free()`

### operator= — [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26)

`const CInterfacePtr& operator=(INTERFACE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26) **call_expression** `Assign(ptr)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26) **call_expression** `Free()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26) **return_statement** `return *this;`

### operator= — [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27)

`const CInterfacePtr& operator=(const CInterfacePtr& iptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27) **call_expression** `Assign(iptr.m_ptr)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27) **call_expression** `Free()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27) **return_statement** `return *this;`

### operator& — [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L29)

`INTERFACE** operator&(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L29) **binary_expression** `m_ptr == NULL`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L29) **call_expression** `_ASSERTE(m_ptr == NULL)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L29) **return_statement** `return &m_ptr;`

### operator* — [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L30)

`INTERFACE& operator*(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L30) **binary_expression** `m_ptr != NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L30) **call_expression** `_ASSERTE(m_ptr != NULL)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L30) **return_statement** `return *m_ptr;`

### operator-> — [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L31)

`INTERFACE* operator->(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L31) **binary_expression** `m_ptr != NULL`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L31) **call_expression** `_ASSERTE(m_ptr != NULL)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L31) **return_statement** `return m_ptr;`

### operator! — [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L32)

`bool operator!(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L32) **binary_expression** `m_ptr == NULL`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L32) **return_statement** `return (m_ptr == NULL);`

### operator INTERFACE* — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L33)

`operator INTERFACE*(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L33) **return_statement** `return m_ptr;`

### operator== — [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L35)

`bool operator==(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L35) **binary_expression** `iptr1.m_ptr == iptr2.m_ptr`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L35) **return_statement** `return iptr1.m_ptr == iptr2.m_ptr;`

### operator!= — [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L36)

`bool operator!=(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L36) **binary_expression** `iptr1.m_ptr != iptr2.m_ptr`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L36) **return_statement** `return iptr1.m_ptr != iptr2.m_ptr;`

### operator< — [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L37)

`bool operator<(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L37) **binary_expression** `iptr1.m_ptr < iptr2.m_ptr`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L37) **return_statement** `return iptr1.m_ptr < iptr2.m_ptr;`

### operator<= — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L38)

`bool operator<=(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L38) **binary_expression** `iptr1.m_ptr <= iptr2.m_ptr`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L38) **return_statement** `return iptr1.m_ptr <= iptr2.m_ptr;`

### operator> — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L39)

`bool operator>(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L39) **binary_expression** `iptr1.m_ptr > iptr2.m_ptr`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L39) **return_statement** `return iptr1.m_ptr > iptr2.m_ptr;`

### operator>= — [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L40)

`bool operator>=(const CInterfacePtr& iptr1, const CInterfacePtr& iptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L40) **binary_expression** `iptr1.m_ptr >= iptr2.m_ptr`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L40) **return_statement** `return iptr1.m_ptr >= iptr2.m_ptr;`

### QueryInterface — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43)

`HRESULT QueryInterface(INTERFACE2*& ptr) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43) **binary_expression** `m_ptr != NULL`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43) **call_expression** `_ASSERTE(m_ptr != NULL)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43) **call_expression** `__uuidof(INTERFACE2)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43) **call_expression** `m_ptr->QueryInterface(__uuidof(INTERFACE2), (void**)&ptr)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43) **cast_expression** `(void**)&ptr`

### QueryInterface — [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45)

`HRESULT QueryInterface(CInterfacePtr<INTERFACE2>& iptr2) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **binary_expression** `iptr2.m_ptr == NULL`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **binary_expression** `m_ptr != NULL`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **call_expression** `_ASSERTE(iptr2.m_ptr == NULL)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **call_expression** `_ASSERTE(m_ptr != NULL)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **call_expression** `__uuidof(INTERFACE2)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **call_expression** `m_ptr->QueryInterface(__uuidof(INTERFACE2), (void**)&iptr2.m_ptr)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45) **cast_expression** `(void**)&iptr2.m_ptr`

### IsNull — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L47)

`bool IsNull(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L47) **binary_expression** `m_ptr == NULL`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L47) **return_statement** `return (m_ptr == NULL);`

### Release — [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L48)

`void Release(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L48) **assignment_expression** `m_ptr = NULL`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L48) **call_expression** `Free()`

### Attach — [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L49)

`void Attach(INTERFACE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L49) **assignment_expression** `m_ptr = ptr`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L49) **call_expression** `Free()`

### Detach — [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L50)

`INTERFACE* Detach(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L50) **assignment_expression** `m_ptr = NULL`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L50) **init_declarator** `* ptr = m_ptr`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L50) **return_statement** `return ptr;`

### CreateInstance — [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52)

`HRESULT CreateInstance(REFCLSID rclsid, LPUNKNOWN pUnkOuter = NULL, DWORD dwClsContext = CLSCTX_ALL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) **binary_expression** `m_ptr == NULL`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) **call_expression** `CoCreateInstance(rclsid, pUnkOuter, dwClsContext, __uuidof(INTERFACE), (void**)&m_ptr)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) **call_expression** `_ASSERTE(m_ptr == NULL)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) **call_expression** `__uuidof(INTERFACE)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) **cast_expression** `(void**)&m_ptr`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52) **return_statement** `return CoCreateInstance(rclsid, pUnkOuter, dwClsContext, __uuidof(INTERFACE), (void**)&m_ptr);`

### IsEqualObject — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L58)

`bool IsEqualObject(const CInterfacePtr<INTERFACE2>& iptr2) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L58) **call_expression** `IsEqualObject(iptr2.m_ptr)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L58) **return_statement** `return IsEqualObject(iptr2.m_ptr);`

### Assign — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L61)

`void Assign(INTERFACE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L61) **assignment_expression** `m_ptr = ptr`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L61) **call_expression** `ptr->AddRef()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L61) **if_statement** `if (ptr)`

### Free — [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L62)

`void Free(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L62) **call_expression** `m_ptr->Release()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L62) **if_statement** `if (m_ptr)`

### CInterfacePtr<INTERFACE>::IsEqualObject — [L68–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L68-L81)

`bool CInterfacePtr<INTERFACE>::IsEqualObject(INTERFACE2* ptr2) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L70) **binary_expression** `m_ptr == NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L70) **binary_expression** `m_ptr == NULL && ptr2 == NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L70) **binary_expression** `ptr2 == NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L70) **if_statement** `if (m_ptr == NULL && ptr2 == NULL)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L71) **return_statement** `return true;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L72) **binary_expression** `m_ptr == NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L72) **binary_expression** `m_ptr == NULL \|\| ptr2 == NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L72) **binary_expression** `ptr2 == NULL`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L72) **if_statement** `if (m_ptr == NULL \|\| ptr2 == NULL)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L73) **return_statement** `return false;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L75) **call_expression** `__uuidof(IUnknown)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L75) **call_expression** `m_ptr->QueryInterface(__uuidof(IUnknown), (void**)&pUnk1)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L75) **cast_expression** `(void**)&pUnk1`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L76) **call_expression** `_ASSERTE(! pUnk1.IsNull())`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L76) **call_expression** `pUnk1.IsNull()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L76) **unary_expression** `! pUnk1.IsNull()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L78) **call_expression** `__uuidof(IUnknown)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L78) **call_expression** `ptr2->QueryInterface(__uuidof(IUnknown), (void**)&pUnk2)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L78) **cast_expression** `(void**)&pUnk2`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L79) **call_expression** `_ASSERTE(! pUnk2.IsNull())`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L79) **call_expression** `pUnk2.IsNull()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L79) **unary_expression** `! pUnk2.IsNull()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L80) **binary_expression** `pUnk1 == pUnk2`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L80) **return_statement** `return (pUnk1 == pUnk2);`

### CInterfacePtr<INTERFACE>::CreateInstance — [L84–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L84-L89)

`HRESULT CInterfacePtr<INTERFACE>::CreateInstance(LPCOLESTR szProgID, LPUNKNOWN pUnkOuter, DWORD dwClsContext)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L87) **call_expression** `CLSIDFromProgID(szProgID, &clsid)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L87) **init_declarator** `hr = CLSIDFromProgID(szProgID, &clsid)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L88) **call_expression** `CreateInstance(clsid, pUnkOuter, dwClsContext)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L88) **call_expression** `SUCCEEDED(hr)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L88) **conditional_expression** `SUCCEEDED(hr) ? CreateInstance(clsid, pUnkOuter, dwClsContext) : hr`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L88) **return_statement** `return (SUCCEEDED(hr) ? CreateInstance(clsid, pUnkOuter, dwClsContext) : hr);`

## Call-name cross-reference candidates
- [`AddRef`](../../symbols/cf.md#sym-cf95dbfbe34af6368ec80f269c857d5cdd1fddde): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L61)
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L23), [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L24), [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26), [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27)
- [`CLSIDFromProgID`](../../symbols/83.md#sym-83bd0963a4c7d4bc3813b5cd9c2dada04e9b067e): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L87)
- [`CoCreateInstance`](../../symbols/bd.md#sym-bdb8b56487bf32ca156d0d82fe13dbb34bd2604d): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52)
- [`CreateInstance`](../../symbols/37.md#sym-379eb91cbdbdca10d34d48efabfbba43d54681a7): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L88)
- [`Free`](../../symbols/75.md#sym-75f527181b574f84568f33f67adc3b267a6fef9c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L25), [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L26), [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L27), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L49)
- [`IsEqualObject`](../../symbols/9e.md#sym-9e9f731ae6dbaf8ad321a1d925c9538c160fbb6e): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L58)
- [`IsNull`](../../symbols/ac.md#sym-accaed01010f56d422eef5c33bfb4384f7eeeed3): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L76), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L79)
- [`QueryInterface`](../../symbols/e0.md#sym-e0905a933a3f10834e2d58cddd1bfbace4c6ce1e): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L75), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L78)
- [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L62)
- [`SUCCEEDED`](../../symbols/d4.md#sym-d47970f29acc534028ed965087f9a9f21ab1f270): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L88)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L22), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L29), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L30), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L31), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L76), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L79)
- [`__uuidof`](../../symbols/bc.md#sym-bcb24072717820211ae5b5d0b0ae9aea2917302b): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L43), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L45), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L52), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L75), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L78)

## Lexical fallback (review macro or parser coverage)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L53) `HRESULT CreateInstance(LPCOLESTR szProgID, LPUNKNOWN pUnkOuter = NULL, DWORD dwClsContext = CLSCTX_ALL);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L56) `bool IsEqualObject(INTERFACE2* ptr2) const;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L63) `INTERFACE* m_ptr;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h#L68) `bool CInterfacePtr<INTERFACE>::IsEqualObject(INTERFACE2* ptr2) const`
