# RanSource/BugTrap/Array.h

Source: [RanSource/BugTrap/Array.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h)

- Encoding: `utf-8-sig`; lines: 533
- Parsed function definitions: 30; syntax errors: 2
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L16) `ColHelper.h` — relative-exact: [RanSource/BugTrap/ColHelper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h)

## Types, fields, declarations, enumerators and macros
- [L26–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L26-L106) **class_specifier** `CArray`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L32) **enumerator** `DEFAULT_SIZE = 10`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L36) **declaration** `explicit CArray(int nSize = DEFAULT_SIZE);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L38) **declaration** `~CArray(void);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L40) **declaration** `CArray(const CArray& rArray);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L42) **field_declaration** `CArray& operator=(const CArray& rArray);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L44) **field_declaration** `void Append(const CArray& rArray);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L46) **field_declaration** `void EnsureSize(int nSize, bool bAdaptiveGrowth = true);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L48) **field_declaration** `void SetCount(int nCount);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L50) **field_declaration** `int GetCount(void) const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L52) **field_declaration** `int GetSize(void) const;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L54) **field_declaration** `DATA_TYPE& AddItem(void);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L56) **field_declaration** `void AddItem(const DATA_TYPE& rItem);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L58) **field_declaration** `void InsertItem(int nItemPos, const DATA_TYPE& rItem);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L60) **field_declaration** `DATA_TYPE& InsertItem(int nItemPos);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L62) **field_declaration** `int InsertOrderedItem(const DATA_TYPE& rItem, bool bAscending = true, bool bAllowDuplicates = true);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L64) **field_declaration** `void DeleteItem(int nItemPos);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L66) **field_declaration** `void DeleteAll(bool bFree = false);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L68) **field_declaration** `void SetAt(int nItemPos, const DATA_TYPE& rItem);`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L70) **field_declaration** `const DATA_TYPE& GetAt(int nItemPos) const;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L72) **field_declaration** `bool IsEmpty(void) const;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L74) **field_declaration** `void QSort(bool bAscending = true);`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L76) **field_declaration** `int BSearch(const DATA_TYPE& rKey, bool bAscending = true) const;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L78) **field_declaration** `int LSearch(const DATA_TYPE& rKey) const;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L80) **field_declaration** `DATA_TYPE& operator[](int nItemPos);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L82) **field_declaration** `const DATA_TYPE& operator[](int nItemPos) const;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L84) **declaration** `operator DATA_TYPE*(void);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L86) **declaration** `operator const DATA_TYPE*(void) const;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L90) **field_declaration** `void ValidateIndex(int nItemPos) const;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L92) **type_definition** `typedef int (*TCompareFunc)(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L94) **field_declaration** `static int CompareAsc(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L96) **field_declaration** `static int CompareDesc(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L98) **field_declaration** `static void PrivQSort(DATA_TYPE* arrData, TCompareFunc pfnCompare, int nLowPos, int nHighPos);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L101) **field_declaration** `DATA_TYPE* m_arrData;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L103) **field_declaration** `int m_nCount;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L105) **field_declaration** `int m_nSize;`

## Function list
- [L112–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L112-L127) `CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CArray(int nSize)` → [`CArray`](../../symbols/87.md#sym-87564af566dbbcbc758ddf0e6dd5239858f0801e)
- [L133–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L133-L155) `CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CArray(const CArray& rArray)` → [`CArray`](../../symbols/87.md#sym-87564af566dbbcbc758ddf0e6dd5239858f0801e)
- [L162–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L162-L171) `CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator=(const CArray& rArray)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L174–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L174-L177) `inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::~CArray(void)` → [`~CArray`](../../symbols/c5.md#sym-c5943d55856b0142d6b50f16971048fb768e96e8)
- [L183–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L183-L193) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::Append(const CArray& rArray)` → [`Append`](../../symbols/6b.md#sym-6b3a602280be24f5c0e41945a5a73a105b0c54c4)
- [L200–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L200-L220) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::EnsureSize(int nSize, bool bAdaptiveGrowth)` → [`EnsureSize`](../../symbols/69.md#sym-6986241b4944f2e467d7ec4b623c2be04d2a1430)
- [L226–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L226-L240) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::SetCount(int nCount)` → [`SetCount`](../../symbols/9d.md#sym-9df747dc51560bc7e0182e957c91631e01389c0a)
- [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L246-L249) `inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::AddItem(const DATA_TYPE& rItem)` → [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de)
- [L255–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L255-L260) `inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::ValidateIndex(int nItemPos) const` → [`ValidateIndex`](../../symbols/b8.md#sym-b8a8ffe95fb183d900b2e8559b0d433216f22c0a)
- [L266–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L266-L271) `DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::AddItem(void)` → [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de)
- [L277–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L277-L282) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::DeleteItem(int nItemPos)` → [`DeleteItem`](../../symbols/4e.md#sym-4eea6da3360241d8e505acf39de4f2f3cb2761f5)
- [L288–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L288-L297) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::DeleteAll(bool bFree)` → [`DeleteAll`](../../symbols/d0.md#sym-d0f7660eebfeaf540723ada3e5df0dfe8036ed06)
- [L304–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L304-L307) `inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertItem(int nItemPos, const DATA_TYPE& rItem)` → [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76)
- [L316–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L316-L325) `inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertOrderedItem(const DATA_TYPE& rItem, bool bAscending, bool bAllowDuplicates)` → [`InsertOrderedItem`](../../symbols/1f.md#sym-1fdce434a19dc87906df1038814851a406e2154e)
- [L332–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L332-L339) `DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertItem(int nItemPos)` → [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76)
- [L346–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L346-L350) `inline DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator[](int nItemPos)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L357–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L357-L361) `inline const DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator[](int nItemPos) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L367–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L367-L370) `inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetCount(void) const` → [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862)
- [L376–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L376-L379) `inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetSize(void) const` → [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L385–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L385-L388) `inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator DATA_TYPE*(void)` → [`void`](../../symbols/e9.md#sym-e9cede9b80ea3abd89c755f1117337d429162c86)
- [L394–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L394-L397) `inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator const DATA_TYPE*(void) const` → [`const`](../../symbols/b4.md#sym-b42f3f6f796fa3cfcb6b1b8d49c7bcccc3a7164c)
- [L403–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L403-L406) `inline bool CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::IsEmpty(void) const` → [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L413–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L413-L417) `inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::SetAt(int nItemPos, const DATA_TYPE& rItem)` → [`SetAt`](../../symbols/ab.md#sym-ab45ab5dc02319e756864ed9483f5c239dcd2d80)
- [L424–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L424-L428) `inline const DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetAt(int nItemPos) const` → [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a)
- [L436–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L436-L439) `inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CompareAsc(const DATA_TYPE& rData1, const DATA_TYPE& rData2)` → [`CompareAsc`](../../symbols/3e.md#sym-3ee43827494702c48ddb2c5486df7846ddd3c31b)
- [L447–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L447-L450) `inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CompareDesc(const DATA_TYPE& rData1, const DATA_TYPE& rData2)` → [`CompareDesc`](../../symbols/fb.md#sym-fb5f9febbd92e66c4a5274a33d894455b88e533b)
- [L456–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L456-L460) `inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::QSort(bool bAscending)` → [`QSort`](../../symbols/6f.md#sym-6f236761822f35949c25a0b425079b291e33787a)
- [L469–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L469-L494) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::PrivQSort(DATA_TYPE* arrData, TCompareFunc pfnCompare, int nLowPos, int nHighPos)` → [`PrivQSort`](../../symbols/36.md#sym-361a967b09fd9adf4b48b701ab4ec80c67779c92)
- [L502–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L502-L518) `int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::BSearch(const DATA_TYPE& rKey, bool bAscending) const` → [`BSearch`](../../symbols/b5.md#sym-b54d2e46a0cf93b9ff7595b9e3d1bf9ac3f6bfd6)
- [L525–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L525-L533) `int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::LSearch(const DATA_TYPE& rKey) const` → [`LSearch`](../../symbols/96.md#sym-96122ab1d520b6b90b20e6bca7a2e99ffc17f1f8)

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CArray — [L112–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L112-L127)

`CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CArray(int nSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L114) **assignment_expression** `m_nSize = nSize`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L115) **assignment_expression** `m_nCount = 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L116) **binary_expression** `nSize > 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L116) **if_statement** `if (nSize > 0)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L118) **assignment_expression** `m_arrData = (DATA_TYPE*)new BYTE[nSize * sizeof(DATA_TYPE)]`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L118) **binary_expression** `nSize * sizeof(DATA_TYPE)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L118) **cast_expression** `(DATA_TYPE*)new BYTE[nSize * sizeof(DATA_TYPE)]`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L118) **new_expression** `new BYTE[nSize * sizeof(DATA_TYPE)]`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L118) **sizeof_expression** `sizeof(DATA_TYPE)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L119) **if_statement** `if (! m_arrData)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L119) **unary_expression** `! m_arrData`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L121) **assignment_expression** `m_nSize = 0`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L122) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L126) **assignment_expression** `m_arrData = NULL`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CArray — [L133–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L133-L155)

`CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CArray(const CArray& rArray)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L135) **assignment_expression** `m_nCount = rArray.m_nCount`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L135) **assignment_expression** `m_nSize = m_nCount = rArray.m_nCount`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L136) **if_statement** `if (m_nSize)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L138) **assignment_expression** `m_arrData = (DATA_TYPE*)new BYTE[m_nSize * sizeof(DATA_TYPE)]`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L138) **binary_expression** `m_nSize * sizeof(DATA_TYPE)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L138) **cast_expression** `(DATA_TYPE*)new BYTE[m_nSize * sizeof(DATA_TYPE)]`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L138) **new_expression** `new BYTE[m_nSize * sizeof(DATA_TYPE)]`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L138) **sizeof_expression** `sizeof(DATA_TYPE)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L139) **if_statement** `if (! m_arrData)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L139) **unary_expression** `! m_arrData`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L141) **assignment_expression** `m_nCount = 0`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L141) **assignment_expression** `m_nSize = m_nCount = 0`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L142) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L146) **binary_expression** `i < m_nCount`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L146) **for_statement** `for (int i = 0; i < m_nCount; ++i)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L146) **init_declarator** `i = 0`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L146) **update_expression** `++i`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L148) **call_expression** `INSTANCE_TRAITS::Constructor(m_arrData[i])`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L149) **call_expression** `INSTANCE_TRAITS::Assignment(m_arrData[i], rArray.m_arrData[i])`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L154) **assignment_expression** `m_arrData = NULL`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator= — [L162–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L162-L171)

`CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator=(const CArray& rArray)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L164) **binary_expression** `this != &rArray`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L164) **if_statement** `if (this != &rArray)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L166) **call_expression** `SetCount(rArray.m_nCount)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L167) **binary_expression** `i < m_nCount`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L167) **for_statement** `for (int i = 0; i < m_nCount; ++i)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L167) **init_declarator** `i = 0`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L167) **update_expression** `++i`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L168) **call_expression** `INSTANCE_TRAITS::Assignment(m_arrData[i], rArray.m_arrData[i])`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L170) **return_statement** `return *this;`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::~CArray — [L174–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L174-L177)

`inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::~CArray(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L176) **call_expression** `DeleteAll(true)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::Append — [L183–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L183-L193)

`void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::Append(const CArray& rArray)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L185) **binary_expression** `m_nCount + rArray.m_nCount`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L185) **init_declarator** `nTotalCount = m_nCount + rArray.m_nCount`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L186) **call_expression** `EnsureSize(nTotalCount, false)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L187) **binary_expression** `nDstPos < nTotalCount`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L187) **for_statement** `for (int nSrcPos = 0, nDstPos = m_nCount; nDstPos < nTotalCount; ++nSrcPos, ++nDstPos)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L187) **init_declarator** `nDstPos = m_nCount`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L187) **init_declarator** `nSrcPos = 0`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L187) **update_expression** `++nDstPos`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L187) **update_expression** `++nSrcPos`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L189) **call_expression** `INSTANCE_TRAITS::Constructor(m_arrData[nDstPos])`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L190) **call_expression** `INSTANCE_TRAITS::Assignment(m_arrData[nDstPos], rArray.m_arrData[nSrcPos])`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L192) **assignment_expression** `m_nCount = nTotalCount`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::EnsureSize — [L200–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L200-L220)

