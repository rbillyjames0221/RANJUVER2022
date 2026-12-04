# RanSource/BugTrap/Buffer.h

Source: [RanSource/BugTrap/Buffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h)

- Encoding: `utf-8-sig`; lines: 255
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L19–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L19-L49) **class_specifier** `CMixedBuffer`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L23) **declaration** `CMixedBuffer(void);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L25) **declaration** `~CMixedBuffer(void);`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L27) **field_declaration** `BOOL SetSize(DWORD dwBufferSize);`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L29) **field_declaration** `TYPE* GetData(void);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L31) **field_declaration** `const TYPE* GetData(void) const;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L33) **field_declaration** `DWORD GetSize(void) const;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L37) **declaration** `CMixedBuffer(const CMixedBuffer& rBuffer);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L39) **field_declaration** `CMixedBuffer& operator=(const CMixedBuffer& rBuffer);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L42) **field_declaration** `void InitStatBuffer(void);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L44) **field_declaration** `TYPE m_arrStatBuffer[dwStatBufferSize];`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L46) **field_declaration** `TYPE* m_pDynBuffer;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L48) **field_declaration** `DWORD m_dwDynBufferSize;`
- [L131–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L131-L165) **class_specifier** `CDynamicBuffer`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L135) **declaration** `CDynamicBuffer(void);`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L137) **declaration** `CDynamicBuffer(DWORD dwBufferSize);`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L139) **declaration** `~CDynamicBuffer(void);`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L141) **field_declaration** `BOOL SetSize(DWORD dwBufferSize);`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L143) **field_declaration** `TYPE* GetData(void);`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L145) **field_declaration** `const TYPE* GetData(void) const;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L147) **field_declaration** `DWORD GetSize(void) const;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L151) **declaration** `CDynamicBuffer(const CDynamicBuffer& rBuffer);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L153) **field_declaration** `CDynamicBuffer& operator=(const CDynamicBuffer& rBuffer);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L155) **field_declaration** `BOOL AllocBuffer(DWORD dwBufferSize);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L157) **field_declaration** `void InitBuffer(void);`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L159) **field_declaration** `void FreeBuffer(void);`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L162) **field_declaration** `TYPE* m_pBuffer;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L164) **field_declaration** `DWORD m_dwBufferSize;`

