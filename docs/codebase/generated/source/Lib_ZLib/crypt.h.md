# RanSource/Lib_ZLib/crypt.h

Source: [RanSource/Lib_ZLib/crypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h)

- Encoding: `utf-8-sig`; lines: 132
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_ZLib/Lib_ZLib.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/Lib_ZLib.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L30-L31) **preproc_function_def** `#define CRC32(c, b) ((*(pcrc_32_tab+(((int)(c) ^ (b)) & 0xff))) ^ ((c) >> 8))`
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L76-L78) **preproc_function_def** `#define zdecode(pkeys,pcrc_32_tab,c) \ (update_keys(pkeys,pcrc_32_tab,c ^= decrypt_byte(pkeys,pcrc_32_tab)))`
- [L79–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L79-L81) **preproc_function_def** `#define zencode(pkeys,pcrc_32_tab,c,t) \ (t=decrypt_byte(pkeys,pcrc_32_tab), update_keys(pkeys,pcrc_32_tab,c), t^(c))`
- [L84–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L84-L85) **preproc_def** `#define RAND_HEAD_LEN 12`
- [L87–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L87-L88) **preproc_def** `# define ZCR_SEED2 3141592654UL /* use PI as default pattern */`
- [L90–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L90-L91) **declaration** `static int crypthead(passwd, buf, bufSize, pkeys, pcrc_32_tab, crcForCrypting) const`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L91) **declaration** `char *passwd;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L92) **declaration** `unsigned char *buf;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L93) **declaration** `int bufSize;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L94) **declaration** `unsigned long* pkeys;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L95) **declaration** `const unsigned long* pcrc_32_tab;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L96) **declaration** `unsigned long crcForCrypting;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L98) **declaration** `int n;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L99) **declaration** `int t;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L100) **declaration** `int c;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L101) **declaration** `unsigned char header[RAND_HEAD_LEN-2];`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L102) **declaration** `static unsigned calls = 0;`

## Conditional compilation and directives
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L30) `#define CRC32(c, b) ((*(pcrc_32_tab+(((int)(c) ^ (b)) & 0xff))) ^ ((c) >> 8))`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L76) `#define zdecode(pkeys,pcrc_32_tab,c) \`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L79) `#define zencode(pkeys,pcrc_32_tab,c,t) \`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L82) `#ifdef INCLUDECRYPTINGCODE_IFCRYPTALLOWED`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L84) `#define RAND_HEAD_LEN 12`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L86) `# ifndef ZCR_SEED2`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L87) `# define ZCR_SEED2 3141592654UL`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L88) `# endif`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L132) `#endif`

