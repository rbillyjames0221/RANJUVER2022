# RanSource/Tik/Include/lzoutil.h

Source: [RanSource/Tik/Include/lzoutil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h)

- Encoding: `utf-8-sig`; lines: 69
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L41) `lzoconf.h` — relative-exact: [RanSource/Tik/Include/lzoconf.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoconf.h)

## Types, fields, declarations, enumerators and macros
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L38-L39) **preproc_def** `#define __LZOUTIL_H_INCLUDED`
- [L54–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L54-L55) **preproc_function_def** `#define lzo_alloc(a,b) (malloc((a)*(b)))`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L55-L56) **preproc_function_def** `#define lzo_malloc(a) (malloc(a))`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L56-L57) **preproc_function_def** `#define lzo_free(a) (free(a))`
- [L58–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L58-L59) **preproc_function_def** `#define lzo_fread(f,b,s) (fread(b,1,s,f))`
- [L59–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L59-L60) **preproc_function_def** `#define lzo_fwrite(f,b,s) (fwrite(b,1,s,f))`

## Conditional compilation and directives
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L37) `#ifndef __LZOUTIL_H_INCLUDED`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L38) `#define __LZOUTIL_H_INCLUDED`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L40) `#ifndef __LZOCONF_H_INCLUDED`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L42) `#endif`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L44) `#ifdef __cplusplus`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L46) `#endif`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L54) `#define lzo_alloc(a,b) (malloc((a)*(b)))`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L55) `#define lzo_malloc(a) (malloc(a))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L56) `#define lzo_free(a) (free(a))`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L58) `#define lzo_fread(f,b,s) (fread(b,1,s,f))`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L59) `#define lzo_fwrite(f,b,s) (fwrite(b,1,s,f))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L62) `#ifdef __cplusplus`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L64) `#endif`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/lzoutil.h#L66) `#endif`
