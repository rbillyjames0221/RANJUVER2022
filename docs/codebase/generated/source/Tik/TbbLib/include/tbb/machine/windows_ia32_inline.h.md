# RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h)

- Encoding: `utf-8-sig`; lines: 176
- Parsed function definitions: 5; syntax errors: 21
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L32) `windows.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L35-L36) **preproc_def** `#define __TBB_WORDSIZE 4`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L36-L37) **preproc_def** `#define __TBB_BIG_ENDIAN 0`
- [L38–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L38-L78) **preproc_function_def** `#define DEFINE_ATOMICS(S,T,A,C) \ static inline T __TBB_machine_cmpswp##S ( volatile void * ptr, T value, T comparand ) { \ T result; \ T *p = (T *)ptr; \ __asm \ { \ __asm mov edx, p \ __asm mov C , value \ __asm mov A , comparand \ __asm lock cmpxchg [edx], C \ __asm mov result, A \ } \ return result; \ } \ \ static inline T __TBB_machine_fetchadd##S ( volatile void * ptr, T addend ) { \ T result; \ T *p = (T *)ptr; \ __asm \ { \ __asm mov edx, p \ __asm mov A, addend \ __asm lock xadd [edx], A \ __asm mov result, A \ } \ return result; \ }\ \ static inline T __TBB_machine_fetchstore##S ( volatile void * ptr, T value ) { \ T result; \ T *p = (T *)ptr; \ __asm \ { \ __asm mov edx, p \ __asm mov A, value \ __asm lock xchg [edx], A \ __asm mov result, A \ } \ return result; \ }`
- [L134–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L134-L135) **preproc_function_def** `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L135–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L135-L136) **preproc_function_def** `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L136–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L136-L137) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L137–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L137-L138) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L138–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L138-L139) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L140–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L140-L141) **preproc_function_def** `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L141–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L141-L142) **preproc_function_def** `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L142–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L142-L143) **preproc_function_def** `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L144–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L144-L145) **preproc_function_def** `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd4(P,V)`
- [L146–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L146-L147) **preproc_function_def** `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L147–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L147-L148) **preproc_function_def** `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L148–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L148-L149) **preproc_function_def** `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L150–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L150-L151) **preproc_function_def** `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore4(P,V)`
- [L156–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L156-L157) **preproc_function_def** `#define __TBB_AtomicOR(P,V) __TBB_machine_OR(P,V)`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L159-L160) **preproc_function_def** `#define __TBB_Yield() Sleep(0)`
- [L160–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L160-L161) **preproc_function_def** `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L161–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L161-L162) **preproc_function_def** `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L163–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L163-L164) **preproc_def** `#define __TBB_cpuid`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L31) `#endif`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L35) `#define __TBB_WORDSIZE 4`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L36) `#define __TBB_BIG_ENDIAN 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L38) `#define DEFINE_ATOMICS(S,T,A,C) \`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L134) `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L135) `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L136) `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L137) `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L138) `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L140) `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L141) `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L142) `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L143) `#undef __TBB_FetchAndAdd8`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L144) `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd4(P,V)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L146) `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L147) `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L148) `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L149) `#undef __TBB_FetchAndStore8`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L150) `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore4(P,V)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L153) `#undef __TBB_Store8`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L154) `#undef __TBB_Load8`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L156) `#define __TBB_AtomicOR(P,V) __TBB_machine_OR(P,V)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L159) `#define __TBB_Yield() Sleep(0)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L160) `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L161) `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L163) `#define __TBB_cpuid`

