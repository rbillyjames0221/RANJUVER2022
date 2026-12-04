# RanSource/Tik/Include/portab_a.h

Source: [RanSource/Tik/Include/portab_a.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h)

- Encoding: `utf-8-sig`; lines: 124
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L51) `miniacc.h` — relative-exact: [RanSource/Tik/Include/miniacc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L80) `src/fullacc.h` — external/unresolved
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L83) `miniacc.h` — relative-exact: [RanSource/Tik/Include/miniacc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h)
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L88) `src/miniacc.h` — basename-candidate: [RanSource/Tik/Include/miniacc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/miniacc.h)

## Types, fields, declarations, enumerators and macros
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L42-L43) **preproc_def** `# define ACC_CONFIG_NO_HEADER 1`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L45-L46) **preproc_def** `#define ACC_WANT_ACC_INCD_H 1`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L46-L47) **preproc_def** `#define ACC_WANT_ACC_INCE_H 1`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L48-L49) **preproc_def** `# define ACC_WANT_ACC_INCI_H 1`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L49-L50) **preproc_def** `# define ACC_WANT_ACC_LIB_H 1`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L55-L56) **preproc_def** `# define ACC_WANT_ACCLIB_HALLOC 1`
- [L57–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L57-L58) **preproc_function_def** `# define acc_halloc(a) (malloc(a))`
- [L58–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L58-L59) **preproc_function_def** `# define acc_hfree(a) (free(a))`
- [L63–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L63-L64) **preproc_def** `# define ACC_WANT_ACCLIB_HFREAD 1`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L65-L66) **preproc_function_def** `# define acc_hfread(f,b,s) (fread(b,1,s,f))`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L66-L67) **preproc_function_def** `# define acc_hfwrite(f,b,s) (fwrite(b,1,s,f))`
- [L70–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L70-L71) **preproc_def** `# define ACC_WANT_ACCLIB_UCLOCK 1`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L72-L73) **preproc_def** `# define __ACCLIB_UCLOCK_USE_RDTSC 1`
- [L73–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L73-L74) **preproc_def** `# define ACC_WANT_ACCLIB_RDTSC 1`
- [L77–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L77-L78) **preproc_def** `# define ACC_WANT_ACCLIB_WILDARGV 1`
- [L81–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L81-L82) **preproc_function_def** `# define lzo_uclock_flush_cpu_cache(h,flags) acc_uclock_flush_cpu_cache(h,flags)`
- [L87–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L87-L88) **preproc_def** `# define ACC_WANT_ACCLIB_HMEMCPY 1`
- [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L101-L102) **preproc_function_def** `# define lzo_malloc(a) acc_halloc(a)`
- [L102–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L102-L103) **preproc_function_def** `# define lzo_free(a) acc_hfree(a)`
- [L105–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L105-L106) **preproc_function_def** `# define lzo_fread(f,b,s) acc_hfread(f,b,s)`
- [L106–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L106-L107) **preproc_function_def** `# define lzo_fwrite(f,b,s) acc_hfwrite(f,b,s)`
- [L109–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L109-L110) **preproc_def** `# define lzo_uclock_handle_t acc_uclock_handle_t`
- [L110–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L110-L111) **preproc_def** `# define lzo_uclock_t acc_uclock_t`
- [L111–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L111-L112) **preproc_function_def** `# define lzo_uclock_open(a) acc_uclock_open(a)`
- [L112–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L112-L113) **preproc_function_def** `# define lzo_uclock_close(a) acc_uclock_close(a)`
- [L113–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L113-L114) **preproc_function_def** `# define lzo_uclock_read(a,b) acc_uclock_read(a,b)`
- [L114–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L114-L115) **preproc_function_def** `# define lzo_uclock_get_elapsed(a,b,c) acc_uclock_get_elapsed(a,b,c)`
- [L117–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L117-L118) **preproc_function_def** `# define lzo_wildargv(a,b) acc_wildargv(a,b)`

