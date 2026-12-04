# RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h)

- Encoding: `utf-8-sig`; lines: 221
- Parsed function definitions: 10; syntax errors: 16
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L32) `windows.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L37) **declaration** `void _ReadWriteBarrier();`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L42-L43) **preproc_def** `#define __TBB_WORDSIZE 4`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L43-L44) **preproc_def** `#define __TBB_BIG_ENDIAN 0`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L46) **declaration** `__int64 __TBB_machine_cmpswp8 (volatile void *ptr, __int64 value, __int64 comparand );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L47) **declaration** `__int64 __TBB_machine_fetchadd8 (volatile void *ptr, __int64 addend );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L48) **declaration** `__int64 __TBB_machine_fetchstore8 (volatile void *ptr, __int64 value );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L49) **declaration** `void __TBB_machine_store8 (volatile void *ptr, __int64 value );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L50) **declaration** `__int64 __TBB_machine_load8 (const volatile void *ptr);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L51) **declaration** `bool __TBB_machine_trylockbyte ( volatile unsigned char& flag );`
- [L55–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L55-L72) **struct_specifier** `__TBB_machine_load_store`
- [L75–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L75-L83) **struct_specifier** `__TBB_machine_load_store<T,8>`
- [L95–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L95-L96) **preproc_function_def** `#define __TBB_load_with_acquire(L) __TBB_machine_load_with_acquire((L))`
- [L96–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L96-L97) **preproc_function_def** `#define __TBB_store_with_release(L,V) __TBB_machine_store_with_release((L),(V))`
- [L99–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L99-L142) **preproc_function_def** `#define DEFINE_ATOMICS(S,T,A,C) \ static inline T __TBB_machine_cmpswp##S ( volatile void * ptr, T value, T comparand ) { \ T result; \ volatile T *p = (T *)ptr; \ __asm \ { \ __asm mov edx, p \ __asm mov C , value \ __asm mov A , comparand \ __asm lock cmpxchg [edx], C \ __asm mov result, A \ } \ __TBB_load_with_acquire(*(T *)ptr); \ return result; \ } \ \ static inline T __TBB_machine_fetchadd##S ( volatile void * ptr, T addend ) { \ T result; \ volatile T *p = (T *)ptr; \ __asm \ { \ __asm mov edx, p \ __asm mov A, addend \ __asm lock xadd [edx], A \ __asm mov result, A \ } \ __TBB_load_with_acquire(*(T *)ptr); \ return result; \ }\ \ static inline T __TBB_machine_fetchstore##S ( volatile void * ptr, T value ) { \ T result; \ volatile T *p = (T *)ptr; \ __asm \ { \ __asm mov edx, p \ __asm mov A, value \ __asm lock xchg [edx], A \ __asm mov result, A \ } \ __TBB_load_with_acquire(*(T *)ptr); \ return result; \ }`
- [L178–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L178-L179) **preproc_function_def** `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L179–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L179-L180) **preproc_function_def** `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L180–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L180-L181) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L181–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L181-L182) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L182–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L182-L183) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L184–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L184-L185) **preproc_function_def** `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L185–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L185-L186) **preproc_function_def** `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L186–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L186-L187) **preproc_function_def** `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L187–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L187-L188) **preproc_function_def** `#define __TBB_FetchAndAdd8(P,V) __TBB_machine_fetchadd8(P,V)`
- [L188–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L188-L189) **preproc_function_def** `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd4(P,V)`
- [L190–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L190-L191) **preproc_function_def** `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L191–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L191-L192) **preproc_function_def** `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L192–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L192-L193) **preproc_function_def** `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L193–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L193-L194) **preproc_function_def** `#define __TBB_FetchAndStore8(P,V) __TBB_machine_fetchstore8(P,V)`
- [L194–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L194-L195) **preproc_function_def** `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore4(P,V)`
- [L197–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L197-L198) **preproc_function_def** `#define __TBB_Store8(P,V) __TBB_machine_store8(P,V)`
- [L198–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L198-L199) **preproc_function_def** `#define __TBB_Load8(P) __TBB_machine_load8(P)`
- [L199–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L199-L200) **preproc_function_def** `#define __TBB_AtomicOR(P,V) __TBB_machine_OR(P,V)`
- [L202–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L202-L203) **preproc_function_def** `#define __TBB_Yield() Sleep(0)`
- [L203–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L203-L204) **preproc_function_def** `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L204–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L204-L205) **preproc_function_def** `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L206–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L206-L207) **preproc_function_def** `#define __TBB_TryLockByte(F) __TBB_machine_trylockbyte(F)`
- [L208–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L208-L209) **preproc_def** `#define __TBB_cpuid`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L31) `#endif`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L35) `#if !defined(__INTEL_COMPILER)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L36) `#if _MSC_VER >= 1300`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L39) `#endif`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L40) `#endif`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L42) `#define __TBB_WORDSIZE 4`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L43) `#define __TBB_BIG_ENDIAN 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L57) `#if !defined(__INTEL_COMPILER) && _MSC_VER >= 1300`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L61) `#else`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L63) `#endif`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L67) `#if !defined(__INTEL_COMPILER) && _MSC_VER >= 1300`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L69) `#endif`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L95) `#define __TBB_load_with_acquire(L) __TBB_machine_load_with_acquire((L))`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L96) `#define __TBB_store_with_release(L,V) __TBB_machine_store_with_release((L),(V))`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L99) `#define DEFINE_ATOMICS(S,T,A,C) \`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L178) `#define __TBB_CompareAndSwap1(P,V,C) __TBB_machine_cmpswp1(P,V,C)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L179) `#define __TBB_CompareAndSwap2(P,V,C) __TBB_machine_cmpswp2(P,V,C)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L180) `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L181) `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L182) `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L184) `#define __TBB_FetchAndAdd1(P,V) __TBB_machine_fetchadd1(P,V)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L185) `#define __TBB_FetchAndAdd2(P,V) __TBB_machine_fetchadd2(P,V)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L186) `#define __TBB_FetchAndAdd4(P,V) __TBB_machine_fetchadd4(P,V)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L187) `#define __TBB_FetchAndAdd8(P,V) __TBB_machine_fetchadd8(P,V)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L188) `#define __TBB_FetchAndAddW(P,V) __TBB_machine_fetchadd4(P,V)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L190) `#define __TBB_FetchAndStore1(P,V) __TBB_machine_fetchstore1(P,V)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L191) `#define __TBB_FetchAndStore2(P,V) __TBB_machine_fetchstore2(P,V)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L192) `#define __TBB_FetchAndStore4(P,V) __TBB_machine_fetchstore4(P,V)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L193) `#define __TBB_FetchAndStore8(P,V) __TBB_machine_fetchstore8(P,V)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L194) `#define __TBB_FetchAndStoreW(P,V) __TBB_machine_fetchstore4(P,V)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L197) `#define __TBB_Store8(P,V) __TBB_machine_store8(P,V)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L198) `#define __TBB_Load8(P) __TBB_machine_load8(P)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L199) `#define __TBB_AtomicOR(P,V) __TBB_machine_OR(P,V)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L202) `#define __TBB_Yield() Sleep(0)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L203) `#define __TBB_Pause(V) __TBB_machine_pause(V)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L204) `#define __TBB_Log2(V) __TBB_machine_lg(V)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L206) `#define __TBB_TryLockByte(F) __TBB_machine_trylockbyte(F)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L208) `#define __TBB_cpuid`

