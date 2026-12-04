# RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h

Source: [RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h)

- Encoding: `utf-8-sig`; lines: 52
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L35) `stdint.h` — external/unresolved
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L37) `unistd.h` — external/unresolved
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L38) `sched.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L33-L34) **preproc_def** `#define __TBB_WORDSIZE 8`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L34-L35) **preproc_def** `#define __TBB_BIG_ENDIAN 1`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L42) **declaration** `int32_t __TBB_machine_cas_32 (volatile void* ptr, int32_t value, int32_t comparand);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L43) **declaration** `int64_t __TBB_machine_cas_64 (volatile void* ptr, int64_t value, int64_t comparand);`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L44-L45) **preproc_function_def** `#define __TBB_fence_for_acquire() __TBB_machine_flush ()`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L45-L46) **preproc_function_def** `#define __TBB_fence_for_release() __TBB_machine_flush ()`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L49-L50) **preproc_function_def** `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cas_32(P,V,C)`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L50-L51) **preproc_function_def** `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cas_64(P,V,C)`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L51-L52) **preproc_function_def** `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cas_64(P,V,C)`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L52-L53) **preproc_function_def** `#define __TBB_Yield() sched_yield()`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L29) `#ifndef __TBB_machine_H`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L31) `#endif`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L33) `#define __TBB_WORDSIZE 8`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L34) `#define __TBB_BIG_ENDIAN 1`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L44) `#define __TBB_fence_for_acquire() __TBB_machine_flush ()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L45) `#define __TBB_fence_for_release() __TBB_machine_flush ()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L49) `#define __TBB_CompareAndSwap4(P,V,C) __TBB_machine_cas_32(P,V,C)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L50) `#define __TBB_CompareAndSwap8(P,V,C) __TBB_machine_cas_64(P,V,C)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L51) `#define __TBB_CompareAndSwapW(P,V,C) __TBB_machine_cas_64(P,V,C)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L52) `#define __TBB_Yield() sched_yield()`

## Lexical fallback (review macro or parser coverage)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L42) `int32_t __TBB_machine_cas_32 (volatile void* ptr, int32_t value, int32_t comparand);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/TbbLib/include/tbb/machine/ibm_aix51.h#L43) `int64_t __TBB_machine_cas_64 (volatile void* ptr, int64_t value, int64_t comparand);`
