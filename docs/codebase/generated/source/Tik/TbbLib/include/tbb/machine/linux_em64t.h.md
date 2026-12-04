# RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h)

- Encoding: `utf-8-sig`; lines: 159
- Parsed function definitions: 6; syntax errors: 4
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L32) `stdint.h` — external/unresolved
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L34) `unistd.h` — external/unresolved
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L35) `sched.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L37-L38) **preproc_def** `#define __TBB_WORDSIZE 8`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L38-L39) **preproc_def** `#define __TBB_BIG_ENDIAN 0`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L55-L56) **preproc_def** `#define __TBB_load_with_acquire __TBB_load_with_acquire_via_explicit_fence`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L56-L57) **preproc_def** `#define __TBB_store_with_release __TBB_store_with_release_via_explicit_fence`
- [L58–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L58-L90) **preproc_function_def** `#define __MACHINE_DECL_ATOMICS(S,T,X) \ static inline T __TBB_machine_cmpswp##S (volatile void *ptr, T value, T comparand ) \ { \ T result; \ \ __asm__ __volatile__("<string>" X "<string>" \ : "<string>"(result), "<string>"(*(T *)ptr) \ : "<string>"(value), "<string>"(comparand) \ : "<string>"); \ return result; \ } \ \ static inline T __TBB_machine_fetchadd##S(volatile void *ptr, T addend) \ { \ T result; \ __asm__ __volatile__("<string>" X "<string>" \ : "<string>"(result),"<string>"(*(T *)ptr) \ : "<string>"(addend) \ : "<string>"); \ return result; \ } \ \ static inline T __TBB_machine_fetchstore##S(volatile void *ptr, T value) \ { \ T result; \ __asm__ __volatile__("<string>" X "<string>" \ : "<string>"(result),"<string>"(*(T *)ptr) \ : "<string>"(value) \ : "<string>"); \ return result; \ } \`
- [L114–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L114-L115) **preproc_function_def** `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L115–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L115-L116) **preproc_function_def** `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L116–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L116-L117) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L117–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L117-L118) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L118–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L118-L119) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L120–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L120-L121) **preproc_function_def** `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L121-L122) **preproc_function_def** `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L122–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L122-L123) **preproc_function_def** `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L123–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L123-L124) **preproc_function_def** `#define __TBB_FetchAndAdd8(P,V) __TBB_machine_fetchadd8(P,V)`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L124-L125) **preproc_function_def** `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd8(P,V)`
- [L126–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L126-L127) **preproc_function_def** `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L127–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L127-L128) **preproc_function_def** `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L128–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L128-L129) **preproc_function_def** `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L129–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L129-L130) **preproc_function_def** `#define __TBB_FetchAndStore8(P,V) __TBB_machine_fetchstore8(P,V)`
- [L130–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L130-L131) **preproc_function_def** `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore8(P,V)`
- [L132–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L132-L133) **preproc_function_def** `#define __TBB_Store8(P,V) (*P = V)`
- [L133–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L133-L134) **preproc_function_def** `#define __TBB_Load8(P) (*P)`
- [L135–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L135-L136) **preproc_function_def** `#define __TBB_AtomicOR(P,V) __TBB_machine_or(P,V)`
- [L138–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L138-L139) **preproc_function_def** `#define __TBB_Yield() sched_yield()`
- [L139–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L139-L140) **preproc_function_def** `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L140–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L140-L141) **preproc_function_def** `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L143–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L143-L144) **preproc_function_def** `#define __TBB_FetchAndAddWrelease(P,V) __TBB_FetchAndAddW(P,V)`
- [L144–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L144-L145) **preproc_function_def** `#define __TBB_FetchAndIncrementWacquire(P) __TBB_FetchAndAddW(P,1)`
- [L145–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L145-L146) **preproc_function_def** `#define __TBB_FetchAndDecrementWrelease(P) __TBB_FetchAndAddW(P,-1)`
- [L151–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L151-L152) **preproc_def** `#define __TBB_cpuid`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L31) `#endif`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L37) `#define __TBB_WORDSIZE 8`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L38) `#define __TBB_BIG_ENDIAN 0`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L55) `#define __TBB_load_with_acquire __TBB_load_with_acquire_via_explicit_fence`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L56) `#define __TBB_store_with_release __TBB_store_with_release_via_explicit_fence`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L58) `#define __MACHINE_DECL_ATOMICS(S,T,X) \`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L114) `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L115) `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L116) `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L117) `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L118) `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L120) `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L121) `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L122) `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L123) `#define __TBB_FetchAndAdd8(P,V) __TBB_machine_fetchadd8(P,V)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L124) `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd8(P,V)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L126) `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L127) `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L128) `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L129) `#define __TBB_FetchAndStore8(P,V) __TBB_machine_fetchstore8(P,V)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L130) `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore8(P,V)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L132) `#define __TBB_Store8(P,V) (*P = V)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L133) `#define __TBB_Load8(P) (*P)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L135) `#define __TBB_AtomicOR(P,V) __TBB_machine_or(P,V)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L138) `#define __TBB_Yield() sched_yield()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L139) `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L140) `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L143) `#define __TBB_FetchAndAddWrelease(P,V) __TBB_FetchAndAddW(P,V)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L144) `#define __TBB_FetchAndIncrementWacquire(P) __TBB_FetchAndAddW(P,1)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L145) `#define __TBB_FetchAndDecrementWrelease(P) __TBB_FetchAndAddW(P,-1)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L148) `#undef __TBB_TryLockByte`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L149) `#undef __TBB_LockByte`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L151) `#define __TBB_cpuid`

