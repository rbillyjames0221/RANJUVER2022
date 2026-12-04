# RanSource/BugTrap/SmartPtr.h

Source: [RanSource/BugTrap/SmartPtr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h)

- Encoding: `utf-8-sig`; lines: 218
- Parsed function definitions: 39; syntax errors: 0
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L17-L21) **struct_specifier** `CPtrTraits`
- [L23–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L23-L27) **struct_specifier** `CArrayTraits`
- [L30–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L30-L42) **class_specifier** `CPtrLinkEngine`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L34) **field_declaration** `void Assign(TYPE* ptr);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L35) **field_declaration** `void Assign(const CPtrLinkEngine& sptr);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L36) **field_declaration** `void Release(void);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L39) **field_declaration** `TYPE* m_ptr;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L40) **field_declaration** `mutable const CPtrLinkEngine* m_pPrev;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L41) **field_declaration** `mutable const CPtrLinkEngine* m_pNext;`
- [L77–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L77-L95) **class_specifier** `CPtrRefEngine`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L81) **field_declaration** `void Assign(TYPE* ptr);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L82) **field_declaration** `void Assign(const CPtrRefEngine& sptr);`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L83) **field_declaration** `void Release(void);`
- [L86–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L86-L92) **struct_specifier** `CPtrData`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L88) **declaration** `CPtrData(void);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L89) **declaration** `CPtrData(TYPE* ptr);`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L90) **field_declaration** `unsigned m_uNumRefs;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L91) **field_declaration** `TYPE* m_ptr;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L93) **field_declaration** `static CPtrData m_EmptyData;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L94) **field_declaration** `CPtrData* m_pData;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L112) **declaration** `typename CPtrRefEngine<TYPE, TRAITS>::CPtrData CPtrRefEngine<TYPE, TRAITS>::m_EmptyData;`
- [L147–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L147-L168) **class_specifier** `CBaseSmartPtr`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L154) **field_declaration** `const CBaseSmartPtr& operator=(TYPE* ptr);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L155) **field_declaration** `const CBaseSmartPtr& operator=(const CBaseSmartPtr& sptr);`
- [L189–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L189-L190) **preproc_def** `#define CBaseClass CBaseSmartPtr<TYPE, CPtrTraits, ENGINE>`
- [L192–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L192-L200) **class_specifier** `CSmartPtr`
- [L204–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L204-L205) **preproc_def** `#define CBaseClass CBaseSmartPtr<TYPE, CArrayTraits, ENGINE>`
- [L207–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L207-L216) **class_specifier** `CSmartArray`

## Conditional compilation and directives
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L189) `#define CBaseClass CBaseSmartPtr<TYPE, CPtrTraits, ENGINE>`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L202) `#undef CBaseClass`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L204) `#define CBaseClass CBaseSmartPtr<TYPE, CArrayTraits, ENGINE>`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L218) `#undef CBaseClass`

