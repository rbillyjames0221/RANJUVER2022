# RanSource/BugTrap/ColHelper.h

Source: [RanSource/BugTrap/ColHelper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h)

- Encoding: `utf-8-sig`; lines: 377
- Parsed function definitions: 22; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L16) `StrHolder.h` — relative-exact: [RanSource/BugTrap/StrHolder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L18) `StrStream.h` — relative-exact: [RanSource/BugTrap/StrStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.h)

## Types, fields, declarations, enumerators and macros
- [L22–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L22-L31) **class_specifier** `CObjectTraits`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L26) **field_declaration** `static void Constructor(DATA_TYPE& rData);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L28) **field_declaration** `static void Destructor(DATA_TYPE& rData);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L30) **field_declaration** `static void Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData);`
- [L63–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L63-L72) **class_specifier** `CValueTraits`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L67) **field_declaration** `static void Constructor(DATA_TYPE& rData);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L69) **field_declaration** `static void Destructor(DATA_TYPE& rData);`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L71) **field_declaration** `static void Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData);`
- [L103–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L103-L112) **class_specifier** `CDynamicTraits`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L107) **field_declaration** `static void Constructor(DATA_TYPE& rData);`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L109) **field_declaration** `static void Destructor(DATA_TYPE& rData);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L111) **field_declaration** `static void Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData);`
- [L145–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L145-L152) **class_specifier** `CCompareTraits`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L149) **field_declaration** `static bool Compare(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L151) **field_declaration** `static int OrderedCompare(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L185–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L185-L192) **class_specifier** `CCompareTraits<TCHAR*>`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L189) **field_declaration** `static bool Compare(TCHAR * const & rData1, TCHAR * const & rData2);`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L191) **field_declaration** `static int OrderedCompare(TCHAR * const & rData1, TCHAR * const & rData2);`
- [L218–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L218-L225) **class_specifier** `CCompareTraits<const TCHAR*>`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L222) **field_declaration** `static bool Compare(TCHAR const * const & rData1, TCHAR const * const & rData2);`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L224) **field_declaration** `static int OrderedCompare(TCHAR const * const & rData1, TCHAR const * const & rData2);`
- [L252–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L252-L259) **class_specifier** `CIncomparableTraits`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L256) **field_declaration** `static bool Compare(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L258) **field_declaration** `static int OrderedCompare(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L290–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L290-L295) **class_specifier** `CHashTraits`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L294) **field_declaration** `static unsigned HashKey(const KEY_TYPE& key);`
- [L308–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L308-L313) **class_specifier** `CHashTraits<CStrHolder>`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L312) **field_declaration** `static unsigned HashKey(const CStrHolder& strKey);`
- [L326–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L326-L331) **class_specifier** `CHashTraits<CStrStream>`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L330) **field_declaration** `static unsigned HashKey(const CStrStream& strKey);`
- [L344–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L344-L349) **class_specifier** `CHashTraits<TCHAR*>`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L348) **field_declaration** `static unsigned HashKey(TCHAR * const & pszKey);`
- [L362–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L362-L367) **class_specifier** `CHashTraits<const TCHAR*>`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L366) **field_declaration** `static unsigned HashKey(TCHAR const * const & pszKey);`