## Function list
- [L56–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L56-L64) `static inline T load_with_acquire(const volatile T& location)` → [`load_with_acquire`](../../../../../../symbols/30.md#sym-3089316fd8fac1ddb59b1cc15d78081cf338e7df)
- [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L66-L71) `static inline void store_with_release(T &location, T value)` → [`store_with_release`](../../../../../../symbols/71.md#sym-713f208a650b18842bfdac686d90d3f290ede976)
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L76-L78) `static inline T load_with_acquire(const volatile T& location)` → [`load_with_acquire`](../../../../../../symbols/30.md#sym-3089316fd8fac1ddb59b1cc15d78081cf338e7df)
- [L80–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L80-L82) `static inline void store_with_release(T &location, T value)` → [`store_with_release`](../../../../../../symbols/71.md#sym-713f208a650b18842bfdac686d90d3f290ede976)
- [L86–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L86-L88) `inline T __TBB_machine_load_with_acquire(const volatile T &location)` → [`__TBB_machine_load_with_acquire`](../../../../../../symbols/c1.md#sym-c1be97037950700b928432a34b8f74b89667a1e5)
- [L91–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L91-L93) `inline void __TBB_machine_store_with_release(T& location, V value)` → [`__TBB_machine_store_with_release`](../../../../../../symbols/83.md#sym-8381b4a4d1f24134c007a4b5bb275c09f43e54c9)
- [L147–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L147-L155) `static inline __int32 __TBB_machine_lg( unsigned __int64 i )` → [`__TBB_machine_lg`](../../../../../../symbols/ba.md#sym-ba1074b5030a238d69509dc92a42215aa6f1a534)
- [L157–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L157-L164) `static inline void __TBB_machine_OR( volatile void *operand, unsigned __int32 addend )` → [`__TBB_machine_OR`](../../../../../../symbols/76.md#sym-76b0fa3fa21337bec1211142db1d828c14533c0e)
- [L166–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L166-L176) `static inline void __TBB_machine_pause (__int32 delay )` → [`__TBB_machine_pause`](../../../../../../symbols/42.md#sym-426d8b232d8df5d406c6dc47168efae089e7ba41)
- [L209–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L209-L220) `static inline void __TBB_x86_cpuid( __int32 buffer[4], __int32 mode )` → [`__TBB_x86_cpuid`](../../../../../../symbols/0e.md#sym-0e45c268a4ecd2a762f571d31b410023e28a90ca)

### load_with_acquire — [L56–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L56-L64)

`static inline T load_with_acquire(const volatile T& location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L57) **binary_expression** `!defined(__INTEL_COMPILER) && _MSC_VER >= 1300`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L57) **binary_expression** `_MSC_VER >= 1300`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L57) **unary_expression** `!defined(__INTEL_COMPILER)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L58) **init_declarator** `to_return = location`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L59) **call_expression** `_ReadWriteBarrier()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L60) **return_statement** `return to_return;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L62) **return_statement** `return location;`

### store_with_release — [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L66-L71)

`static inline void store_with_release(T &location, T value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L67) **binary_expression** `!defined(__INTEL_COMPILER) && _MSC_VER >= 1300`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L67) **binary_expression** `_MSC_VER >= 1300`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L67) **unary_expression** `!defined(__INTEL_COMPILER)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L68) **call_expression** `_ReadWriteBarrier()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L70) **assignment_expression** `const_cast<T volatile&>(location) = value`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L70) **call_expression** `const_cast<T volatile&>(location)`

### load_with_acquire — [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L76-L78)

`static inline T load_with_acquire(const volatile T& location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L77) **call_expression** `__TBB_machine_load8((volatile void *)&location)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L77) **cast_expression** `(volatile void *)&location`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L77) **return_statement** `return __TBB_machine_load8((volatile void *)&location);`

### store_with_release — [L80–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L80-L82)

`static inline void store_with_release(T &location, T value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L81) **call_expression** `__TBB_machine_store8((volatile void *)&location,(int64_t)value)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L81) **cast_expression** `(int64_t)value`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L81) **cast_expression** `(volatile void *)&location`

### __TBB_machine_load_with_acquire — [L86–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L86-L88)

`inline T __TBB_machine_load_with_acquire(const volatile T &location)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L87) **call_expression** `__TBB_machine_load_store<T,sizeof(T)>::load_with_acquire(location)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L87) **return_statement** `return __TBB_machine_load_store<T,sizeof(T)>::load_with_acquire(location);`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L87) **sizeof_expression** `sizeof(T)`

### __TBB_machine_store_with_release — [L91–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L91-L93)

`inline void __TBB_machine_store_with_release(T& location, V value)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L92) **call_expression** `__TBB_machine_load_store<T,sizeof(T)>::store_with_release(location,value)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L92) **sizeof_expression** `sizeof(T)`

### __TBB_machine_lg — [L147–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L147-L155)

`static inline __int32 __TBB_machine_lg( unsigned __int64 i )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L154) **return_statement** `return j;`

### __TBB_machine_OR — [L157–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L157-L164)

`static inline void __TBB_machine_OR( volatile void *operand, unsigned __int32 addend )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### __TBB_machine_pause — [L166–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L166-L176)

`static inline void __TBB_machine_pause (__int32 delay )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### __TBB_x86_cpuid — [L209–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L209-L220)

`static inline void __TBB_x86_cpuid( __int32 buffer[4], __int32 mode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L215) **binary_expression** `edi+0`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L216) **binary_expression** `edi+4`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L217) **binary_expression** `edi+8`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L218) **binary_expression** `edi+12`

## Global, member initializer and inline expression evidence
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L35) **unary_expression** `!defined(__INTEL_COMPILER)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L36) **binary_expression** `_MSC_VER >= 1300`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L143) **call_expression** `DEFINE_ATOMICS(1, __int8, al, cl)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L144) **call_expression** `DEFINE_ATOMICS(2, __int16, ax, cx)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L145) **call_expression** `DEFINE_ATOMICS(4, __int32, eax, ecx)`