## Function list
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L20) `static void Destroy(TYPE* ptr)` → [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L26) `static void Destroy(TYPE* ptr)` → [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L33) `TYPE* GetPtr(void) const` → [`GetPtr`](../../symbols/b1.md#sym-b19b980a517dc20c423d1f3084c7d4aeae5a2798)
- [L45–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L45-L50) `void CPtrLinkEngine<TYPE, TRAITS>::Assign(TYPE* ptr)` → [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L53–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L53-L60) `void CPtrLinkEngine<TYPE, TRAITS>::Assign(const CPtrLinkEngine& sptr)` → [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L63-L74) `void CPtrLinkEngine<TYPE, TRAITS>::Release(void)` → [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L80) `TYPE* GetPtr(void) const` → [`GetPtr`](../../symbols/b1.md#sym-b19b980a517dc20c423d1f3084c7d4aeae5a2798)
- [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L98-L102) `inline CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData(void)` → [`CPtrData`](../../symbols/5f.md#sym-5f2eb38ec25f4e9c3408b7b2200e555196cbbc2f)
- [L105–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L105-L109) `inline CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData(TYPE* ptr)` → [`CPtrData`](../../symbols/5f.md#sym-5f2eb38ec25f4e9c3408b7b2200e555196cbbc2f)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L115-L118) `void CPtrRefEngine<TYPE, TRAITS>::Assign(TYPE* ptr)` → [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L121–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L121-L127) `void CPtrRefEngine<TYPE, TRAITS>::Assign(const CPtrRefEngine& sptr)` → [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L130–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L130-L144) `void CPtrRefEngine<TYPE, TRAITS>::Release(void)` → [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87)
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L150) `CBaseSmartPtr(void)` → [`CBaseSmartPtr`](../../symbols/a9.md#sym-a97ec332e7dd0bfab8cda7554fb591e1bd331782)
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L151) `explicit CBaseSmartPtr(TYPE* ptr)` → [`CBaseSmartPtr`](../../symbols/a9.md#sym-a97ec332e7dd0bfab8cda7554fb591e1bd331782)
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L152) `CBaseSmartPtr(const CBaseSmartPtr& sptr)` → [`CBaseSmartPtr`](../../symbols/a9.md#sym-a97ec332e7dd0bfab8cda7554fb591e1bd331782)
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L153) `~CBaseSmartPtr(void)` → [`~CBaseSmartPtr`](../../symbols/07.md#sym-071f4104536ce9b71e5c92afbaee94042a44d813)
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157) `TYPE& operator*(void) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158) `TYPE* operator->(void) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L159) `bool operator!(void) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L160) `operator TYPE*(void) const` → [`TYPE`](../../symbols/6e.md#sym-6e9816a8e9d0388eecdb52866188c04e75e4b1b3)
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162) `bool operator==(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163) `bool operator!=(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164) `bool operator<(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165) `bool operator<=(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166) `bool operator>(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167) `bool operator>=(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L171–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L171-L176) `const CBaseSmartPtr<TYPE, TRAITS, ENGINE>& CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator=(TYPE* ptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L179–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L179-L187) `const CBaseSmartPtr<TYPE, TRAITS, ENGINE>& CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator=(const CBaseSmartPtr& sptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L195) `CSmartPtr(void) : CBaseClass()` → [`CSmartPtr`](../../symbols/a0.md#sym-a02652de04a78a981c72c588bd0d87cf0b16d103)
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L196) `explicit CSmartPtr(TYPE* ptr) : CBaseClass(ptr)` → [`CSmartPtr`](../../symbols/a0.md#sym-a02652de04a78a981c72c588bd0d87cf0b16d103)
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L197) `CSmartPtr(const CSmartPtr& sptr) : CBaseClass(sptr)` → [`CSmartPtr`](../../symbols/a0.md#sym-a02652de04a78a981c72c588bd0d87cf0b16d103)
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L198) `const CSmartPtr& operator=(TYPE* ptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L199) `const CSmartPtr& operator=(const CSmartPtr& sptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L210) `CSmartArray(void) : CBaseClass()` → [`CSmartArray`](../../symbols/38.md#sym-38bb2be6050b420434f28c8bedbf54353ed1a111)
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L211) `explicit CSmartArray(TYPE* ptr) : CBaseClass(ptr)` → [`CSmartArray`](../../symbols/38.md#sym-38bb2be6050b420434f28c8bedbf54353ed1a111)
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L212) `CSmartArray(const CSmartArray& sptr) : CBaseClass(sptr)` → [`CSmartArray`](../../symbols/38.md#sym-38bb2be6050b420434f28c8bedbf54353ed1a111)
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L213) `const CSmartArray& operator=(TYPE* ptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L214) `const CSmartArray& operator=(const CSmartArray& sptr)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) `TYPE& operator[](INT_PTR index) const` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### Destroy — [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L20)

`static void Destroy(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L20) **delete_expression** `delete ptr`

### Destroy — [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L26)

`static void Destroy(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L26) **delete_expression** `delete[] ptr`

### GetPtr — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L33)

`TYPE* GetPtr(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L33) **return_statement** `return m_ptr;`

### CPtrLinkEngine<TYPE, TRAITS>::Assign — [L45–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L45-L50)

`void CPtrLinkEngine<TYPE, TRAITS>::Assign(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L47) **assignment_expression** `m_ptr = ptr`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L48) **assignment_expression** `m_pPrev = this`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L49) **assignment_expression** `m_pNext = this`

### CPtrLinkEngine<TYPE, TRAITS>::Assign — [L53–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L53-L60)

`void CPtrLinkEngine<TYPE, TRAITS>::Assign(const CPtrLinkEngine& sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L55) **assignment_expression** `m_ptr = sptr.m_ptr`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L56) **assignment_expression** `m_pPrev = sptr.m_pPrev`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L57) **assignment_expression** `m_pNext = &sptr`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L58) **assignment_expression** `sptr.m_pPrev = this`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L59) **assignment_expression** `m_pPrev->m_pNext = this`