## Function list
- [L35–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L35-L43) `static int decrypt_byte(unsigned long* pkeys, const unsigned long* pcrc_32_tab)` → [`decrypt_byte`](../../symbols/aa.md#sym-aa7bdc6c2631d290eef9ff91d7e735e5659310f2)
- [L48–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L48-L58) `static int update_keys(unsigned long* pkeys,const unsigned long* pcrc_32_tab,int c)` → [`update_keys`](../../symbols/14.md#sym-1463762c391421358a1416f0ab161749ced0ee99)
- [L65–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L65-L74) `static void init_keys(const char* passwd,unsigned long* pkeys,const unsigned long* pcrc_32_tab)` → [`init_keys`](../../symbols/62.md#sym-623e55fd48c2c6182d6decda3dffba4205008146)

### decrypt_byte — [L35–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L35-L43)

`static int decrypt_byte(unsigned long* pkeys, const unsigned long* pcrc_32_tab)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L41) **assignment_expression** `temp = ((unsigned)(*(pkeys+2)) & 0xffff) \| 2`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L41) **binary_expression** `((unsigned)(*(pkeys+2)) & 0xffff) \| 2`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L41) **binary_expression** `(unsigned)(*(pkeys+2)) & 0xffff`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L41) **binary_expression** `pkeys+2`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L41) **cast_expression** `(unsigned)(*(pkeys+2))`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L42) **binary_expression** `((temp * (temp ^ 1)) >> 8) & 0xff`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L42) **binary_expression** `(temp * (temp ^ 1)) >> 8`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L42) **binary_expression** `temp * (temp ^ 1)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L42) **binary_expression** `temp ^ 1`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L42) **cast_expression** `(int)(((temp * (temp ^ 1)) >> 8) & 0xff)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L42) **return_statement** `return (int)(((temp * (temp ^ 1)) >> 8) & 0xff);`

### update_keys — [L48–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L48-L58)

`static int update_keys(unsigned long* pkeys,const unsigned long* pcrc_32_tab,int c)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L50) **assignment_expression** `(*(pkeys+0)) = CRC32((*(pkeys+0)), c)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L50) **binary_expression** `pkeys+0`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L50) **call_expression** `CRC32((*(pkeys+0)), c)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L51) **assignment_expression** `(*(pkeys+1)) += (*(pkeys+0)) & 0xff`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L51) **binary_expression** `(*(pkeys+0)) & 0xff`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L51) **binary_expression** `pkeys+0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L51) **binary_expression** `pkeys+1`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L52) **assignment_expression** `(*(pkeys+1)) = (*(pkeys+1)) * 134775813L + 1`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L52) **binary_expression** `(*(pkeys+1)) * 134775813L`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L52) **binary_expression** `(*(pkeys+1)) * 134775813L + 1`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L52) **binary_expression** `pkeys+1`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L54) **binary_expression** `(*(pkeys+1)) >> 24`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L54) **binary_expression** `pkeys+1`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L54) **cast_expression** `(int)((*(pkeys+1)) >> 24)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L54) **init_declarator** `keyshift = (int)((*(pkeys+1)) >> 24)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L55) **assignment_expression** `(*(pkeys+2)) = CRC32((*(pkeys+2)), keyshift)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L55) **binary_expression** `pkeys+2`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L55) **call_expression** `CRC32((*(pkeys+2)), keyshift)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L57) **return_statement** `return c;`

### init_keys — [L65–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L65-L74)

`static void init_keys(const char* passwd,unsigned long* pkeys,const unsigned long* pcrc_32_tab)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L67) **assignment_expression** `*(pkeys+0) = 305419896L`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L67) **binary_expression** `pkeys+0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L68) **assignment_expression** `*(pkeys+1) = 591751049L`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L68) **binary_expression** `pkeys+1`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L69) **assignment_expression** `*(pkeys+2) = 878082192L`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L69) **binary_expression** `pkeys+2`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L70) **binary_expression** `*passwd != "<string>"`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L70) **while_statement** `while (*passwd != "<string>")`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L71) **call_expression** `update_keys(pkeys,pcrc_32_tab,(int)*passwd)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L71) **cast_expression** `(int)*passwd`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L72) **update_expression** `passwd++`

