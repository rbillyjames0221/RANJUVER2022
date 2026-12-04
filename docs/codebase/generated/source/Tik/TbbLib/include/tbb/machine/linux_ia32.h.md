# RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h)

- Encoding: `utf-8-sig`; lines: 224
- Parsed function definitions: 13; syntax errors: 3
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L32) `stdint.h` — external/unresolved
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L34) `unistd.h` — external/unresolved
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L35) `sched.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L37-L38) **preproc_def** `#define __TBB_WORDSIZE 4`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L38-L39) **preproc_def** `#define __TBB_BIG_ENDIAN 0`
- [L41–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L41-L73) **preproc_function_def** `#define __MACHINE_DECL_ATOMICS(S,T,X) \ static inline T __TBB_machine_cmpswp##S (volatile void *ptr, T value, T comparand ) \ { \ T result; \ \ __asm__ __volatile__("<string>" X "<string>" \ : "<string>"(result), "<string>"(*(T *)ptr) \ : "<string>"(value), "<string>"(comparand) \ : "<string>"); \ return result; \ } \ \ static inline T __TBB_machine_fetchadd##S(volatile void *ptr, T addend) \ { \ T result; \ __asm__ __volatile__("<string>" X "<string>" \ : "<string>"(result), "<string>"(*(T *)ptr) \ : "<string>"(addend) \ : "<string>"); \ return result; \ } \ \ static inline T __TBB_machine_fetchstore##S(volatile void *ptr, T value) \ { \ T result; \ __asm__ __volatile__("<string>" X "<string>" \ : "<string>"(result), "<string>"(*(T *)ptr) \ : "<string>"(value) \ : "<string>"); \ return result; \ } \`
- [L128–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L128-L139) **struct_specifier** `__TBB_machine_load_store`
- [L142–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L142-L153) **struct_specifier** `__TBB_machine_load_store<T,8>`
- [L165–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L165-L166) **preproc_function_def** `#define __TBB_load_with_acquire(L) __TBB_machine_load_with_acquire((L))`
- [L166–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L166-L167) **preproc_function_def** `#define __TBB_store_with_release(L,V) __TBB_machine_store_with_release((L),(V))`
- [L170–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L170-L171) **preproc_function_def** `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L171–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L171-L172) **preproc_function_def** `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L172–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L172-L173) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L173–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L173-L174) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L174-L175) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L176–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L176-L177) **preproc_function_def** `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L177–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L177-L178) **preproc_function_def** `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L178-L179) **preproc_function_def** `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L179–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L179-L180) **preproc_function_def** `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd4(P,V)`
- [L181–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L181-L182) **preproc_function_def** `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L182–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L182-L183) **preproc_function_def** `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L183–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L183-L184) **preproc_function_def** `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L184–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L184-L185) **preproc_function_def** `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore4(P,V)`
- [L186–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L186-L187) **preproc_function_def** `#define __TBB_Store8(P,V) __TBB_machine_store8(P,V)`
- [L187–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L187-L188) **preproc_function_def** `#define __TBB_Load8(P) __TBB_machine_load8(P)`
- [L189–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L189-L190) **preproc_function_def** `#define __TBB_AtomicOR(P,V) __TBB_machine_or(P,V)`
- [L197–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L197-L198) **preproc_function_def** `#define __TBB_Yield() sched_yield()`
- [L198–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L198-L199) **preproc_function_def** `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L199–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L199-L200) **preproc_function_def** `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L202–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L202-L203) **preproc_function_def** `#define __TBB_FetchAndAddWrelease(P,V) __TBB_FetchAndAddW(P,V)`
- [L203–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L203-L204) **preproc_function_def** `#define __TBB_FetchAndIncrementWacquire(P) __TBB_FetchAndAddW(P,1)`
- [L204–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L204-L205) **preproc_function_def** `#define __TBB_FetchAndDecrementWrelease(P) __TBB_FetchAndAddW(P,-1)`
- [L210–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L210-L211) **preproc_def** `#define __TBB_cpuid`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L31) `#endif`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L37) `#define __TBB_WORDSIZE 4`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L38) `#define __TBB_BIG_ENDIAN 0`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L41) `#define __MACHINE_DECL_ATOMICS(S,T,X) \`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L165) `#define __TBB_load_with_acquire(L) __TBB_machine_load_with_acquire((L))`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L166) `#define __TBB_store_with_release(L,V) __TBB_machine_store_with_release((L),(V))`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L170) `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L171) `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L172) `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L173) `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L174) `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L176) `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L177) `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L178) `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L179) `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd4(P,V)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L181) `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L182) `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L183) `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L184) `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore4(P,V)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L186) `#define __TBB_Store8(P,V) __TBB_machine_store8(P,V)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L187) `#define __TBB_Load8(P) __TBB_machine_load8(P)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L189) `#define __TBB_AtomicOR(P,V) __TBB_machine_or(P,V)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L193) `#undef __TBB_FetchAndAdd8`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L194) `#undef __TBB_FetchAndStore8`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L197) `#define __TBB_Yield() sched_yield()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L198) `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L199) `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L202) `#define __TBB_FetchAndAddWrelease(P,V) __TBB_FetchAndAddW(P,V)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L203) `#define __TBB_FetchAndIncrementWacquire(P) __TBB_FetchAndAddW(P,1)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L204) `#define __TBB_FetchAndDecrementWrelease(P) __TBB_FetchAndAddW(P,-1)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L207) `#undef __TBB_TryLockByte`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L208) `#undef __TBB_LockByte`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L210) `#define __TBB_cpuid`

