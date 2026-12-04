# RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h)

- Encoding: `utf-8-sig`; lines: 98
- Parsed function definitions: 3; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L35) `stdint.h` — external/unresolved
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L37) `unistd.h` — external/unresolved
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L38) `sched.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L33-L34) **preproc_def** `#define __TBB_WORDSIZE 8`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L34-L35) **preproc_def** `#define __TBB_BIG_ENDIAN 1`
- [L94–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L94-L95) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L95–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L95-L96) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L96–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L96-L97) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L97-L98) **preproc_function_def** `#define __TBB_Yield() sched_yield()`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L31) `#endif`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L33) `#define __TBB_WORDSIZE 8`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L34) `#define __TBB_BIG_ENDIAN 1`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L57) `#if defined(powerpc64) \|\| defined(__powerpc64__) \|\| defined(__ppc64__)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L74) `#else`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L92) `#endif`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L94) `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cmpswp4(P,V,C)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L95) `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L96) `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cmpswp8(P,V,C)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L97) `#define __TBB_Yield() sched_yield()`

## Function list
- [L41–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L41-L55) `inline int32_t __TBB_machine_cmpswp4 (volatile void *ptr, int32_t value, int32_t comparand )` → [`__TBB_machine_cmpswp4`](../../../../../../symbols/93.md#sym-93316512826db443dc8978b6aa1f2bb41546150d)
- [L59–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L59-L72) `inline int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )` → [`__TBB_machine_cmpswp8`](../../../../../../symbols/7c.md#sym-7c2ab6cd23d04e0c0c7f7559a3e33cef7faf3b42)
- [L77–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L77-L90) `inline int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )` → [`__TBB_machine_cmpswp8`](../../../../../../symbols/7c.md#sym-7c2ab6cd23d04e0c0c7f7559a3e33cef7faf3b42)

### __TBB_machine_cmpswp4 — [L41–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L41-L55)

`inline int32_t __TBB_machine_cmpswp4 (volatile void *ptr, int32_t value, int32_t comparand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L54) **return_statement** `return result;`

### __TBB_machine_cmpswp8 — [L59–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L59-L72)

`inline int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L71) **return_statement** `return result;`

### __TBB_machine_cmpswp8 — [L77–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L77-L90)

`inline int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L89) **return_statement** `return result;`

## Global, member initializer and inline expression evidence
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L57) **binary_expression** `defined(powerpc64) \|\| defined(__powerpc64__)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L57) **binary_expression** `defined(powerpc64) \|\| defined(__powerpc64__) \|\| defined(__ppc64__)`

## Lexical fallback (review macro or parser coverage)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L41) `inline int32_t __TBB_machine_cmpswp4 (volatile void *ptr, int32_t value, int32_t comparand )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L59) `inline int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/mac_ppc.h#L77) `inline int64_t __TBB_machine_cmpswp8 (volatile void *ptr, int64_t value, int64_t comparand )`
