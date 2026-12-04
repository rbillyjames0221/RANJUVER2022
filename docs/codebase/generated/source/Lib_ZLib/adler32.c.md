# RanSource/Lib_ZLib/adler32.c

Source: [RanSource/Lib_ZLib/adler32.c](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c)

- Encoding: `utf-8-sig`; lines: 149
- Parsed function definitions: 2; syntax errors: 2
- Project membership: [RanSource/Lib_ZLib/Lib_ZLib.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/Lib_ZLib.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L9) `zlib.h` — relative-exact: [RanSource/Lib_ZLib/zlib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/zlib.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L8-L9) **preproc_def** `#define ZLIB_INTERNAL`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L11-L12) **preproc_def** `#define BASE 65521UL /* largest prime smaller than 65536 */`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L12-L13) **preproc_def** `#define NMAX 5552`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L15-L16) **preproc_function_def** `#define DO1(buf,i) {adler += (buf)[i]; sum2 += adler;}`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L16-L17) **preproc_function_def** `#define DO2(buf,i) DO1(buf,i); DO1(buf,i+1);`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L17-L18) **preproc_function_def** `#define DO4(buf,i) DO2(buf,i); DO2(buf,i+2);`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L18-L19) **preproc_function_def** `#define DO8(buf,i) DO4(buf,i); DO4(buf,i+4);`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L19-L20) **preproc_function_def** `#define DO16(buf) DO8(buf,0); DO8(buf,8);`
- [L23–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L23-L43) **preproc_function_def** `# define MOD(a) \ do { \ if (a >= (BASE << 16)) a -= (BASE << 16); \ if (a >= (BASE << 15)) a -= (BASE << 15); \ if (a >= (BASE << 14)) a -= (BASE << 14); \ if (a >= (BASE << 13)) a -= (BASE << 13); \ if (a >= (BASE << 12)) a -= (BASE << 12); \ if (a >= (BASE << 11)) a -= (BASE << 11); \ if (a >= (BASE << 10)) a -= (BASE << 10); \ if (a >= (BASE << 9)) a -= (BASE << 9); \ if (a >= (BASE << 8)) a -= (BASE << 8); \ if (a >= (BASE << 7)) a -= (BASE << 7); \ if (a >= (BASE << 6)) a -= (BASE << 6); \ if (a >= (BASE << 5)) a -= (BASE << 5); \ if (a >= (BASE << 4)) a -= (BASE << 4); \ if (a >= (BASE << 3)) a -= (BASE << 3); \ if (a >= (BASE << 2)) a -= (BASE << 2); \ if (a >= (BASE << 1)) a -= (BASE << 1); \ if (a >= BASE) a -= BASE; \ } while (0)`
- [L43–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L43-L51) **preproc_function_def** `# define MOD4(a) \ do { \ if (a >= (BASE << 4)) a -= (BASE << 4); \ if (a >= (BASE << 3)) a -= (BASE << 3); \ if (a >= (BASE << 2)) a -= (BASE << 2); \ if (a >= (BASE << 1)) a -= (BASE << 1); \ if (a >= BASE) a -= BASE; \ } while (0)`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L52-L53) **preproc_function_def** `# define MOD(a) a %= BASE`
- [L53–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L53-L54) **preproc_function_def** `# define MOD4(a) a %= BASE`

## Conditional compilation and directives
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L8) `#define ZLIB_INTERNAL`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L11) `#define BASE 65521UL`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L12) `#define NMAX 5552`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L15) `#define DO1(buf,i) {adler += (buf)[i]; sum2 += adler;}`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L16) `#define DO2(buf,i) DO1(buf,i); DO1(buf,i+1);`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L17) `#define DO4(buf,i) DO2(buf,i); DO2(buf,i+2);`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L18) `#define DO8(buf,i) DO4(buf,i); DO4(buf,i+4);`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L19) `#define DO16(buf) DO8(buf,0); DO8(buf,8);`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L22) `#ifdef NO_DIVIDE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L23) `# define MOD(a) \`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L43) `# define MOD4(a) \`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L51) `#else`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L52) `# define MOD(a) a %= BASE`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L53) `# define MOD4(a) a %= BASE`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L54) `#endif`