## Function list
- [L52–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L52-L55) `inline CMixedBuffer<TYPE, dwStatBufferSize>::CMixedBuffer(void)` → [`CMixedBuffer`](../../symbols/aa.md#sym-aa38d0ec5932c0b592b9a66c31471015550d7730)
- [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L58-L61) `inline CMixedBuffer<TYPE, dwStatBufferSize>::~CMixedBuffer(void)` → [`~CMixedBuffer`](../../symbols/de.md#sym-dec37df6e0dfc8ca617c33c57a74f41aa733b648)
- [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L67-L70) `inline TYPE* CMixedBuffer<TYPE, dwStatBufferSize>::GetData(void)` → [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L76-L79) `inline const TYPE* CMixedBuffer<TYPE, dwStatBufferSize>::GetData(void) const` → [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L85–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L85-L88) `inline DWORD CMixedBuffer<TYPE, dwStatBufferSize>::GetSize(void) const` → [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L91–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L91-L95) `inline void CMixedBuffer<TYPE, dwStatBufferSize>::InitStatBuffer(void)` → [`InitStatBuffer`](../../symbols/01.md#sym-015b127613ea7732e9cf22b46451e5d6ac2c76e2)
- [L102–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L102-L127) `BOOL CMixedBuffer<TYPE, dwStatBufferSize>::SetSize(DWORD dwBufferSize)` → [`SetSize`](../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)
- [L168–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L168-L172) `void CDynamicBuffer<TYPE>::InitBuffer(void)` → [`InitBuffer`](../../symbols/6f.md#sym-6f9e146e66ac7bd294d4e8bdfc8d5f39544ed9ba)
- [L175–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L175-L179) `void CDynamicBuffer<TYPE>::FreeBuffer(void)` → [`FreeBuffer`](../../symbols/bc.md#sym-bca5861fe62de7f27a83caf4a642faf17f5206c4)
- [L182–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L182-L191) `BOOL CDynamicBuffer<TYPE>::AllocBuffer(DWORD dwBufferSize)` → [`AllocBuffer`](../../symbols/d2.md#sym-d2e0ab521d817f0a459f7d9604c0c8c53a4f328f)
- [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L194-L197) `inline CDynamicBuffer<TYPE>::CDynamicBuffer(void)` → [`CDynamicBuffer`](../../symbols/69.md#sym-6929bc8980fb6edaab5923de39b09f366857a18f)
- [L200–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L200-L205) `inline CDynamicBuffer<TYPE>::CDynamicBuffer(DWORD dwBufferSize)` → [`CDynamicBuffer`](../../symbols/69.md#sym-6929bc8980fb6edaab5923de39b09f366857a18f)
- [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L208-L211) `inline CDynamicBuffer<TYPE>::~CDynamicBuffer(void)` → [`~CDynamicBuffer`](../../symbols/d4.md#sym-d495b952889086d3cec6903141060bd2d74ca57e)
- [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L217-L220) `inline TYPE* CDynamicBuffer<TYPE>::GetData(void)` → [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L226-L229) `inline const TYPE* CDynamicBuffer<TYPE>::GetData(void) const` → [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L235-L238) `inline DWORD CDynamicBuffer<TYPE>::GetSize(void) const` → [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L245–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L245-L255) `BOOL CDynamicBuffer<TYPE>::SetSize(DWORD dwBufferSize)` → [`SetSize`](../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)

### CMixedBuffer<TYPE, dwStatBufferSize>::CMixedBuffer — [L52–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L52-L55)

`inline CMixedBuffer<TYPE, dwStatBufferSize>::CMixedBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L54) **call_expression** `InitStatBuffer()`

### CMixedBuffer<TYPE, dwStatBufferSize>::~CMixedBuffer — [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L58-L61)

`inline CMixedBuffer<TYPE, dwStatBufferSize>::~CMixedBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L60) **delete_expression** `delete[] m_pDynBuffer`

### CMixedBuffer<TYPE, dwStatBufferSize>::GetData — [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L67-L70)

`inline TYPE* CMixedBuffer<TYPE, dwStatBufferSize>::GetData(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L69) **binary_expression** `m_pDynBuffer != NULL`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L69) **conditional_expression** `m_pDynBuffer != NULL ? m_pDynBuffer : m_arrStatBuffer`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L69) **return_statement** `return (m_pDynBuffer != NULL ? m_pDynBuffer : m_arrStatBuffer);`

### CMixedBuffer<TYPE, dwStatBufferSize>::GetData — [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L76-L79)

`inline const TYPE* CMixedBuffer<TYPE, dwStatBufferSize>::GetData(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L78) **binary_expression** `m_pDynBuffer != NULL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L78) **conditional_expression** `m_pDynBuffer != NULL ? m_pDynBuffer : m_arrStatBuffer`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L78) **return_statement** `return (m_pDynBuffer != NULL ? m_pDynBuffer : m_arrStatBuffer);`

### CMixedBuffer<TYPE, dwStatBufferSize>::GetSize — [L85–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L85-L88)

`inline DWORD CMixedBuffer<TYPE, dwStatBufferSize>::GetSize(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L87) **binary_expression** `m_pDynBuffer != NULL`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L87) **call_expression** `countof(m_arrStatBuffer)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L87) **conditional_expression** `m_pDynBuffer != NULL ? m_dwDynBufferSize : countof(m_arrStatBuffer)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L87) **return_statement** `return (m_pDynBuffer != NULL ? m_dwDynBufferSize : countof(m_arrStatBuffer));`

### CMixedBuffer<TYPE, dwStatBufferSize>::InitStatBuffer — [L91–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L91-L95)

`inline void CMixedBuffer<TYPE, dwStatBufferSize>::InitStatBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L93) **assignment_expression** `m_pDynBuffer = NULL`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L94) **assignment_expression** `m_dwDynBufferSize = 0`

### CMixedBuffer<TYPE, dwStatBufferSize>::SetSize — [L102–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L102-L127)

`BOOL CMixedBuffer<TYPE, dwStatBufferSize>::SetSize(DWORD dwBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L104) **binary_expression** `dwBufferSize == 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L104) **if_statement** `if (dwBufferSize == 0)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L106) **delete_expression** `delete[] m_pDynBuffer`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L107) **call_expression** `InitStatBuffer()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L108) **return_statement** `return TRUE;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L110) **binary_expression** `m_pDynBuffer != NULL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L110) **if_statement** `if (m_pDynBuffer != NULL)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L112) **binary_expression** `m_dwDynBufferSize >= dwBufferSize`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L112) **if_statement** `if (m_dwDynBufferSize >= dwBufferSize)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L113) **return_statement** `return TRUE;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L117) **binary_expression** `countof(m_arrStatBuffer) >= dwBufferSize`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L117) **call_expression** `countof(m_arrStatBuffer)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L117) **if_statement** `if (countof(m_arrStatBuffer) >= dwBufferSize)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L118) **return_statement** `return TRUE;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L120) **init_declarator** `* pDynBuffer = new TYPE[dwBufferSize]`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L120) **new_expression** `new TYPE[dwBufferSize]`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L121) **binary_expression** `pDynBuffer == NULL`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L121) **if_statement** `if (pDynBuffer == NULL)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L122) **return_statement** `return FALSE;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L123) **delete_expression** `delete[] m_pDynBuffer`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L124) **assignment_expression** `m_pDynBuffer = pDynBuffer`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L125) **assignment_expression** `m_dwDynBufferSize = dwBufferSize`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L126) **return_statement** `return TRUE;`

### CDynamicBuffer<TYPE>::InitBuffer — [L168–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L168-L172)

`void CDynamicBuffer<TYPE>::InitBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L170) **assignment_expression** `m_pBuffer = NULL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L171) **assignment_expression** `m_dwBufferSize = 0`

### CDynamicBuffer<TYPE>::FreeBuffer — [L175–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L175-L179)

`void CDynamicBuffer<TYPE>::FreeBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L177) **delete_expression** `delete[] m_pBuffer`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L178) **call_expression** `InitBuffer()`