## Function list
- [L83–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L83-L100) `static inline __int64 __TBB_machine_cmpswp8 (volatile void *ptr, __int64 value, __int64 comparand )` → [`__TBB_machine_cmpswp8`](../../../../../../symbols/7c.md#sym-7c2ab6cd23d04e0c0c7f7559a3e33cef7faf3b42)
- [L103–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L103-L111) `static inline __int32 __TBB_machine_lg( unsigned __int64 i )` → [`__TBB_machine_lg`](../../../../../../symbols/ba.md#sym-ba1074b5030a238d69509dc92a42215aa6f1a534)
- [L113–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L113-L120) `static inline void __TBB_machine_OR( volatile void *operand, unsigned __int32 addend )` → [`__TBB_machine_OR`](../../../../../../symbols/76.md#sym-76b0fa3fa21337bec1211142db1d828c14533c0e)
- [L122–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L122-L132) `static inline void __TBB_machine_pause (__int32 delay )` → [`__TBB_machine_pause`](../../../../../../symbols/42.md#sym-426d8b232d8df5d406c6dc47168efae089e7ba41)
- [L164–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L164-L175) `static inline void __TBB_x86_cpuid( __int32 buffer[4], __int32 mode )` → [`__TBB_x86_cpuid`](../../../../../../symbols/0e.md#sym-0e45c268a4ecd2a762f571d31b410023e28a90ca)

### __TBB_machine_cmpswp8 — [L83–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L83-L100)

`static inline __int64 __TBB_machine_cmpswp8 (volatile void *ptr, __int64 value, __int64 comparand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L84) **init_declarator** `comparand_lo = comparand`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L85) **binary_expression** `comparand>>32`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L85) **init_declarator** `comparand_hi = comparand>>32`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L86) **init_declarator** `value_lo = value`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L87) **binary_expression** `value>>32`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L87) **init_declarator** `value_hi = value>>32`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L89) **cast_expression** `(__int64 *)ptr`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L89) **init_declarator** `*p = (__int64 *)ptr`

### __TBB_machine_lg — [L103–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L103-L111)

`static inline __int32 __TBB_machine_lg( unsigned __int64 i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L110) **return_statement** `return j;`

### __TBB_machine_OR — [L113–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L113-L120)

`static inline void __TBB_machine_OR( volatile void *operand, unsigned __int32 addend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### __TBB_machine_pause — [L122–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L122-L132)

`static inline void __TBB_machine_pause (__int32 delay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### __TBB_x86_cpuid — [L164–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L164-L175)

`static inline void __TBB_x86_cpuid( __int32 buffer[4], __int32 mode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L170) **binary_expression** `edi+0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L171) **binary_expression** `edi+4`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L172) **binary_expression** `edi+8`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L173) **binary_expression** `edi+12`

## Global, member initializer and inline expression evidence
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L79) **call_expression** `DEFINE_ATOMICS(1, __int8, al, cl)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L80) **call_expression** `DEFINE_ATOMICS(2, __int16, ax, cx)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L81) **call_expression** `DEFINE_ATOMICS(4, __int32, eax, ecx)`

## Call-name cross-reference candidates
- [`DEFINE_ATOMICS`](../../../../../../symbols/30.md#sym-30a03912d6f515115a9c0a5ed50102c1ec250e6c): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L79), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L80), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L81)

## Lexical fallback (review macro or parser coverage)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L39) `static inline T __TBB_machine_cmpswp##S ( volatile void * ptr, T value, T comparand ) { \`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L41) `T *p = (T *)ptr; \`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L50) `return result; \`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L53) `static inline T __TBB_machine_fetchadd##S ( volatile void * ptr, T addend ) { \`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L55) `T *p = (T *)ptr; \`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L63) `return result; \`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L66) `static inline T __TBB_machine_fetchstore##S ( volatile void * ptr, T value ) { \`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L68) `T *p = (T *)ptr; \`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L76) `return result; \`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L83) `static inline __int64 __TBB_machine_cmpswp8 (volatile void *ptr, __int64 value, __int64 comparand ) {`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L113) `static inline void __TBB_machine_OR( volatile void *operand, unsigned __int32 addend ) {`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L128) `add eax, -1`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L131) `return;`

## Parser issue locations
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L92) ERROR
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L95) ERROR
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L96) ERROR
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L97) ERROR
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L98) ERROR
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L105) ERROR
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L108) ERROR
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L114) ERROR
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L117) ERROR
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L118) ERROR
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L125) ERROR
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L126) ERROR
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L128) ERROR
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L129) ERROR
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L131) ERROR
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L165) ERROR
- [L168–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L168-L169) ERROR
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L170) ERROR
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L170) ERROR
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L171) ERROR
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32_inline.h#L172) ERROR
