# RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h)

- Encoding: `utf-8-sig`; lines: 149
- Parsed function definitions: 5; syntax errors: 8
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L32) `windows.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L36-L37) **preproc_function_def** `#define _ReadWriteBarrier() __asm { __asm nop }`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L38) **declaration** `void _ReadWriteBarrier();`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L42-L43) **preproc_def** `#define __TBB_WORDSIZE 8`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L43-L44) **preproc_def** `#define __TBB_BIG_ENDIAN 0`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L48) **declaration** `__int8 __TBB_machine_cmpswp1 (volatile void *ptr, __int8 value, __int8 comparand );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L49) **declaration** `__int8 __TBB_machine_fetchadd1 (volatile void *ptr, __int8 addend );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L50) **declaration** `__int8 __TBB_machine_fetchstore1 (volatile void *ptr, __int8 value );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L51) **declaration** `__int16 __TBB_machine_cmpswp2 (volatile void *ptr, __int16 value, __int16 comparand );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L52) **declaration** `__int16 __TBB_machine_fetchadd2 (volatile void *ptr, __int16 addend );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L53) **declaration** `__int16 __TBB_machine_fetchstore2 (volatile void *ptr, __int16 value );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L54) **declaration** `void __TBB_machine_pause (__int32 delay );`
- [L70–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L70-L71) **preproc_function_def** `#define __TBB_load_with_acquire(L) __TBB_machine_load_with_acquire((L))`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L71-L72) **preproc_function_def** `#define __TBB_store_with_release(L,V) __TBB_machine_store_with_release((L),(V))`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L75) **declaration** `unsigned char _BitScanReverse64( unsigned long* i, unsigned __int64 w );`
- [L98–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L98-L99) **preproc_function_def** `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L99–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L99-L100) **preproc_function_def** `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L100–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L100-L101) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) InterlockedCompareExchange( (LONG *) P , V , C )`
- [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L101-L102) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) InterlockedCompareExchange64( (LONGLONG *) P , V , C )`
- [L102–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L102-L103) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) InterlockedCompareExchange64( (LONGLONG *) P , V , C )`
- [L104–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L104-L105) **preproc_function_def** `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L105–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L105-L106) **preproc_function_def** `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L106–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L106-L107) **preproc_function_def** `#define __TBB_FetchAndAdd4(P,V) ( InterlockedAdd((LONG *) P , V ) - V )`
- [L107–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L107-L108) **preproc_function_def** `#define __TBB_FetchAndAdd8(P,V) ( InterlockedAdd64((LONGLONG *) P , V ) - V )`
- [L108–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L108-L109) **preproc_function_def** `#define __TBB_FetchAndAddW(P,V) ( InterlockedAdd64((LONGLONG *) P , V ) - V )`
- [L110–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L110-L111) **preproc_function_def** `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L111–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L111-L112) **preproc_function_def** `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L112–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L112-L113) **preproc_function_def** `#define __TBB_FetchAndStore4(P,V) InterlockedExchange((LONG *) P , V )`
- [L113–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L113-L114) **preproc_function_def** `#define __TBB_FetchAndStore8(P,V) InterlockedExchange64((LONGLONG *) P , V )`
- [L114–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L114-L115) **preproc_function_def** `#define __TBB_FetchAndStoreW(P,V) InterlockedExchange64((LONGLONG *) P , V )`
- [L120–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L120-L121) **preproc_function_def** `#define __TBB_AtomicOR(P,V) __TBB_machine_OR(P,V)`
- [L123–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L123-L124) **preproc_function_def** `#define __TBB_Yield() Sleep(0)`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L124-L125) **preproc_function_def** `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L125–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L125-L126) **preproc_function_def** `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L128) **declaration** `void __cpuid( int cpuinfo[4], int mode );`
- [L132–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L132-L133) **preproc_def** `#define __TBB_cpuid`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L31) `#endif`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L35) `#if defined(__INTEL_COMPILER)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L36) `#define _ReadWriteBarrier() __asm { __asm nop }`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L37) `#elif _MSC_VER >= 1300`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L40) `#endif`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L42) `#define __TBB_WORDSIZE 8`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L43) `#define __TBB_BIG_ENDIAN 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L70) `#define __TBB_load_with_acquire(L) __TBB_machine_load_with_acquire((L))`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L71) `#define __TBB_store_with_release(L,V) __TBB_machine_store_with_release((L),(V))`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L74) `#if !__INTEL_COMPILER`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L77) `#endif`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L80) `#if __INTEL_COMPILER`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L87) `#else`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L90) `#endif`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L98) `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L99) `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L100) `#define __TBB_CompareAndSwap4(P,V,C) InterlockedCompareExchange( (LONG *) P , V , C )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L101) `#define __TBB_CompareAndSwap8(P,V,C) InterlockedCompareExchange64( (LONGLONG *) P , V , C )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L102) `#define __TBB_CompareAndSwapW(P,V,C) InterlockedCompareExchange64( (LONGLONG *) P , V , C )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L104) `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L105) `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L106) `#define __TBB_FetchAndAdd4(P,V) ( InterlockedAdd((LONG *) P , V ) - V )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L107) `#define __TBB_FetchAndAdd8(P,V) ( InterlockedAdd64((LONGLONG *) P , V ) - V )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L108) `#define __TBB_FetchAndAddW(P,V) ( InterlockedAdd64((LONGLONG *) P , V ) - V )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L110) `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L111) `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L112) `#define __TBB_FetchAndStore4(P,V) InterlockedExchange((LONG *) P , V )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L113) `#define __TBB_FetchAndStore8(P,V) InterlockedExchange64((LONGLONG *) P , V )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L114) `#define __TBB_FetchAndStoreW(P,V) InterlockedExchange64((LONGLONG *) P , V )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L117) `#undef __TBB_Store8`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L118) `#undef __TBB_Load8`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L120) `#define __TBB_AtomicOR(P,V) __TBB_machine_OR(P,V)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L123) `#define __TBB_Yield() Sleep(0)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L124) `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L125) `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L127) `#if !__INTEL_COMPILER`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L130) `#endif`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L132) `#define __TBB_cpuid`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L134) `#if __INTEL_COMPILER`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L145) `#else`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L147) `#endif`