`void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::EnsureSize(int nSize, bool bAdaptiveGrowth)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L202) **binary_expression** `m_nSize < nSize`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L202) **if_statement** `if (m_nSize < nSize)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L204) **if_statement** `if (bAdaptiveGrowth)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L205) **assignment_expression** `nSize *= 2`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L206) **binary_expression** `nSize * sizeof(DATA_TYPE)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L206) **cast_expression** `(DATA_TYPE*)new BYTE[nSize * sizeof(DATA_TYPE)]`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L206) **init_declarator** `* arrData = (DATA_TYPE*)new BYTE[nSize * sizeof(DATA_TYPE)]`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L206) **new_expression** `new BYTE[nSize * sizeof(DATA_TYPE)]`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L206) **sizeof_expression** `sizeof(DATA_TYPE)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L207) **if_statement** `if (! arrData)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L207) **unary_expression** `! arrData`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L208) **call_expression** `RaiseException(STATUS_NO_MEMORY, 0, 0, NULL)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L211) **if_statement** `if (m_arrData)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L213) **binary_expression** `m_nCount * sizeof(DATA_TYPE)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L213) **call_expression** `CopyMemory(arrData, m_arrData, m_nCount * sizeof(DATA_TYPE))`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L213) **sizeof_expression** `sizeof(DATA_TYPE)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L214) **delete_expression** `delete[] (PBYTE)m_arrData`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L216) **assignment_expression** `m_arrData = arrData`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L217) **assignment_expression** `m_nSize = nSize`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::SetCount — [L226–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L226-L240)