## Function list
- [L77–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L77-L96) `static int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )` → [`__TBB_machine_cmpswp8`](../../../../../../symbols/7c.md#sym-7c2ab6cd23d04e0c0c7f7559a3e33cef7faf3b42)
- [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L98-L102) `static inline int32_t __TBB_machine_lg( uint32_t x )` → [`__TBB_machine_lg`](../../../../../../symbols/ba.md#sym-ba1074b5030a238d69509dc92a42215aa6f1a534)
- [L104–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L104-L106) `static inline void __TBB_machine_or( volatile void *ptr, uint32_t addend )` → [`__TBB_machine_or`](../../../../../../symbols/21.md#sym-210ee7a675d3e79c2197445f6253e941479f04d2)
- [L108–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L108-L113) `static inline void __TBB_machine_pause( int32_t delay )` → [`__TBB_machine_pause`](../../../../../../symbols/42.md#sym-426d8b232d8df5d406c6dc47168efae089e7ba41)
- [L115–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L115-L120) `static inline int64_t __TBB_machine_load8 (const volatile void *ptr)` → [`__TBB_machine_load8`](../../../../../../symbols/48.md#sym-48b341b678836e8468566aee2b9faa9779c0a65b)
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L122-L125) `static inline void __TBB_machine_store8 (volatile void *ptr, int64_t value)` → [`__TBB_machine_store8`](../../../../../../symbols/74.md#sym-7402140c5f0f0b659d682921099a0beabd63bd1c)
- [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L129-L133) `static inline T load_with_acquire(const volatile T& location)` → [`load_with_acquire`](../../../../../../symbols/30.md#sym-3089316fd8fac1ddb59b1cc15d78081cf338e7df)
- [L135–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L135-L138) `static inline void store_with_release(volatile T &location, T value)` → [`store_with_release`](../../../../../../symbols/71.md#sym-713f208a650b18842bfdac686d90d3f290ede976)
- [L143–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L143-L147) `static inline T load_with_acquire(const volatile T& location)` → [`load_with_acquire`](../../../../../../symbols/30.md#sym-3089316fd8fac1ddb59b1cc15d78081cf338e7df)
- [L149–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L149-L152) `static inline void store_with_release(volatile T &location, T value)` → [`store_with_release`](../../../../../../symbols/71.md#sym-713f208a650b18842bfdac686d90d3f290ede976)
- [L156–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L156-L158) `inline T __TBB_machine_load_with_acquire(const volatile T &location)` → [`__TBB_machine_load_with_acquire`](../../../../../../symbols/c1.md#sym-c1be97037950700b928432a34b8f74b89667a1e5)
- [L161–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L161-L163) `inline void __TBB_machine_store_with_release(volatile T &location, V value)` → [`__TBB_machine_store_with_release`](../../../../../../symbols/83.md#sym-8381b4a4d1f24134c007a4b5bb275c09f43e54c9)
- [L211–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L211-L223) `static inline void __TBB_x86_cpuid( int32_t buffer[4], int32_t mode )` → [`__TBB_x86_cpuid`](../../../../../../symbols/0e.md#sym-0e45c268a4ecd2a762f571d31b410023e28a90ca)

### __TBB_machine_cmpswp8 — [L77–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L77-L96)

`static int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L79) **cast_expression** `(int32_t)comparand`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L79) **init_declarator** `comparand_lo = (int32_t)comparand`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L80) **binary_expression** `(intptr_t)&comparand+sizeof(int32_t)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L80) **cast_expression** `(int32_t*)((intptr_t)&comparand+sizeof(int32_t))`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L80) **cast_expression** `(intptr_t)&comparand`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L80) **init_declarator** `comparand_hi = *(int32_t*)((intptr_t)&comparand+sizeof(int32_t))`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L80) **sizeof_expression** `sizeof(int32_t)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L89) **cast_expression** `(int64_t *)ptr`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L95) **return_statement** `return result;`

### __TBB_machine_lg — [L98–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L98-L102)

`static inline int32_t __TBB_machine_lg( uint32_t x )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L101) **return_statement** `return j;`

### __TBB_machine_or — [L104–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L104-L106)

`static inline void __TBB_machine_or( volatile void *ptr, uint32_t addend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L105) **cast_expression** `(uint32_t *)ptr`

### __TBB_machine_pause — [L108–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L108-L113)

`static inline void __TBB_machine_pause( int32_t delay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L109) **binary_expression** `i < delay`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L109) **for_statement** `for (int32_t i = 0; i < delay; i++)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L109) **init_declarator** `i = 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L109) **update_expression** `i++`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L112) **return_statement** `return;`

### __TBB_machine_load8 — [L115–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L115-L120)

`static inline int64_t __TBB_machine_load8 (const volatile void *ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L118) **cast_expression** `(uint64_t *)ptr`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L119) **return_statement** `return result;`

### __TBB_machine_store8 — [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L122-L125)

`static inline void __TBB_machine_store8 (volatile void *ptr, int64_t value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L124) **cast_expression** `(int64_t *)ptr`

### load_with_acquire — [L129–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L129-L133)

`static inline T load_with_acquire(const volatile T& location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L130) **init_declarator** `to_return = location`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L132) **return_statement** `return to_return;`

### store_with_release — [L135–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L135-L138)

`static inline void store_with_release(volatile T &location, T value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L137) **assignment_expression** `location = value`

### load_with_acquire — [L143–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L143-L147)

`static inline T load_with_acquire(const volatile T& location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L144) **call_expression** `__TBB_machine_load8((volatile void *)&location)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L144) **cast_expression** `(volatile void *)&location`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L144) **init_declarator** `to_return = __TBB_machine_load8((volatile void *)&location)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L146) **return_statement** `return to_return;`

### store_with_release — [L149–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L149-L152)

`static inline void store_with_release(volatile T &location, T value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L151) **call_expression** `__TBB_machine_store8((volatile void *)&location,(int64_t)value)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L151) **cast_expression** `(int64_t)value`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L151) **cast_expression** `(volatile void *)&location`

### __TBB_machine_load_with_acquire — [L156–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L156-L158)

`inline T __TBB_machine_load_with_acquire(const volatile T &location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L157) **call_expression** `__TBB_machine_load_store<T,sizeof(T)>::load_with_acquire(location)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L157) **return_statement** `return __TBB_machine_load_store<T,sizeof(T)>::load_with_acquire(location);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L157) **sizeof_expression** `sizeof(T)`

### __TBB_machine_store_with_release — [L161–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L161-L163)

`inline void __TBB_machine_store_with_release(volatile T &location, V value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L162) **call_expression** `__TBB_machine_load_store<T,sizeof(T)>::store_with_release(location,value)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L162) **sizeof_expression** `sizeof(T)`