### CDynamicBuffer<TYPE>::AllocBuffer — [L182–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L182-L191)

`BOOL CDynamicBuffer<TYPE>::AllocBuffer(DWORD dwBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L184) **init_declarator** `* pBuffer = new TYPE[dwBufferSize]`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L184) **new_expression** `new TYPE[dwBufferSize]`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L185) **binary_expression** `pBuffer == NULL`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L185) **if_statement** `if (pBuffer == NULL)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L186) **return_statement** `return FALSE;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L187) **delete_expression** `delete[] m_pBuffer`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L188) **assignment_expression** `m_pBuffer = pBuffer`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L189) **assignment_expression** `m_dwBufferSize = dwBufferSize`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L190) **return_statement** `return TRUE;`

### CDynamicBuffer<TYPE>::CDynamicBuffer — [L194–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L194-L197)

`inline CDynamicBuffer<TYPE>::CDynamicBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L196) **call_expression** `InitBuffer()`

### CDynamicBuffer<TYPE>::CDynamicBuffer — [L200–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L200-L205)

`inline CDynamicBuffer<TYPE>::CDynamicBuffer(DWORD dwBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L202) **call_expression** `InitBuffer()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L203) **binary_expression** `dwBufferSize > 0`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L203) **if_statement** `if (dwBufferSize > 0)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L204) **call_expression** `AllocBuffer(dwBufferSize)`

### CDynamicBuffer<TYPE>::~CDynamicBuffer — [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L208-L211)

`inline CDynamicBuffer<TYPE>::~CDynamicBuffer(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L210) **delete_expression** `delete[] m_pBuffer`

### CDynamicBuffer<TYPE>::GetData — [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L217-L220)

`inline TYPE* CDynamicBuffer<TYPE>::GetData(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L219) **return_statement** `return m_pBuffer;`

### CDynamicBuffer<TYPE>::GetData — [L226–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L226-L229)

`inline const TYPE* CDynamicBuffer<TYPE>::GetData(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L228) **return_statement** `return m_pBuffer;`

### CDynamicBuffer<TYPE>::GetSize — [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L235-L238)

`inline DWORD CDynamicBuffer<TYPE>::GetSize(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L237) **return_statement** `return m_dwBufferSize;`

### CDynamicBuffer<TYPE>::SetSize — [L245–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L245-L255)

`BOOL CDynamicBuffer<TYPE>::SetSize(DWORD dwBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L247) **binary_expression** `dwBufferSize == 0`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L247) **if_statement** `if (dwBufferSize == 0)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L249) **call_expression** `FreeBuffer()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L250) **return_statement** `return TRUE;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L252) **binary_expression** `m_dwBufferSize >= dwBufferSize`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L252) **if_statement** `if (m_dwBufferSize >= dwBufferSize)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L253) **return_statement** `return TRUE;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L254) **call_expression** `AllocBuffer(dwBufferSize)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L254) **return_statement** `return AllocBuffer(dwBufferSize);`

## Call-name cross-reference candidates
- [`AllocBuffer`](../../symbols/d2.md#sym-d2e0ab521d817f0a459f7d9604c0c8c53a4f328f): [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L204), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L254)
- [`FreeBuffer`](../../symbols/bc.md#sym-bca5861fe62de7f27a83caf4a642faf17f5206c4): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L249)
- [`InitBuffer`](../../symbols/6f.md#sym-6f9e146e66ac7bd294d4e8bdfc8d5f39544ed9ba): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L178), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L196), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L202)
- [`InitStatBuffer`](../../symbols/01.md#sym-015b127613ea7732e9cf22b46451e5d6ac2c76e2): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L54), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L107)
- [`countof`](../../symbols/44.md#sym-440d8c135a6f66375169fba52f86402e194928f3): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L87), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L117)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L18) `template <typename TYPE, DWORD dwStatBufferSize = 256>`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L29) `TYPE* GetData(void);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L31) `const TYPE* GetData(void) const;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L46) `TYPE* m_pDynBuffer;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L67) `inline TYPE* CMixedBuffer<TYPE, dwStatBufferSize>::GetData(void)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L76) `inline const TYPE* CMixedBuffer<TYPE, dwStatBufferSize>::GetData(void) const`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L115) `else`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L143) `TYPE* GetData(void);`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L145) `const TYPE* GetData(void) const;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L162) `TYPE* m_pBuffer;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L217) `inline TYPE* CDynamicBuffer<TYPE>::GetData(void)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h#L226) `inline const TYPE* CDynamicBuffer<TYPE>::GetData(void) const`