## Call-name cross-reference candidates
- [`DEFINE_ATOMICS`](../../../../../../symbols/30.md#sym-30a03912d6f515115a9c0a5ed50102c1ec250e6c): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L143), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L144), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L145)
- [`_ReadWriteBarrier`](../../../../../../symbols/c2.md#sym-c2bde6671b459718eae17bb5f9acbf29dbd8d385): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L59), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L68)
- [`__TBB_machine_load8`](../../../../../../symbols/48.md#sym-48b341b678836e8468566aee2b9faa9779c0a65b): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L77)
- [`__TBB_machine_store8`](../../../../../../symbols/74.md#sym-7402140c5f0f0b659d682921099a0beabd63bd1c): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L81)
- [`const_cast`](../../../../../../symbols/c9.md#sym-c992a27fcc00c9d6c47c7afbc1911afa2690b9f1): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L70)
- [`load_with_acquire`](../../../../../../symbols/30.md#sym-3089316fd8fac1ddb59b1cc15d78081cf338e7df): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L87)
- [`store_with_release`](../../../../../../symbols/71.md#sym-713f208a650b18842bfdac686d90d3f290ede976): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L92)

## Lexical fallback (review macro or parser coverage)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L46) `__int64 __TBB_machine_cmpswp8 (volatile void *ptr, __int64 value, __int64 comparand );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L47) `__int64 __TBB_machine_fetchadd8 (volatile void *ptr, __int64 addend );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L48) `__int64 __TBB_machine_fetchstore8 (volatile void *ptr, __int64 value );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L49) `void __TBB_machine_store8 (volatile void *ptr, __int64 value );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L50) `__int64 __TBB_machine_load8 (const volatile void *ptr);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L100) `static inline T __TBB_machine_cmpswp##S ( volatile void * ptr, T value, T comparand ) { \`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L102) `volatile T *p = (T *)ptr; \`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L111) `__TBB_load_with_acquire(*(T *)ptr); \`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L112) `return result; \`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L115) `static inline T __TBB_machine_fetchadd##S ( volatile void * ptr, T addend ) { \`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L117) `volatile T *p = (T *)ptr; \`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L125) `__TBB_load_with_acquire(*(T *)ptr); \`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L126) `return result; \`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L129) `static inline T __TBB_machine_fetchstore##S ( volatile void * ptr, T value ) { \`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L131) `volatile T *p = (T *)ptr; \`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L139) `__TBB_load_with_acquire(*(T *)ptr); \`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L140) `return result; \`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L157) `static inline void __TBB_machine_OR( volatile void *operand, unsigned __int32 addend ) {`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L172) `add eax, -1`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L175) `return;`

## Parser issue locations
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L149) ERROR
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L152) ERROR
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L158) ERROR
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L161) ERROR
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L162) ERROR
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L169) ERROR
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L170) ERROR
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L172) ERROR
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L173) ERROR
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L175) ERROR
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L210) ERROR
- [L213–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L213-L214) ERROR
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L215) ERROR
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L215) ERROR
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L216) ERROR
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/windows_ia32.h#L217) ERROR