## Function list
- [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L58-L62) `static inline T __TBB_machine_load_with_acquire(const volatile T& location)` → [`__TBB_machine_load_with_acquire`](../../../../../../symbols/c1.md#sym-c1be97037950700b928432a34b8f74b89667a1e5)
- [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L65-L68) `static inline void __TBB_machine_store_with_release(volatile T &location, V value)` → [`__TBB_machine_store_with_release`](../../../../../../symbols/83.md#sym-8381b4a4d1f24134c007a4b5bb275c09f43e54c9)
- [L79–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L79-L92) `inline __int64 __TBB_machine_lg( unsigned __int64 i )` → [`__TBB_machine_lg`](../../../../../../symbols/ba.md#sym-ba1074b5030a238d69509dc92a42215aa6f1a534)
- [L94–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L94-L96) `inline void __TBB_machine_OR( volatile void *operand, uintptr_t addend )` → [`__TBB_machine_OR`](../../../../../../symbols/76.md#sym-76b0fa3fa21337bec1211142db1d828c14533c0e)
- [L133–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L133-L148) `inline void __TBB_x86_cpuid( __int32 buffer[4], __int32 mode )` → [`__TBB_x86_cpuid`](../../../../../../symbols/0e.md#sym-0e45c268a4ecd2a762f571d31b410023e28a90ca)

### __TBB_machine_load_with_acquire — [L58–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L58-L62)

`static inline T __TBB_machine_load_with_acquire(const volatile T& location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L59) **init_declarator** `to_return = location`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L60) **call_expression** `_ReadWriteBarrier()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L61) **return_statement** `return to_return;`

### __TBB_machine_store_with_release — [L65–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L65-L68)

`static inline void __TBB_machine_store_with_release(volatile T &location, V value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L66) **call_expression** `_ReadWriteBarrier()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L67) **assignment_expression** `location = value`

### __TBB_machine_lg — [L79–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L79-L92)

`inline __int64 __TBB_machine_lg( unsigned __int64 i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L89) **call_expression** `_BitScanReverse64( &j, i )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L91) **return_statement** `return j;`

### __TBB_machine_OR — [L94–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L94-L96)

`inline void __TBB_machine_OR( volatile void *operand, uintptr_t addend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L95) **call_expression** `InterlockedOr64((LONGLONG *)operand, addend)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L95) **cast_expression** `(LONGLONG *)operand`

### __TBB_x86_cpuid — [L133–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L133-L148)

`inline void __TBB_x86_cpuid( __int32 buffer[4], __int32 mode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L140) **binary_expression** `rdi+0`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L141) **binary_expression** `rdi+4`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L142) **binary_expression** `rdi+8`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L143) **binary_expression** `rdi+12`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L146) **call_expression** `__cpuid(buffer, mode)`

## Global, member initializer and inline expression evidence
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L37) **binary_expression** `_MSC_VER >= 1300`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L74) **unary_expression** `!__INTEL_COMPILER`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L127) **unary_expression** `!__INTEL_COMPILER`

## Call-name cross-reference candidates
- [`InterlockedOr64`](../../../../../../symbols/76.md#sym-769070e5ff119b898f55585d472c0d481a97be87): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L95)
- [`_BitScanReverse64`](../../../../../../symbols/83.md#sym-8308149c2a4ac6ba5580ec3bf89d062e4d23fe28): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L89)
- [`_ReadWriteBarrier`](../../../../../../symbols/c2.md#sym-c2bde6671b459718eae17bb5f9acbf29dbd8d385): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L60), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L66)
- [`__cpuid`](../../../../../../symbols/f9.md#sym-f98cb455ce62b72ccea8a75e3901640211612fa4): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L146)

## Lexical fallback (review macro or parser coverage)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L48) `__int8 __TBB_machine_cmpswp1 (volatile void *ptr, __int8 value, __int8 comparand );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L49) `__int8 __TBB_machine_fetchadd1 (volatile void *ptr, __int8 addend );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L50) `__int8 __TBB_machine_fetchstore1 (volatile void *ptr, __int8 value );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L51) `__int16 __TBB_machine_cmpswp2 (volatile void *ptr, __int16 value, __int16 comparand );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L52) `__int16 __TBB_machine_fetchadd2 (volatile void *ptr, __int16 addend );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L53) `__int16 __TBB_machine_fetchstore2 (volatile void *ptr, __int16 value );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L75) `extern "<string>" unsigned char _BitScanReverse64( unsigned long* i, unsigned __int64 w );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L94) `inline void __TBB_machine_OR( volatile void *operand, uintptr_t addend ) {`

## Parser issue locations
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L82) ERROR
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L85) ERROR
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L135) ERROR
- [L138–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L138-L139) ERROR
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L140) ERROR
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L140) ERROR
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L141) ERROR
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_em64t.h#L142) ERROR