### CPtrLinkEngine<TYPE, TRAITS>::Release — [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L63-L74)

`void CPtrLinkEngine<TYPE, TRAITS>::Release(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L65) **binary_expression** `m_pNext == this`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L65) **if_statement** `if (m_pNext == this)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L67) **call_expression** `TRAITS::Destroy(m_ptr)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L71) **assignment_expression** `m_pPrev->m_pNext = m_pNext`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L72) **assignment_expression** `m_pNext->m_pPrev = m_pPrev`

### GetPtr — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L80)

`TYPE* GetPtr(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L80) **binary_expression** `m_pData != NULL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L80) **call_expression** `_ASSERTE(m_pData != NULL)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L80) **return_statement** `return m_pData->m_ptr;`

### CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData — [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L98-L102)

`inline CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L100) **assignment_expression** `m_ptr = NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L101) **assignment_expression** `m_uNumRefs = 0`

### CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData — [L105–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L105-L109)

`inline CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L107) **assignment_expression** `m_ptr = ptr`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L108) **assignment_expression** `m_uNumRefs = 1`

### CPtrRefEngine<TYPE, TRAITS>::Assign — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L115-L118)

`void CPtrRefEngine<TYPE, TRAITS>::Assign(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L117) **assignment_expression** `m_pData = ptr != NULL ? new CPtrData(ptr) : &m_EmptyData`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L117) **binary_expression** `ptr != NULL`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L117) **conditional_expression** `ptr != NULL ? new CPtrData(ptr) : &m_EmptyData`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L117) **new_expression** `new CPtrData(ptr)`

### CPtrRefEngine<TYPE, TRAITS>::Assign — [L121–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L121-L127)

`void CPtrRefEngine<TYPE, TRAITS>::Assign(const CPtrRefEngine& sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L123) **binary_expression** `sptr.m_pData != NULL`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L123) **call_expression** `_ASSERTE(sptr.m_pData != NULL)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L124) **assignment_expression** `m_pData = sptr.m_pData`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L125) **binary_expression** `m_pData != &m_EmptyData`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L125) **if_statement** `if (m_pData != &m_EmptyData)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L126) **update_expression** `++m_pData->m_uNumRefs`

### CPtrRefEngine<TYPE, TRAITS>::Release — [L130–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L130-L144)

`void CPtrRefEngine<TYPE, TRAITS>::Release(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L132) **binary_expression** `m_pData != NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L132) **call_expression** `_ASSERTE(m_pData != NULL)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L133) **binary_expression** `m_pData != &m_EmptyData`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L133) **if_statement** `if (m_pData != &m_EmptyData)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L135) **binary_expression** `m_pData->m_uNumRefs == 1`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L135) **if_statement** `if (m_pData->m_uNumRefs == 1)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L137) **binary_expression** `m_pData->m_ptr != NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L137) **call_expression** `_ASSERTE(m_pData->m_ptr != NULL)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L138) **call_expression** `TRAITS::Destroy(m_pData->m_ptr)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L139) **delete_expression** `delete m_pData`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L142) **update_expression** `--m_pData->m_uNumRefs`

### CBaseSmartPtr — [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L150)

`CBaseSmartPtr(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L150) **call_expression** `Assign(NULL)`