## Function list
- [L57–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L57-L125) `uLong ZEXPORT adler32(adler, buf, len) uLong adler; const Bytef *buf; uInt len;` → [`adler32`](../../symbols/c8.md#sym-c868a399ecee19d2ae9d23c5ac270d4627ec37c2)
- [L128–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L128-L149) `uLong ZEXPORT adler32_combine(adler1, adler2, len2) uLong adler1; uLong adler2; z_off_t len2;` → [`adler32_combine`](../../symbols/2b.md#sym-2bf36df535894dd5430e3b01e8571409120e5531)

### adler32 — [L57–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L57-L125)

`uLong ZEXPORT adler32(adler, buf, len) uLong adler; const Bytef *buf; uInt len;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L66) **assignment_expression** `sum2 = (adler >> 16) & 0xffff`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L66) **binary_expression** `(adler >> 16) & 0xffff`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L66) **binary_expression** `adler >> 16`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L67) **assignment_expression** `adler &= 0xffff`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L70) **binary_expression** `len == 1`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L70) **if_statement** `if (len == 1)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L71) **assignment_expression** `adler += buf[0]`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L72) **binary_expression** `adler >= BASE`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L72) **if_statement** `if (adler >= BASE)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L73) **assignment_expression** `adler -= BASE`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L74) **assignment_expression** `sum2 += adler`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L75) **binary_expression** `sum2 >= BASE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L75) **if_statement** `if (sum2 >= BASE)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L76) **assignment_expression** `sum2 -= BASE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L77) **binary_expression** `adler \| (sum2 << 16)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L77) **binary_expression** `sum2 << 16`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L77) **return_statement** `return adler \| (sum2 << 16);`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L81) **binary_expression** `buf == Z_NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L81) **if_statement** `if (buf == Z_NULL)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L82) **return_statement** `return 1L;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L85) **binary_expression** `len < 16`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L85) **if_statement** `if (len < 16)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L86) **update_expression** `len--`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L86) **while_statement** `while (len--)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L87) **assignment_expression** `adler += *buf++`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L87) **update_expression** `buf++`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L88) **assignment_expression** `sum2 += adler`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L90) **binary_expression** `adler >= BASE`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L90) **if_statement** `if (adler >= BASE)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L91) **assignment_expression** `adler -= BASE`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L92) **call_expression** `MOD4(sum2)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L93) **binary_expression** `adler \| (sum2 << 16)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L93) **binary_expression** `sum2 << 16`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L93) **return_statement** `return adler \| (sum2 << 16);`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L97) **binary_expression** `len >= NMAX`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L97) **while_statement** `while (len >= NMAX)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L98) **assignment_expression** `len -= NMAX`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L99) **assignment_expression** `n = NMAX / 16`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L99) **binary_expression** `NMAX / 16`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L100) **do_statement** `do`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L101) **call_expression** `DO16(buf)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L102) **assignment_expression** `buf += 16`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L103) **update_expression** `--n`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L104) **call_expression** `MOD(adler)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L105) **call_expression** `MOD(sum2)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L109) **if_statement** `if (len)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L110) **binary_expression** `len >= 16`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L110) **while_statement** `while (len >= 16)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L111) **assignment_expression** `len -= 16`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L112) **call_expression** `DO16(buf)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L113) **assignment_expression** `buf += 16`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L115) **update_expression** `len--`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L115) **while_statement** `while (len--)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L116) **assignment_expression** `adler += *buf++`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L116) **update_expression** `buf++`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L117) **assignment_expression** `sum2 += adler`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L119) **call_expression** `MOD(adler)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L120) **call_expression** `MOD(sum2)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L124) **binary_expression** `adler \| (sum2 << 16)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L124) **binary_expression** `sum2 << 16`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L124) **return_statement** `return adler \| (sum2 << 16);`

### adler32_combine — [L128–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L128-L149)