## Conditional compilation and directives
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L41) `#if defined(LZO_HAVE_CONFIG_H)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L42) `# define ACC_CONFIG_NO_HEADER 1`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L43) `#endif`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L45) `#define ACC_WANT_ACC_INCD_H 1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L46) `#define ACC_WANT_ACC_INCE_H 1`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L47) `#if defined(__LZO_MMODEL_HUGE) \|\| defined(WANT_LZO_UCLOCK) \|\| defined(WANT_LZO_WILDARGV)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L48) `# define ACC_WANT_ACC_INCI_H 1`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L49) `# define ACC_WANT_ACC_LIB_H 1`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L50) `#endif`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L53) `#if defined(WANT_LZO_MALLOC)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L54) `# if defined(__LZO_MMODEL_HUGE)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L55) `# define ACC_WANT_ACCLIB_HALLOC 1`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L56) `# else`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L57) `# define acc_halloc(a) (malloc(a))`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L58) `# define acc_hfree(a) (free(a))`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L59) `# endif`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L60) `#endif`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L61) `#if defined(WANT_LZO_FREAD)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L62) `# if defined(__LZO_MMODEL_HUGE)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L63) `# define ACC_WANT_ACCLIB_HFREAD 1`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L64) `# else`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L65) `# define acc_hfread(f,b,s) (fread(b,1,s,f))`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L66) `# define acc_hfwrite(f,b,s) (fwrite(b,1,s,f))`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L67) `# endif`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L68) `#endif`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L69) `#if defined(WANT_LZO_UCLOCK)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L70) `# define ACC_WANT_ACCLIB_UCLOCK 1`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L71) `# if 0 && (LZO_ARCH_AMD64 \|\| LZO_ARCH_I386)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L72) `# define __ACCLIB_UCLOCK_USE_RDTSC 1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L73) `# define ACC_WANT_ACCLIB_RDTSC 1`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L74) `# endif`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L75) `#endif`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L76) `#if defined(WANT_LZO_WILDARGV)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L77) `# define ACC_WANT_ACCLIB_WILDARGV 1`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L78) `#endif`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L79) `#if defined(__ACCLIB_UCLOCK_USE_PERFCTR)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L81) `# define lzo_uclock_flush_cpu_cache(h,flags) acc_uclock_flush_cpu_cache(h,flags)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L82) `#else`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L84) `#endif`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L86) `#if (__ACCLIB_REQUIRE_HMEMCPY_CH) && !defined(__ACCLIB_HMEMCPY_CH_INCLUDED)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L87) `# define ACC_WANT_ACCLIB_HMEMCPY 1`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L89) `#endif`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L96) `#undef lzo_malloc`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L97) `#undef lzo_free`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L98) `#undef lzo_fread`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L99) `#undef lzo_fwrite`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L100) `#if defined(WANT_LZO_MALLOC)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L101) `# define lzo_malloc(a) acc_halloc(a)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L102) `# define lzo_free(a) acc_hfree(a)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L103) `#endif`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L104) `#if defined(WANT_LZO_FREAD)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L105) `# define lzo_fread(f,b,s) acc_hfread(f,b,s)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L106) `# define lzo_fwrite(f,b,s) acc_hfwrite(f,b,s)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L107) `#endif`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L108) `#if defined(WANT_LZO_UCLOCK)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L109) `# define lzo_uclock_handle_t acc_uclock_handle_t`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L110) `# define lzo_uclock_t acc_uclock_t`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L111) `# define lzo_uclock_open(a) acc_uclock_open(a)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L112) `# define lzo_uclock_close(a) acc_uclock_close(a)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L113) `# define lzo_uclock_read(a,b) acc_uclock_read(a,b)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L114) `# define lzo_uclock_get_elapsed(a,b,c) acc_uclock_get_elapsed(a,b,c)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L115) `#endif`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L116) `#if defined(WANT_LZO_WILDARGV)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L117) `# define lzo_wildargv(a,b) acc_wildargv(a,b)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L118) `#endif`

## Global, member initializer and inline expression evidence
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L47) **binary_expression** `defined(__LZO_MMODEL_HUGE) \|\| defined(WANT_LZO_UCLOCK)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L47) **binary_expression** `defined(__LZO_MMODEL_HUGE) \|\| defined(WANT_LZO_UCLOCK) \|\| defined(WANT_LZO_WILDARGV)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L71) **binary_expression** `0 && (LZO_ARCH_AMD64 \|\| LZO_ARCH_I386)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L71) **binary_expression** `LZO_ARCH_AMD64 \|\| LZO_ARCH_I386`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L86) **binary_expression** `(__ACCLIB_REQUIRE_HMEMCPY_CH) && !defined(__ACCLIB_HMEMCPY_CH_INCLUDED)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/portab_a.h#L86) **unary_expression** `!defined(__ACCLIB_HMEMCPY_CH_INCLUDED)`