`void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::SetCount(int nCount)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L228) **call_expression** `EnsureSize(nCount, false)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L229) **binary_expression** `nCount < m_nCount`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L229) **if_statement** `if (nCount < m_nCount)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L231) **binary_expression** `i < m_nCount`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L231) **for_statement** `for (int i = nCount; i < m_nCount; ++i)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L231) **init_declarator** `i = nCount`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L231) **update_expression** `++i`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L232) **call_expression** `INSTANCE_TRAITS::Destructor(m_arrData[i])`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L234) **binary_expression** `nCount > m_nCount`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L234) **if_statement** `if (nCount > m_nCount)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L236) **binary_expression** `i < nCount`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L236) **for_statement** `for (int i = m_nCount; i < nCount; ++i)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L236) **init_declarator** `i = m_nCount`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L236) **update_expression** `++i`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L237) **call_expression** `INSTANCE_TRAITS::Constructor(m_arrData[i])`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L239) **assignment_expression** `m_nCount = nCount`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::AddItem — [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L246-L249)

`inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::AddItem(const DATA_TYPE& rItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L248) **call_expression** `AddItem()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L248) **call_expression** `INSTANCE_TRAITS::Assignment(AddItem(), rItem)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::ValidateIndex — [L255–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L255-L260)

`inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::ValidateIndex(int nItemPos) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L257) **binary_expression** `nItemPos < m_nCount`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L257) **binary_expression** `nItemPos >= 0`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L257) **binary_expression** `nItemPos >= 0 && nItemPos < m_nCount`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L257) **call_expression** `_ASSERTE(nItemPos >= 0 && nItemPos < m_nCount)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L258) **binary_expression** `nItemPos < 0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L258) **binary_expression** `nItemPos < 0 \|\| nItemPos >= m_nCount`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L258) **binary_expression** `nItemPos >= m_nCount`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L258) **if_statement** `if (nItemPos < 0 \|\| nItemPos >= m_nCount)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L259) **call_expression** `RaiseException(STATUS_ARRAY_BOUNDS_EXCEEDED, 0, 0, NULL)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::AddItem — [L266–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L266-L271)

`DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::AddItem(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L268) **binary_expression** `m_nCount + 1`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L268) **call_expression** `EnsureSize(m_nCount + 1, true)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L269) **call_expression** `INSTANCE_TRAITS::Constructor(m_arrData[m_nCount])`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L270) **return_statement** `return m_arrData[m_nCount++];`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L270) **update_expression** `m_nCount++`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::DeleteItem — [L277–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L277-L282)

`void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::DeleteItem(int nItemPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L279) **call_expression** `ValidateIndex(nItemPos)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L280) **call_expression** `INSTANCE_TRAITS::Destructor(m_arrData[nItemPos])`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **binary_expression** `(--m_nCount - nItemPos) * sizeof(DATA_TYPE)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **binary_expression** `--m_nCount - nItemPos`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **binary_expression** `m_arrData + nItemPos`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **binary_expression** `m_arrData + nItemPos + 1`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **call_expression** `MoveMemory(m_arrData + nItemPos, m_arrData + nItemPos + 1, (--m_nCount - nItemPos) * sizeof(DATA_TYPE))`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **sizeof_expression** `sizeof(DATA_TYPE)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281) **update_expression** `--m_nCount`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::DeleteAll — [L288–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L288-L297)

`void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::DeleteAll(bool bFree)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L290) **call_expression** `SetCount(0)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L291) **if_statement** `if (bFree)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L293) **delete_expression** `delete[] (PBYTE)m_arrData`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L294) **assignment_expression** `m_arrData = NULL`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L295) **assignment_expression** `m_nSize = 0`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertItem — [L304–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L304-L307)

`inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertItem(int nItemPos, const DATA_TYPE& rItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L306) **call_expression** `INSTANCE_TRAITS::Assignment(InsertItem(nItemPos), rItem)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L306) **call_expression** `InsertItem(nItemPos)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertOrderedItem — [L316–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L316-L325)

`inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertOrderedItem(const DATA_TYPE& rItem, bool bAscending, bool bAllowDuplicates)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L318) **call_expression** `BSearch(rItem, bAscending)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L318) **init_declarator** `nInsertPos = BSearch(rItem, bAscending)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L319) **binary_expression** `nInsertPos < 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L319) **if_statement** `if (nInsertPos < 0)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L320) **assignment_expression** `nInsertPos = ~nInsertPos`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L320) **unary_expression** `~nInsertPos`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L321) **if_statement** `if (! bAllowDuplicates)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L321) **unary_expression** `! bAllowDuplicates`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L322) **return_statement** `return nInsertPos;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L323) **call_expression** `InsertItem(nInsertPos, rItem)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L324) **return_statement** `return nInsertPos;`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertItem — [L332–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L332-L339)

`DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::InsertItem(int nItemPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L334) **call_expression** `ValidateIndex(nItemPos)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L335) **binary_expression** `m_nCount + 1`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L335) **call_expression** `EnsureSize(m_nCount + 1, true)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **binary_expression** `(m_nCount++ - nItemPos) * sizeof(DATA_TYPE)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **binary_expression** `m_arrData + nItemPos`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **binary_expression** `m_arrData + nItemPos + 1`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **binary_expression** `m_nCount++ - nItemPos`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **call_expression** `MoveMemory(m_arrData + nItemPos + 1, m_arrData + nItemPos, (m_nCount++ - nItemPos) * sizeof(DATA_TYPE))`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **sizeof_expression** `sizeof(DATA_TYPE)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336) **update_expression** `m_nCount++`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L337) **call_expression** `INSTANCE_TRAITS::Constructor(m_arrData[nItemPos])`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L338) **return_statement** `return m_arrData[nItemPos];`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator[] — [L346–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L346-L350)

`inline DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator[](int nItemPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L348) **call_expression** `ValidateIndex(nItemPos)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L349) **return_statement** `return m_arrData[nItemPos];`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator[] — [L357–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L357-L361)

`inline const DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator[](int nItemPos) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L359) **call_expression** `ValidateIndex(nItemPos)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L360) **return_statement** `return m_arrData[nItemPos];`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetCount — [L367–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L367-L370)

`inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetCount(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L369) **return_statement** `return m_nCount;`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetSize — [L376–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L376-L379)

`inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetSize(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L378) **return_statement** `return m_nSize;`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator DATA_TYPE*(void) — [L385–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L385-L388)

`inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator DATA_TYPE*(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L387) **return_statement** `return m_arrData;`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator const DATA_TYPE*(void) const — [L394–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L394-L397)

`inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator const DATA_TYPE*(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L396) **return_statement** `return m_arrData;`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::IsEmpty — [L403–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L403-L406)

`inline bool CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::IsEmpty(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L405) **binary_expression** `m_nCount == 0`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L405) **return_statement** `return (m_nCount == 0);`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::SetAt — [L413–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L413-L417)

`inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::SetAt(int nItemPos, const DATA_TYPE& rItem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L415) **call_expression** `ValidateIndex(nItemPos)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L416) **call_expression** `INSTANCE_TRAITS::Assignment(m_arrData[nItemPos], rItem)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetAt — [L424–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L424-L428)

`inline const DATA_TYPE& CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::GetAt(int nItemPos) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L426) **call_expression** `ValidateIndex(nItemPos)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L427) **return_statement** `return m_arrData[nItemPos];`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CompareAsc — [L436–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L436-L439)

`inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CompareAsc(const DATA_TYPE& rData1, const DATA_TYPE& rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L438) **call_expression** `COMPARE_TRAITS::OrderedCompare(rData1, rData2)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L438) **return_statement** `return COMPARE_TRAITS::OrderedCompare(rData1, rData2);`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CompareDesc — [L447–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L447-L450)

`inline int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::CompareDesc(const DATA_TYPE& rData1, const DATA_TYPE& rData2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L449) **call_expression** `COMPARE_TRAITS::OrderedCompare(rData2, rData1)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L449) **return_statement** `return COMPARE_TRAITS::OrderedCompare(rData2, rData1);`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::QSort — [L456–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L456-L460)

`inline void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::QSort(bool bAscending)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L458) **conditional_expression** `bAscending ? &CompareAsc : &CompareDesc`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L458) **init_declarator** `pfnCompare = bAscending ? &CompareAsc : &CompareDesc`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L459) **binary_expression** `m_nCount - 1`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L459) **call_expression** `PrivQSort(m_arrData, pfnCompare, 0, m_nCount - 1)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::PrivQSort — [L469–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L469-L494)

`void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::PrivQSort(DATA_TYPE* arrData, TCompareFunc pfnCompare, int nLowPos, int nHighPos)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L471) **binary_expression** `nLowPos < nHighPos`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L471) **if_statement** `if (nLowPos < nHighPos)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L473) **init_declarator** `nLeft = nLowPos`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L474) **init_declarator** `nRight = nHighPos`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L475) **init_declarator** `& DataPivot = arrData[nLowPos]`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L476) **binary_expression** `nLeft <= nRight`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L476) **while_statement** `while (nLeft <= nRight)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L478) **binary_expression** `(*pfnCompare)(DataPivot, arrData[nLeft]) > 0`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L478) **binary_expression** `(*pfnCompare)(DataPivot, arrData[nLeft]) > 0 && nLeft <= nRight`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L478) **binary_expression** `nLeft <= nRight`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L478) **call_expression** `(*pfnCompare)(DataPivot, arrData[nLeft])`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L478) **while_statement** `while ((*pfnCompare)(DataPivot, arrData[nLeft]) > 0 && nLeft <= nRight)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L479) **update_expression** `++nLeft`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L480) **binary_expression** `(*pfnCompare)(DataPivot, arrData[nRight]) < 0`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L480) **binary_expression** `(*pfnCompare)(DataPivot, arrData[nRight]) < 0 && nLeft <= nRight`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L480) **binary_expression** `nLeft <= nRight`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L480) **call_expression** `(*pfnCompare)(DataPivot, arrData[nRight])`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L480) **while_statement** `while ((*pfnCompare)(DataPivot, arrData[nRight]) < 0 && nLeft <= nRight)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L481) **update_expression** `--nRight`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L482) **binary_expression** `nLeft > nRight`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L482) **if_statement** `if (nLeft > nRight)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L483) **break_statement** `break;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L485) **call_expression** `INSTANCE_TRAITS::Assignment(DataTemp, arrData[nLeft])`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L486) **call_expression** `INSTANCE_TRAITS::Assignment(arrData[nLeft], arrData[nRight])`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L487) **call_expression** `INSTANCE_TRAITS::Assignment(arrData[nRight], DataTemp)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L488) **update_expression** `++nLeft`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L489) **update_expression** `--nRight`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L491) **call_expression** `PrivQSort(arrData, pfnCompare, nLowPos, nRight)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L492) **call_expression** `PrivQSort(arrData, pfnCompare, nLeft, nHighPos)`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::BSearch — [L502–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L502-L518)