### __TBB_x86_cpuid — [L211–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L211-L223)

`static inline void __TBB_x86_cpuid( int32_t buffer[4], int32_t mode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L73) **call_expression** `__MACHINE_DECL_ATOMICS(1,int8_t,"<string>")`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L74) **call_expression** `__MACHINE_DECL_ATOMICS(2,int16_t,"<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L75) **call_expression** `__MACHINE_DECL_ATOMICS(4,int32_t,"<string>")`

## Call-name cross-reference candidates
- [`__MACHINE_DECL_ATOMICS`](../../../../../../symbols/42.md#sym-42acecf4a3624873e0c8ba20094bf468fc1448f8): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L75)
- [`__TBB_machine_load8`](../../../../../../symbols/48.md#sym-48b341b678836e8468566aee2b9faa9779c0a65b): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L144)
- [`__TBB_machine_store8`](../../../../../../symbols/74.md#sym-7402140c5f0f0b659d682921099a0beabd63bd1c): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L151)
- [`load_with_acquire`](../../../../../../symbols/30.md#sym-3089316fd8fac1ddb59b1cc15d78081cf338e7df): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L157)
- [`store_with_release`](../../../../../../symbols/71.md#sym-713f208a650b18842bfdac686d90d3f290ede976): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L162)

## Lexical fallback (review macro or parser coverage)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L42) `static inline T __TBB_machine_cmpswp##S (volatile void *ptr, T value, T comparand ) \`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L47) `: "<string>"(result), "<string>"(*(T *)ptr) \`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L50) `return result; \`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L53) `static inline T __TBB_machine_fetchadd##S(volatile void *ptr, T addend) \`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L57) `: "<string>"(result), "<string>"(*(T *)ptr) \`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L60) `return result; \`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L63) `static inline T __TBB_machine_fetchstore##S(volatile void *ptr, T value) \`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L67) `: "<string>"(result), "<string>"(*(T *)ptr) \`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L70) `return result; \`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L77) `static int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L104) `static inline void __TBB_machine_or( volatile void *ptr, uint32_t addend ) {`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L115) `static inline int64_t __TBB_machine_load8 (const volatile void *ptr) {`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L122) `static inline void __TBB_machine_store8 (volatile void *ptr, int64_t value) {`

## Parser issue locations
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L73) ERROR
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L74) ERROR
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/linux_ia32.h#L75) ERROR