## Function list
- [L42–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L42-L46) `inline T __TBB_load_with_acquire_via_explicit_fence(const volatile T& location)` → [`__TBB_load_with_acquire_via_explicit_fence`](../../../../../../symbols/b0.md#sym-b0b7193141568b1e3fc90940f88e8926fafb7641)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L50-L53) `inline void __TBB_store_with_release_via_explicit_fence(volatile T& location, V value)` → [`__TBB_store_with_release_via_explicit_fence`](../../../../../../symbols/e8.md#sym-e826aee0faf04dad622fb05a51e0bf4ad39644f0)
- [L95–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L95-L99) `static inline int64_t __TBB_machine_lg( uint64_t x )` → [`__TBB_machine_lg`](../../../../../../symbols/ba.md#sym-ba1074b5030a238d69509dc92a42215aa6f1a534)
- [L101–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L101-L103) `static inline void __TBB_machine_or( volatile void *ptr, uint64_t addend )` → [`__TBB_machine_or`](../../../../../../symbols/21.md#sym-210ee7a675d3e79c2197445f6253e941479f04d2)
- [L105–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L105-L110) `static inline void __TBB_machine_pause( int32_t delay )` → [`__TBB_machine_pause`](../../../../../../symbols/42.md#sym-426d8b232d8df5d406c6dc47168efae089e7ba41)
- [L152–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L152-L158) `static inline void __TBB_x86_cpuid( int32_t buffer[4], int32_t mode )` → [`__TBB_x86_cpuid`](../../../../../../symbols/0e.md#sym-0e45c268a4ecd2a762f571d31b410023e28a90ca)

### __TBB_load_with_acquire_via_explicit_fence — [L42–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L42-L46)

`inline T __TBB_load_with_acquire_via_explicit_fence(const volatile T& location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L43) **init_declarator** `tmp = location`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L45) **return_statement** `return tmp;`

### __TBB_store_with_release_via_explicit_fence — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L50-L53)

`inline void __TBB_store_with_release_via_explicit_fence(volatile T& location, V value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L52) **assignment_expression** `location = value`

### __TBB_machine_lg — [L95–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L95-L99)

`static inline int64_t __TBB_machine_lg( uint64_t x )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L98) **return_statement** `return j;`

### __TBB_machine_or — [L101–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L101-L103)

`static inline void __TBB_machine_or( volatile void *ptr, uint64_t addend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L102) **cast_expression** `(uint64_t *)ptr`

### __TBB_machine_pause — [L105–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L105-L110)

`static inline void __TBB_machine_pause( int32_t delay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L106) **binary_expression** `i < delay`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L106) **for_statement** `for (int32_t i = 0; i < delay; i++)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L106) **init_declarator** `i = 0`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L106) **update_expression** `i++`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L109) **return_statement** `return;`

### __TBB_x86_cpuid — [L152–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L152-L158)

`static inline void __TBB_x86_cpuid( int32_t buffer[4], int32_t mode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L90) **call_expression** `__MACHINE_DECL_ATOMICS(1,int8_t,"<string>")`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L91) **call_expression** `__MACHINE_DECL_ATOMICS(2,int16_t,"<string>")`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L92) **call_expression** `__MACHINE_DECL_ATOMICS(4,int32_t,"<string>")`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L93) **call_expression** `__MACHINE_DECL_ATOMICS(8,int64_t,"<string>")`

## Call-name cross-reference candidates
- [`__MACHINE_DECL_ATOMICS`](../../../../../../symbols/42.md#sym-42acecf4a3624873e0c8ba20094bf468fc1448f8): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L93)

## Lexical fallback (review macro or parser coverage)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L59) `static inline T __TBB_machine_cmpswp##S (volatile void *ptr, T value, T comparand ) \`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L64) `: "<string>"(result), "<string>"(*(T *)ptr) \`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L67) `return result; \`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L70) `static inline T __TBB_machine_fetchadd##S(volatile void *ptr, T addend) \`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L74) `: "<string>"(result),"<string>"(*(T *)ptr) \`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L77) `return result; \`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L80) `static inline T __TBB_machine_fetchstore##S(volatile void *ptr, T value) \`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L84) `: "<string>"(result),"<string>"(*(T *)ptr) \`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L87) `return result; \`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L101) `static inline void __TBB_machine_or( volatile void *ptr, uint64_t addend ) {`

## Parser issue locations
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L90) ERROR
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L91) ERROR
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L92) ERROR
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_em64t.h#L93) ERROR