`int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::BSearch(const DATA_TYPE& rKey, bool bAscending) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L504) **conditional_expression** `bAscending ? &CompareAsc : &CompareDesc`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L504) **init_declarator** `pfnCompare = bAscending ? &CompareAsc : &CompareDesc`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L505) **init_declarator** `nHighPos = 0`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L505) **init_declarator** `nLowPos = 0`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L505) **init_declarator** `nMiddlePos = 0`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L506) **binary_expression** `nLowPos <= nHighPos`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L506) **while_statement** `while (nLowPos <= nHighPos)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L508) **assignment_expression** `nMiddlePos = (nLowPos + nHighPos) / 2`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L508) **binary_expression** `(nLowPos + nHighPos) / 2`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L508) **binary_expression** `nLowPos + nHighPos`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L509) **call_expression** `(*pfnCompare)(m_arrData[nMiddlePos], rKey)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L509) **init_declarator** `nResult = (*pfnCompare)(m_arrData[nMiddlePos], rKey)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L510) **binary_expression** `nResult < 0`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L510) **if_statement** `if (nResult < 0)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L511) **assignment_expression** `nLowPos = ++nMiddlePos`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L511) **update_expression** `++nMiddlePos`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L512) **binary_expression** `nResult > 0`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L512) **if_statement** `if (nResult > 0)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L513) **assignment_expression** `nHighPos = nMiddlePos - 1`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L513) **binary_expression** `nMiddlePos - 1`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L515) **return_statement** `return nMiddlePos;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L517) **return_statement** `return ~nMiddlePos;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L517) **unary_expression** `~nMiddlePos`

### CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::LSearch — [L525–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L525-L533)

`int CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::LSearch(const DATA_TYPE& rKey) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L527) **binary_expression** `i < m_nCount`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L527) **for_statement** `for (int i = 0; i < m_nCount; ++i)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L527) **init_declarator** `i = 0`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L527) **update_expression** `++i`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L529) **call_expression** `COMPARE_TRAITS::Compare(m_arrData[i], rKey)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L529) **if_statement** `if (COMPARE_TRAITS::Compare(m_arrData[i], rKey))`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L530) **return_statement** `return i;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L532) **return_statement** `return -1;`