### CBaseSmartPtr — [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L151)

`explicit CBaseSmartPtr(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L151) **call_expression** `Assign(ptr)`

### CBaseSmartPtr — [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L152)

`CBaseSmartPtr(const CBaseSmartPtr& sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L152) **call_expression** `Assign(sptr)`

### ~CBaseSmartPtr — [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L153)

`~CBaseSmartPtr(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L153) **call_expression** `Release()`

### operator* — [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157)

`TYPE& operator*(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157) **binary_expression** `GetPtr() != NULL`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157) **call_expression** `GetPtr()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157) **call_expression** `_ASSERTE(GetPtr() != NULL)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157) **return_statement** `return *GetPtr();`

### operator-> — [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158)

`TYPE* operator->(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158) **binary_expression** `GetPtr() != NULL`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158) **call_expression** `GetPtr()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158) **call_expression** `_ASSERTE(GetPtr() != NULL)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158) **return_statement** `return GetPtr();`

### operator! — [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L159)

`bool operator!(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L159) **binary_expression** `GetPtr() == NULL`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L159) **call_expression** `GetPtr()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L159) **return_statement** `return (GetPtr() == NULL);`

### operator TYPE* — [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L160)

`operator TYPE*(void) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L160) **call_expression** `GetPtr()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L160) **return_statement** `return GetPtr();`

### operator== — [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162)

`bool operator==(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162) **binary_expression** `sptr1.GetPtr() == sptr2.GetPtr()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162) **call_expression** `sptr1.GetPtr()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162) **call_expression** `sptr2.GetPtr()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162) **return_statement** `return sptr1.GetPtr() == sptr2.GetPtr();`

### operator!= — [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163)

`bool operator!=(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163) **binary_expression** `sptr1.GetPtr() != sptr2.GetPtr()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163) **call_expression** `sptr1.GetPtr()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163) **call_expression** `sptr2.GetPtr()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163) **return_statement** `return sptr1.GetPtr() != sptr2.GetPtr();`

### operator< — [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164)

`bool operator<(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164) **binary_expression** `sptr1.GetPtr() < sptr2.GetPtr()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164) **call_expression** `sptr1.GetPtr()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164) **call_expression** `sptr2.GetPtr()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164) **return_statement** `return sptr1.GetPtr() < sptr2.GetPtr();`

### operator<= — [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165)

`bool operator<=(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165) **binary_expression** `sptr1.GetPtr() <= sptr2.GetPtr()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165) **call_expression** `sptr1.GetPtr()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165) **call_expression** `sptr2.GetPtr()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165) **return_statement** `return sptr1.GetPtr() <= sptr2.GetPtr();`

### operator> — [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166)

`bool operator>(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166) **binary_expression** `sptr1.GetPtr() > sptr2.GetPtr()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166) **call_expression** `sptr1.GetPtr()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166) **call_expression** `sptr2.GetPtr()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166) **return_statement** `return sptr1.GetPtr() > sptr2.GetPtr();`

### operator>= — [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167)

`bool operator>=(const CBaseSmartPtr& sptr1, const CBaseSmartPtr& sptr2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167) **binary_expression** `sptr1.GetPtr() >= sptr2.GetPtr()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167) **call_expression** `sptr1.GetPtr()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167) **call_expression** `sptr2.GetPtr()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167) **return_statement** `return sptr1.GetPtr() >= sptr2.GetPtr();`

### CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator= — [L171–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L171-L176)

`const CBaseSmartPtr<TYPE, TRAITS, ENGINE>& CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator=(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L173) **call_expression** `Release()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L174) **call_expression** `Assign(ptr)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L175) **return_statement** `return *this;`

### CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator= — [L179–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L179-L187)

`const CBaseSmartPtr<TYPE, TRAITS, ENGINE>& CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator=(const CBaseSmartPtr& sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L181) **binary_expression** `this != &sptr`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L181) **if_statement** `if (this != &sptr)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L183) **call_expression** `Release()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L184) **call_expression** `Assign(sptr)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L186) **return_statement** `return *this;`