## Global, member initializer and inline expression evidence
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L101) **binary_expression** `RAND_HEAD_LEN-2`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L102) **init_declarator** `calls = 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L104) **binary_expression** `bufSize<RAND_HEAD_LEN`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L104) **if_statement** `if (bufSize<RAND_HEAD_LEN)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L105) **return_statement** `return 0;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L111) **binary_expression** `++calls == 1`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L111) **if_statement** `if (++calls == 1)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L111) **update_expression** `++calls`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L113) **binary_expression** `time(NULL) ^ ZCR_SEED2`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L113) **call_expression** `srand((unsigned)(time(NULL) ^ ZCR_SEED2))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L113) **call_expression** `time(NULL)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L113) **cast_expression** `(unsigned)(time(NULL) ^ ZCR_SEED2)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L115) **call_expression** `init_keys(passwd, pkeys, pcrc_32_tab)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L116) **assignment_expression** `n = 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L116) **binary_expression** `RAND_HEAD_LEN-2`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L116) **binary_expression** `n < RAND_HEAD_LEN-2`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L116) **for_statement** `for (n = 0; n < RAND_HEAD_LEN-2; n++)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L116) **update_expression** `n++`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L118) **assignment_expression** `c = (rand() >> 7) & 0xff`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L118) **binary_expression** `(rand() >> 7) & 0xff`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L118) **binary_expression** `rand() >> 7`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L118) **call_expression** `rand()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L119) **assignment_expression** `header[n] = (unsigned char)zencode(pkeys, pcrc_32_tab, c, t)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L119) **call_expression** `zencode(pkeys, pcrc_32_tab, c, t)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L119) **cast_expression** `(unsigned char)zencode(pkeys, pcrc_32_tab, c, t)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L122) **call_expression** `init_keys(passwd, pkeys, pcrc_32_tab)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L123) **assignment_expression** `n = 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L123) **binary_expression** `RAND_HEAD_LEN-2`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L123) **binary_expression** `n < RAND_HEAD_LEN-2`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L123) **for_statement** `for (n = 0; n < RAND_HEAD_LEN-2; n++)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L123) **update_expression** `n++`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L125) **assignment_expression** `buf[n] = (unsigned char)zencode(pkeys, pcrc_32_tab, header[n], t)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L125) **call_expression** `zencode(pkeys, pcrc_32_tab, header[n], t)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L125) **cast_expression** `(unsigned char)zencode(pkeys, pcrc_32_tab, header[n], t)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127) **assignment_expression** `buf[n++] = zencode(pkeys, pcrc_32_tab, (int)(crcForCrypting >> 16) & 0xff, t)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127) **binary_expression** `(int)(crcForCrypting >> 16) & 0xff`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127) **binary_expression** `crcForCrypting >> 16`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127) **call_expression** `zencode(pkeys, pcrc_32_tab, (int)(crcForCrypting >> 16) & 0xff, t)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127) **cast_expression** `(int)(crcForCrypting >> 16)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127) **update_expression** `n++`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128) **assignment_expression** `buf[n++] = zencode(pkeys, pcrc_32_tab, (int)(crcForCrypting >> 24) & 0xff, t)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128) **binary_expression** `(int)(crcForCrypting >> 24) & 0xff`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128) **binary_expression** `crcForCrypting >> 24`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128) **call_expression** `zencode(pkeys, pcrc_32_tab, (int)(crcForCrypting >> 24) & 0xff, t)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128) **cast_expression** `(int)(crcForCrypting >> 24)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128) **update_expression** `n++`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L129) **return_statement** `return n;`

## Call-name cross-reference candidates
- [`CRC32`](../../symbols/21.md#sym-21a7b3aa5a3633d095ba6138e74b3b85b3bcd7cb): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L50), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L55)
- [`init_keys`](../../symbols/62.md#sym-623e55fd48c2c6182d6decda3dffba4205008146): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L115), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L122)
- [`rand`](../../symbols/52.md#sym-524005606ce5a9dca230b8d334e82c37526bd9a5): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L118)
- [`srand`](../../symbols/51.md#sym-51480679cc628618e1f82224a11a2de1db4a36e5): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L113)
- [`time`](../../symbols/71.md#sym-714eea0f4c980736bde0065fe73f573487f08e3a): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L113)
- [`update_keys`](../../symbols/14.md#sym-1463762c391421358a1416f0ab161749ced0ee99): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L71)
- [`zencode`](../../symbols/32.md#sym-32b22fb599ea09dfed3b7acb7ef1287c94f8301d): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L119), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L125), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L127), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L128)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L35) `static int decrypt_byte(unsigned long* pkeys, const unsigned long* pcrc_32_tab)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L48) `static int update_keys(unsigned long* pkeys,const unsigned long* pcrc_32_tab,int c)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L65) `static void init_keys(const char* passwd,unsigned long* pkeys,const unsigned long* pcrc_32_tab)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L77) `(update_keys(pkeys,pcrc_32_tab,c ^= decrypt_byte(pkeys,pcrc_32_tab)))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L91) `const char *passwd;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L92) `unsigned char *buf;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L94) `unsigned long* pkeys;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/crypt.h#L95) `const unsigned long* pcrc_32_tab;`