## Call-name cross-reference candidates
- [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L248)
- [`Assignment`](../../symbols/e5.md#sym-e55df441e8955746182110c3946288f381520e83): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L149), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L168), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L190), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L248), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L306), [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L416), [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L485), [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L486), [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L487)
- [`BSearch`](../../symbols/b5.md#sym-b54d2e46a0cf93b9ff7595b9e3d1bf9ac3f6bfd6): [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L318)
- [`Compare`](../../symbols/8d.md#sym-8d105cf44d3926289e65c1c83d8e37cb23fd049e): [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L529)
- [`Constructor`](../../symbols/ed.md#sym-edb7861f190be64ab7c7a39786a00727bb16847d): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L148), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L189), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L237), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L269), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L337)
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L213)
- [`DeleteAll`](../../symbols/d0.md#sym-d0f7660eebfeaf540723ada3e5df0dfe8036ed06): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L176)
- [`Destructor`](../../symbols/c9.md#sym-c9d7cee8d831e6fbdb0fb4f7b79b60e43b939cbf): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L232), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L280)
- [`EnsureSize`](../../symbols/69.md#sym-6986241b4944f2e467d7ec4b623c2be04d2a1430): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L186), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L228), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L268), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L335)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L306), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L323)
- [`MoveMemory`](../../symbols/70.md#sym-7075bd549f333e69f3cd7cdcc4ae53fdae690fc9): [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L281), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L336)
- [`OrderedCompare`](../../symbols/60.md#sym-609fc51ba10557ccd27e3008ecc05736f176aa58): [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L438), [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L449)
- [`PrivQSort`](../../symbols/36.md#sym-361a967b09fd9adf4b48b701ab4ec80c67779c92): [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L459), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L491), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L492)
- [`RaiseException`](../../symbols/8d.md#sym-8d237c788a712bf40a7e8930f892877cafb8f39d): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L122), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L142), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L208), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L259)
- [`SetCount`](../../symbols/9d.md#sym-9df747dc51560bc7e0182e957c91631e01389c0a): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L166), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L290)
- [`ValidateIndex`](../../symbols/b8.md#sym-b8a8ffe95fb183d900b2e8559b0d433216f22c0a): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L279), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L334), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L348), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L359), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L415), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L426)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L257)
- [`pfnCompare`](../../symbols/a2.md#sym-a25022f01288ab59d363782befd28161a18c4b06): [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L478), [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L480), [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L509)

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L23) `class INSTANCE_TRAITS = CObjectTraits<DATA_TYPE>,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L24) `class COMPARE_TRAITS = CCompareTraits<DATA_TYPE>`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L32) `DEFAULT_SIZE = 10`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L36) `explicit CArray(int nSize = DEFAULT_SIZE);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L46) `void EnsureSize(int nSize, bool bAdaptiveGrowth = true);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L62) `int InsertOrderedItem(const DATA_TYPE& rItem, bool bAscending = true, bool bAllowDuplicates = true);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L66) `void DeleteAll(bool bFree = false);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L74) `void QSort(bool bAscending = true);`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L76) `int BSearch(const DATA_TYPE& rKey, bool bAscending = true) const;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L84) `operator DATA_TYPE*(void);`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L86) `operator const DATA_TYPE*(void) const;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L92) `typedef int (*TCompareFunc)(const DATA_TYPE& rData1, const DATA_TYPE& rData2);`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L98) `static void PrivQSort(DATA_TYPE* arrData, TCompareFunc pfnCompare, int nLowPos, int nHighPos);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L101) `DATA_TYPE* m_arrData;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L125) `else`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L144) `else`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L153) `else`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L209) `else`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L385) `inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator DATA_TYPE*(void)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L394) `inline CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::operator const DATA_TYPE*(void) const`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L469) `void CArray<DATA_TYPE, INSTANCE_TRAITS, COMPARE_TRAITS>::PrivQSort(DATA_TYPE* arrData, TCompareFunc pfnCompare, int nLowPos, int nHighPos)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L514) `else`

## Parser issue locations
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L214) ERROR
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h#L293) ERROR