`uLong ZEXPORT adler32_combine(adler1, adler2, len2) uLong adler1; uLong adler2; z_off_t len2;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L138) **assignment_expression** `rem = (unsigned)(len2 % BASE)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L138) **binary_expression** `len2 % BASE`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L138) **cast_expression** `(unsigned)(len2 % BASE)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L139) **assignment_expression** `sum1 = adler1 & 0xffff`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L139) **binary_expression** `adler1 & 0xffff`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L140) **assignment_expression** `sum2 = rem * sum1`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L140) **binary_expression** `rem * sum1`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L141) **call_expression** `MOD(sum2)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L142) **assignment_expression** `sum1 += (adler2 & 0xffff) + BASE - 1`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L142) **binary_expression** `(adler2 & 0xffff) + BASE`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L142) **binary_expression** `(adler2 & 0xffff) + BASE - 1`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L142) **binary_expression** `adler2 & 0xffff`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **assignment_expression** `sum2 += ((adler1 >> 16) & 0xffff) + ((adler2 >> 16) & 0xffff) + BASE - rem`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `((adler1 >> 16) & 0xffff) + ((adler2 >> 16) & 0xffff)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `((adler1 >> 16) & 0xffff) + ((adler2 >> 16) & 0xffff) + BASE`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `((adler1 >> 16) & 0xffff) + ((adler2 >> 16) & 0xffff) + BASE - rem`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `(adler1 >> 16) & 0xffff`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `(adler2 >> 16) & 0xffff`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `adler1 >> 16`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L143) **binary_expression** `adler2 >> 16`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L144) **assignment_expression** `sum1 -= BASE`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L144) **binary_expression** `sum1 > BASE`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L144) **if_statement** `if (sum1 > BASE)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L145) **assignment_expression** `sum1 -= BASE`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L145) **binary_expression** `sum1 > BASE`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L145) **if_statement** `if (sum1 > BASE)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L146) **assignment_expression** `sum2 -= (BASE << 1)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L146) **binary_expression** `BASE << 1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L146) **binary_expression** `sum2 > (BASE << 1)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L146) **if_statement** `if (sum2 > (BASE << 1))`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L147) **assignment_expression** `sum2 -= BASE`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L147) **binary_expression** `sum2 > BASE`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L147) **if_statement** `if (sum2 > BASE)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L148) **binary_expression** `sum1 \| (sum2 << 16)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L148) **binary_expression** `sum2 << 16`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L148) **return_statement** `return sum1 \| (sum2 << 16);`

## Call-name cross-reference candidates
- [`DO16`](../../symbols/6d.md#sym-6deb011d59d5252ac228286797b5e8b32b94ef93): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L101), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L112)
- [`MOD`](../../symbols/ec.md#sym-ec4b11bad0edbdb99e67935796df60d779713be8): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L104), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L105), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L119), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L120), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L141)
- [`MOD4`](../../symbols/e3.md#sym-e3c0e2889dfedb7121d55d21c627c4dc367ce324): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L92)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L25) `if (a >= (BASE << 16)) a -= (BASE << 16); \`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L26) `if (a >= (BASE << 15)) a -= (BASE << 15); \`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L27) `if (a >= (BASE << 14)) a -= (BASE << 14); \`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L28) `if (a >= (BASE << 13)) a -= (BASE << 13); \`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L29) `if (a >= (BASE << 12)) a -= (BASE << 12); \`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L30) `if (a >= (BASE << 11)) a -= (BASE << 11); \`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L31) `if (a >= (BASE << 10)) a -= (BASE << 10); \`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L32) `if (a >= (BASE << 9)) a -= (BASE << 9); \`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L33) `if (a >= (BASE << 8)) a -= (BASE << 8); \`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L34) `if (a >= (BASE << 7)) a -= (BASE << 7); \`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L35) `if (a >= (BASE << 6)) a -= (BASE << 6); \`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L36) `if (a >= (BASE << 5)) a -= (BASE << 5); \`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L37) `if (a >= (BASE << 4)) a -= (BASE << 4); \`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L38) `if (a >= (BASE << 3)) a -= (BASE << 3); \`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L39) `if (a >= (BASE << 2)) a -= (BASE << 2); \`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L40) `if (a >= (BASE << 1)) a -= (BASE << 1); \`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L41) `if (a >= BASE) a -= BASE; \`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L42) `} while (0)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L45) `if (a >= (BASE << 4)) a -= (BASE << 4); \`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L46) `if (a >= (BASE << 3)) a -= (BASE << 3); \`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L47) `if (a >= (BASE << 2)) a -= (BASE << 2); \`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L48) `if (a >= (BASE << 1)) a -= (BASE << 1); \`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L49) `if (a >= BASE) a -= BASE; \`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L50) `} while (0)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L59) `const Bytef *buf;`

## Parser issue locations
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L57) ERROR
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/adler32.c#L128) ERROR