### CSmartPtr — [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L195)

`CSmartPtr(void) : CBaseClass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSmartPtr — [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L196)

`explicit CSmartPtr(TYPE* ptr) : CBaseClass(ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSmartPtr — [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L197)

`CSmartPtr(const CSmartPtr& sptr) : CBaseClass(sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator= — [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L198)

`const CSmartPtr& operator=(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L198) **call_expression** `CBaseClass::operator=(ptr)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L198) **return_statement** `return *this;`

### operator= — [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L199)

`const CSmartPtr& operator=(const CSmartPtr& sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L199) **call_expression** `CBaseClass::operator=(sptr)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L199) **return_statement** `return *this;`

### CSmartArray — [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L210)

`CSmartArray(void) : CBaseClass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSmartArray — [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L211)

`explicit CSmartArray(TYPE* ptr) : CBaseClass(ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CSmartArray — [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L212)

`CSmartArray(const CSmartArray& sptr) : CBaseClass(sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator= — [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L213)

`const CSmartArray& operator=(TYPE* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L213) **call_expression** `CBaseClass::operator=(ptr)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L213) **return_statement** `return *this;`

### operator= — [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L214)

`const CSmartArray& operator=(const CSmartArray& sptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L214) **call_expression** `CBaseClass::operator=(sptr)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L214) **return_statement** `return *this;`

### operator[] — [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215)

`TYPE& operator[](INT_PTR index) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) **binary_expression** `GetPtr() != NULL`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) **binary_expression** `index >= 0`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) **call_expression** `GetPtr()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) **call_expression** `_ASSERTE(GetPtr() != NULL)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) **call_expression** `_ASSERTE(index >= 0)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215) **return_statement** `return GetPtr()[index];`

## Call-name cross-reference candidates
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L150), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L151), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L152), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L174), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L184)
- [`Destroy`](../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L67), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L138)
- [`GetPtr`](../../symbols/b1.md#sym-b19b980a517dc20c423d1f3084c7d4aeae5a2798): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L159), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L160), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L162), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L163), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L164), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L165), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L167), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215)
- [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L153), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L173), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L183)
- [`_ASSERTE`](../../symbols/6a.md#sym-6ad00fc48b4947efa21f10cca3c49c9fdb7623ec): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L80), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L123), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L132), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L137), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L157), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L158), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L215)
- [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L198), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L199), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L213), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L214)

## Lexical fallback (review macro or parser coverage)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L34) `void Assign(TYPE* ptr);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L39) `TYPE* m_ptr;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L40) `mutable const CPtrLinkEngine* m_pPrev;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L41) `mutable const CPtrLinkEngine* m_pNext;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L45) `void CPtrLinkEngine<TYPE, TRAITS>::Assign(TYPE* ptr)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L69) `else`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L81) `void Assign(TYPE* ptr);`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L89) `CPtrData(TYPE* ptr);`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L91) `TYPE* m_ptr;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L94) `CPtrData* m_pData;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L105) `inline CPtrRefEngine<TYPE, TRAITS>::CPtrData::CPtrData(TYPE* ptr)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L115) `void CPtrRefEngine<TYPE, TRAITS>::Assign(TYPE* ptr)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L141) `else`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L154) `const CBaseSmartPtr& operator=(TYPE* ptr);`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L171) `const CBaseSmartPtr<TYPE, TRAITS, ENGINE>& CBaseSmartPtr<TYPE, TRAITS, ENGINE>::operator=(TYPE* ptr)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L191) `template <typename TYPE, class ENGINE = CPtrRefEngine<TYPE, CPtrTraits> >`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L196) `explicit CSmartPtr(TYPE* ptr) : CBaseClass(ptr) { }`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L206) `template <typename TYPE, class ENGINE = CPtrRefEngine<TYPE, CArrayTraits> >`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h#L211) `explicit CSmartArray(TYPE* ptr) : CBaseClass(ptr) { }`