## Function list
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L37-L40) `inline void CObjectTraits<DATA_TYPE>::Constructor(DATA_TYPE& rData)` → [`Constructor`](../../symbols/ed.md#sym-edb7861f190be64ab7c7a39786a00727bb16847d)
- [L46–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L46-L49) `inline void CObjectTraits<DATA_TYPE>::Destructor(DATA_TYPE& rData)` → [`Destructor`](../../symbols/c9.md#sym-c9d7cee8d831e6fbdb0fb4f7b79b60e43b939cbf)
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L56-L59) `inline void CObjectTraits<DATA_TYPE>::Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData)` → [`Assignment`](../../symbols/e5.md#sym-e55df441e8955746182110c3946288f381520e83)
- [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L78-L81) `inline void CValueTraits<DATA_TYPE, value>::Constructor(DATA_TYPE& rData)` → [`Constructor`](../../symbols/ed.md#sym-edb7861f190be64ab7c7a39786a00727bb16847d)
- [L87–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L87-L89) `inline void CValueTraits<DATA_TYPE, value>::Destructor(DATA_TYPE& /*rData*/)` → [`Destructor`](../../symbols/c9.md#sym-c9d7cee8d831e6fbdb0fb4f7b79b60e43b939cbf)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L96-L99) `inline void CValueTraits<DATA_TYPE, value>::Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData)` → [`Assignment`](../../symbols/e5.md#sym-e55df441e8955746182110c3946288f381520e83)
- [L118–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L118-L121) `inline void CDynamicTraits<DATA_TYPE>::Constructor(DATA_TYPE& rData)` → [`Constructor`](../../symbols/ed.md#sym-edb7861f190be64ab7c7a39786a00727bb16847d)
- [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L127-L130) `inline void CDynamicTraits<DATA_TYPE>::Destructor(DATA_TYPE& rData)` → [`Destructor`](../../symbols/c9.md#sym-c9d7cee8d831e6fbdb0fb4f7b79b60e43b939cbf)
- [L137–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L137-L141) `inline void CDynamicTraits<DATA_TYPE>::Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData)` → [`Assignment`](../../symbols/e5.md#sym-e55df441e8955746182110c3946288f381520e83)
- [L160–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L160-L163) `inline bool CCompareTraits<DATA_TYPE>::Compare(const DATA_TYPE& rData1, const DATA_TYPE& rData2)` → [`Compare`](../../symbols/8d.md#sym-8d105cf44d3926289e65c1c83d8e37cb23fd049e)
- [L174–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L174-L182) `int CCompareTraits<DATA_TYPE>::OrderedCompare(const DATA_TYPE& rData1, const DATA_TYPE& rData2)` → [`OrderedCompare`](../../symbols/60.md#sym-609fc51ba10557ccd27e3008ecc05736f176aa58)
- [L199–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L199-L202) `inline bool CCompareTraits<TCHAR*>::Compare(TCHAR * const & rData1, TCHAR * const & rData2)` → [`Compare`](../../symbols/8d.md#sym-8d105cf44d3926289e65c1c83d8e37cb23fd049e)
- [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L212-L215) `inline int CCompareTraits<TCHAR*>::OrderedCompare(TCHAR * const & rData1, TCHAR * const & rData2)` → [`OrderedCompare`](../../symbols/60.md#sym-609fc51ba10557ccd27e3008ecc05736f176aa58)
- [L232–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L232-L235) `inline bool CCompareTraits<const TCHAR*>::Compare(TCHAR const * const & rData1, TCHAR const * const & rData2)` → [`Compare`](../../symbols/8d.md#sym-8d105cf44d3926289e65c1c83d8e37cb23fd049e)
- [L245–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L245-L248) `inline int CCompareTraits<const TCHAR*>::OrderedCompare(TCHAR const * const & rData1, TCHAR const * const & rData2)` → [`OrderedCompare`](../../symbols/60.md#sym-609fc51ba10557ccd27e3008ecc05736f176aa58)
- [L267–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L267-L271) `inline bool CIncomparableTraits<DATA_TYPE>::Compare(const DATA_TYPE& /*rData1*/, const DATA_TYPE& /*rData2*/)` → [`Compare`](../../symbols/8d.md#sym-8d105cf44d3926289e65c1c83d8e37cb23fd049e)
- [L282–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L282-L286) `int CIncomparableTraits<DATA_TYPE>::OrderedCompare(const DATA_TYPE& /*rData1*/, const DATA_TYPE& /*rData2*/)` → [`OrderedCompare`](../../symbols/60.md#sym-609fc51ba10557ccd27e3008ecc05736f176aa58)
- [L302–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L302-L305) `inline unsigned CHashTraits<KEY_TYPE>::HashKey(const KEY_TYPE& key)` → [`HashKey`](../../symbols/e0.md#sym-e021d8f6b758ce9b49447d4e6771f1a6ddfe1f5d)
- [L319–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L319-L323) `inline unsigned CHashTraits<CStrHolder>::HashKey(const CStrHolder& strKey)` → [`HashKey`](../../symbols/e0.md#sym-e021d8f6b758ce9b49447d4e6771f1a6ddfe1f5d)
- [L337–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L337-L341) `inline unsigned CHashTraits<CStrStream>::HashKey(const CStrStream& strKey)` → [`HashKey`](../../symbols/e0.md#sym-e021d8f6b758ce9b49447d4e6771f1a6ddfe1f5d)
- [L355–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L355-L359) `inline unsigned CHashTraits<TCHAR*>::HashKey(TCHAR * const & pszKey)` → [`HashKey`](../../symbols/e0.md#sym-e021d8f6b758ce9b49447d4e6771f1a6ddfe1f5d)
- [L373–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L373-L377) `inline unsigned CHashTraits<const TCHAR*>::HashKey(TCHAR const * const & pszKey)` → [`HashKey`](../../symbols/e0.md#sym-e021d8f6b758ce9b49447d4e6771f1a6ddfe1f5d)

### CObjectTraits<DATA_TYPE>::Constructor — [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L37-L40)

`inline void CObjectTraits<DATA_TYPE>::Constructor(DATA_TYPE& rData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L39) **cast_expression** `(void*)&rData`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L39) **new_expression** `::new((void*)&rData) DATA_TYPE`

### CObjectTraits<DATA_TYPE>::Destructor — [L46–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L46-L49)

`inline void CObjectTraits<DATA_TYPE>::Destructor(DATA_TYPE& rData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L48) **call_expression** `rData.~DATA_TYPE()`

### CObjectTraits<DATA_TYPE>::Assignment — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L56-L59)

`inline void CObjectTraits<DATA_TYPE>::Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L58) **assignment_expression** `rDstData = rSrcData`

### CValueTraits<DATA_TYPE, value>::Constructor — [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L78-L81)

`inline void CValueTraits<DATA_TYPE, value>::Constructor(DATA_TYPE& rData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L80) **assignment_expression** `rData = value`

### CValueTraits<DATA_TYPE, value>::Destructor — [L87–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L87-L89)

`inline void CValueTraits<DATA_TYPE, value>::Destructor(DATA_TYPE& /*rData*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CValueTraits<DATA_TYPE, value>::Assignment — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L96-L99)

`inline void CValueTraits<DATA_TYPE, value>::Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L98) **assignment_expression** `rDstData = rSrcData`

### CDynamicTraits<DATA_TYPE>::Constructor — [L118–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L118-L121)

`inline void CDynamicTraits<DATA_TYPE>::Constructor(DATA_TYPE& rData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L120) **assignment_expression** `rData = NULL`

### CDynamicTraits<DATA_TYPE>::Destructor — [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L127-L130)

`inline void CDynamicTraits<DATA_TYPE>::Destructor(DATA_TYPE& rData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L129) **delete_expression** `delete rData`

### CDynamicTraits<DATA_TYPE>::Assignment — [L137–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L137-L141)

`inline void CDynamicTraits<DATA_TYPE>::Assignment(DATA_TYPE& rDstData, const DATA_TYPE& rSrcData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L139) **delete_expression** `delete rDstData`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L140) **assignment_expression** `rDstData = rSrcData`

### CCompareTraits<DATA_TYPE>::Compare — [L160–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L160-L163)

`inline bool CCompareTraits<DATA_TYPE>::Compare(const DATA_TYPE& rData1, const DATA_TYPE& rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L162) **binary_expression** `rData1 == rData2`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L162) **return_statement** `return (rData1 == rData2);`

### CCompareTraits<DATA_TYPE>::OrderedCompare — [L174–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L174-L182)

`int CCompareTraits<DATA_TYPE>::OrderedCompare(const DATA_TYPE& rData1, const DATA_TYPE& rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L176) **binary_expression** `rData1 < rData2`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L176) **if_statement** `if (rData1 < rData2)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L177) **return_statement** `return -1;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L178) **binary_expression** `rData2 < rData1`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L178) **if_statement** `if (rData2 < rData1)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L179) **return_statement** `return +1;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L181) **return_statement** `return 0;`

### CCompareTraits<TCHAR*>::Compare — [L199–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L199-L202)

`inline bool CCompareTraits<TCHAR*>::Compare(TCHAR * const & rData1, TCHAR * const & rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L201) **binary_expression** `_tcscmp(rData1, rData2) == 0`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L201) **call_expression** `_tcscmp(rData1, rData2)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L201) **return_statement** `return (_tcscmp(rData1, rData2) == 0);`

### CCompareTraits<TCHAR*>::OrderedCompare — [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L212-L215)

`inline int CCompareTraits<TCHAR*>::OrderedCompare(TCHAR * const & rData1, TCHAR * const & rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L214) **call_expression** `_tcscmp(rData1, rData2)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L214) **return_statement** `return _tcscmp(rData1, rData2);`

### CCompareTraits<const TCHAR*>::Compare — [L232–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L232-L235)

`inline bool CCompareTraits<const TCHAR*>::Compare(TCHAR const * const & rData1, TCHAR const * const & rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L234) **binary_expression** `_tcscmp(rData1, rData2) == 0`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L234) **call_expression** `_tcscmp(rData1, rData2)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L234) **return_statement** `return (_tcscmp(rData1, rData2) == 0);`

### CCompareTraits<const TCHAR*>::OrderedCompare — [L245–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L245-L248)

`inline int CCompareTraits<const TCHAR*>::OrderedCompare(TCHAR const * const & rData1, TCHAR const * const & rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L247) **call_expression** `_tcscmp(rData1, rData2)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L247) **return_statement** `return _tcscmp(rData1, rData2);`

### CIncomparableTraits<DATA_TYPE>::Compare — [L267–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L267-L271)

`inline bool CIncomparableTraits<DATA_TYPE>::Compare(const DATA_TYPE& /*rData1*/, const DATA_TYPE& /*rData2*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L269) **call_expression** `_ASSERT(FALSE)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L270) **return_statement** `return false;`

### CIncomparableTraits<DATA_TYPE>::OrderedCompare — [L282–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L282-L286)

`int CIncomparableTraits<DATA_TYPE>::OrderedCompare(const DATA_TYPE& /*rData1*/, const DATA_TYPE& /*rData2*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L284) **call_expression** `_ASSERT(FALSE)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L285) **return_statement** `return 0;`

### CHashTraits<KEY_TYPE>::HashKey — [L302–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L302-L305)

`inline unsigned CHashTraits<KEY_TYPE>::HashKey(const KEY_TYPE& key)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L304) **binary_expression** `(unsigned)key >> 4`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L304) **cast_expression** `(unsigned)key`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L304) **return_statement** `return ((unsigned)key >> 4);`

### CHashTraits<CStrHolder>::HashKey — [L319–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L319-L323)

`inline unsigned CHashTraits<CStrHolder>::HashKey(const CStrHolder& strKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L322) **call_expression** `GetStringHashValue((PCTSTR)strKey)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L322) **cast_expression** `(PCTSTR)strKey`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L322) **return_statement** `return GetStringHashValue((PCTSTR)strKey);`

### CHashTraits<CStrStream>::HashKey — [L337–341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L337-L341)

`inline unsigned CHashTraits<CStrStream>::HashKey(const CStrStream& strKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L340) **call_expression** `GetStringHashValue((PCTSTR)strKey)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L340) **cast_expression** `(PCTSTR)strKey`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L340) **return_statement** `return GetStringHashValue((PCTSTR)strKey);`

### CHashTraits<TCHAR*>::HashKey — [L355–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L355-L359)

`inline unsigned CHashTraits<TCHAR*>::HashKey(TCHAR * const & pszKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L358) **call_expression** `GetStringHashValue(pszKey)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L358) **return_statement** `return GetStringHashValue(pszKey);`

### CHashTraits<const TCHAR*>::HashKey — [L373–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L373-L377)

`inline unsigned CHashTraits<const TCHAR*>::HashKey(TCHAR const * const & pszKey)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L376) **call_expression** `GetStringHashValue(pszKey)`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L376) **return_statement** `return GetStringHashValue(pszKey);`

## Call-name cross-reference candidates
- [`GetStringHashValue`](../../symbols/50.md#sym-5040b706cfa0a4c337f1597dd430964c162f6a16): [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L322), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L340), [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L358), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L376)
- [`_ASSERT`](../../symbols/a6.md#sym-a6fb5bfbe57466617840d618337d309d05bff0d9): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L269), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L284)
- [`_tcscmp`](../../symbols/c9.md#sym-c968051fc139e045cdcd14a3bf2692aa763bf6d7): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L201), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L214), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L234), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L247)
- [`~DATA_TYPE`](../../symbols/8a.md#sym-8a7a28cf72e8d95d0be33b2adaea0120fdd572ef): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L48)

## Lexical fallback (review macro or parser coverage)
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L62) `template <typename DATA_TYPE, DATA_TYPE value = 0>`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L180) `else`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L185) `template <> class CCompareTraits<TCHAR*>`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L189) `static bool Compare(TCHAR * const & rData1, TCHAR * const & rData2);`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L191) `static int OrderedCompare(TCHAR * const & rData1, TCHAR * const & rData2);`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L199) `inline bool CCompareTraits<TCHAR*>::Compare(TCHAR * const & rData1, TCHAR * const & rData2)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L212) `inline int CCompareTraits<TCHAR*>::OrderedCompare(TCHAR * const & rData1, TCHAR * const & rData2)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L218) `template <> class CCompareTraits<const TCHAR*>`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L222) `static bool Compare(TCHAR const * const & rData1, TCHAR const * const & rData2);`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L224) `static int OrderedCompare(TCHAR const * const & rData1, TCHAR const * const & rData2);`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L232) `inline bool CCompareTraits<const TCHAR*>::Compare(TCHAR const * const & rData1, TCHAR const * const & rData2)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L245) `inline int CCompareTraits<const TCHAR*>::OrderedCompare(TCHAR const * const & rData1, TCHAR const * const & rData2)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L321) `extern unsigned GetStringHashValue(const TCHAR* pszKey);`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L339) `extern unsigned GetStringHashValue(const TCHAR* pszKey);`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L344) `template <> class CHashTraits<TCHAR*>`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L348) `static unsigned HashKey(TCHAR * const & pszKey);`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L355) `inline unsigned CHashTraits<TCHAR*>::HashKey(TCHAR * const & pszKey)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L357) `extern unsigned GetStringHashValue(const TCHAR* pszKey);`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L362) `template <> class CHashTraits<const TCHAR*>`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L366) `static unsigned HashKey(TCHAR const * const & pszKey);`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L373) `inline unsigned CHashTraits<const TCHAR*>::HashKey(TCHAR const * const & pszKey)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h#L375) `extern unsigned GetStringHashValue(const TCHAR* pszKey);`
