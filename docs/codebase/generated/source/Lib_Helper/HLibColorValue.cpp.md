# RanSource/Lib_Helper/HLibColorValue.cpp

Source: [RanSource/Lib_Helper/HLibColorValue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp)

- Encoding: `utf-8-sig`; lines: 106
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L2) `HLibColorValue.h` — relative-exact: [RanSource/Lib_Helper/HLibColorValue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L6) `#endif`

## Function list
- [L10–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L10-L25) `DWORD color_dword_word( WORD _wColor )` → [`color_dword_word`](../../symbols/a2.md#sym-a280bf18be2af551bcc63a3c3ca93f0f44bcbd1c)
- [L27–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L27-L39) `WORD color_word_dword( DWORD _dwColor )` → [`color_word_dword`](../../symbols/40.md#sym-40480c2a6786ad3ae3301586199fcd4126f1a18d)
- [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L41-L45) `DWORD color_argb_int( int _nColorA, int _nColorR, int _nColorG, int _nColorB )` → [`color_argb_int`](../../symbols/b8.md#sym-b8e1c0c06faa2747428a9281e39494d42a2c9407)
- [L47–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L47-L55) `DWORD color_argb_float( float _fColorA, float _fColorR, float _fColorG, float _fColorB )` → [`color_argb_float`](../../symbols/4d.md#sym-4d265ba993ffb45fccb9a2f8e11a729839b07799)
- [L57–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L57-L61) `DWORD color_argb_rgb( COLORREF _color )` → [`color_argb_rgb`](../../symbols/82.md#sym-827cb27f51b57a9a42787d3c4a0b3d49d9844d67)
- [L63–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L63-L67) `int color_get_int_a( DWORD _dwColor )` → [`color_get_int_a`](../../symbols/4d.md#sym-4dd992732424ca81c75b44f2343c98c99d287a0d)
- [L69–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L69-L73) `int color_get_int_r( DWORD _dwColor )` → [`color_get_int_r`](../../symbols/d1.md#sym-d1de2ce6eea3c1ec37e2ae1c61cad5dc548f807e)
- [L75–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L75-L79) `int color_get_int_g( DWORD _dwColor )` → [`color_get_int_g`](../../symbols/1b.md#sym-1b4f9d542387498aafa83634532650b2034ab862)
- [L81–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L81-L85) `int color_get_int_b( DWORD _dwColor )` → [`color_get_int_b`](../../symbols/41.md#sym-413c59f2580f88c080a9b3ee61480fc712d615c7)
- [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L87-L90) `float color_get_float_a( DWORD _dwColor )` → [`color_get_float_a`](../../symbols/98.md#sym-98e5f7fb327a7baea85919b1150921958c02c335)
- [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L92-L95) `float color_get_float_r( DWORD _dwColor )` → [`color_get_float_r`](../../symbols/18.md#sym-1887ec76b0c34fc55e985c377afb6891888d174d)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L97-L100) `float color_get_float_g( DWORD _dwColor )` → [`color_get_float_g`](../../symbols/63.md#sym-631402566d9e738348a571d7e0c71f77d736db20)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L102-L105) `float color_get_float_b( DWORD _dwColor )` → [`color_get_float_b`](../../symbols/4e.md#sym-4eb3ef67dc82c280a49bb711931f29585b59ee79)

### color_dword_word — [L10–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L10-L25)

`DWORD color_dword_word( WORD _wColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L13) **assignment_expression** `wR = _wColor >> 10`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L13) **binary_expression** `_wColor >> 10`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L14) **assignment_expression** `wG = _wColor >> 5`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L14) **binary_expression** `_wColor >> 5`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L15) **assignment_expression** `wG = wG&0x1f`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L15) **binary_expression** `wG&0x1f`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L16) **assignment_expression** `wB = _wColor&0x1f`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L16) **binary_expression** `_wColor&0x1f`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L18) **assignment_expression** `wR = (WORD)( wR * 8.225806f )`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L18) **binary_expression** `wR * 8.225806f`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L18) **call_expression** `(WORD)( wR * 8.225806f )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L19) **assignment_expression** `wG = (WORD)( wG * 8.225806f )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L19) **binary_expression** `wG * 8.225806f`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L19) **call_expression** `(WORD)( wG * 8.225806f )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L20) **assignment_expression** `wB = (WORD)( wB * 8.225806f )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L20) **binary_expression** `wB * 8.225806f`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L20) **call_expression** `(WORD)( wB * 8.225806f )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L22) **binary_expression** `0xff000000 + (wR<<16)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L22) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L22) **binary_expression** `0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L22) **binary_expression** `wG<<8`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L22) **binary_expression** `wR<<16`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L22) **init_declarator** `dwColor = 0xff000000 + (wR<<16) + (wG<<8) + wB`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L24) **return_statement** `return dwColor;`

### color_word_dword — [L27–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L27-L39)

`WORD color_word_dword( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L30) **assignment_expression** `wR = (WORD)((_dwColor&0xff0000)>>16)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L30) **binary_expression** `(_dwColor&0xff0000)>>16`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L30) **binary_expression** `_dwColor&0xff0000`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L30) **call_expression** `(WORD)((_dwColor&0xff0000)>>16)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L31) **assignment_expression** `wG = (WORD)((_dwColor&0xff00)>>8)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L31) **binary_expression** `(_dwColor&0xff00)>>8`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L31) **binary_expression** `_dwColor&0xff00`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L31) **call_expression** `(WORD)((_dwColor&0xff00)>>8)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L32) **assignment_expression** `wB = (WORD)(_dwColor&0xff)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L32) **binary_expression** `_dwColor&0xff`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L32) **call_expression** `(WORD)(_dwColor&0xff)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L34) **assignment_expression** `wR = wR >> 3`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L34) **binary_expression** `wR >> 3`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L35) **assignment_expression** `wG = wG >> 3`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L35) **binary_expression** `wG >> 3`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L36) **assignment_expression** `wB = wB >> 3`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L36) **binary_expression** `wB >> 3`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L38) **binary_expression** `(wR<<10) + (wG<<5)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L38) **binary_expression** `(wR<<10) + (wG<<5) + wB`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L38) **binary_expression** `wG<<5`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L38) **binary_expression** `wR<<10`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L38) **return_statement** `return (wR<<10) + (wG<<5) + wB;`

### color_argb_int — [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L41-L45)

`DWORD color_argb_int( int _nColorA, int _nColorR, int _nColorG, int _nColorB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **binary_expression** `(_nColorA << 24) \| (_nColorR << 16)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **binary_expression** `(_nColorA << 24) \| (_nColorR << 16) \| (_nColorG << 8)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **binary_expression** `(_nColorA << 24) \| (_nColorR << 16) \| (_nColorG << 8) \| (_nColorB)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **binary_expression** `_nColorA << 24`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **binary_expression** `_nColorG << 8`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **binary_expression** `_nColorR << 16`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L43) **init_declarator** `dwColor = (_nColorA << 24) \| (_nColorR << 16) \| (_nColorG << 8) \| (_nColorB)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L44) **return_statement** `return dwColor;`

### color_argb_float — [L47–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L47-L55)

`DWORD color_argb_float( float _fColorA, float _fColorR, float _fColorG, float _fColorB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L49) **binary_expression** `_fColorA*255.0f`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L49) **call_expression** `int(_fColorA*255.0f)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L49) **init_declarator** `nA = int(_fColorA*255.0f)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L50) **binary_expression** `_fColorR*255.0f`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L50) **call_expression** `int(_fColorR*255.0f)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L50) **init_declarator** `nR = int(_fColorR*255.0f)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L51) **binary_expression** `_fColorG*255.0f`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L51) **call_expression** `int(_fColorG*255.0f)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L51) **init_declarator** `nG = int(_fColorG*255.0f)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L52) **binary_expression** `_fColorB*255.0f`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L52) **call_expression** `int(_fColorB*255.0f)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L52) **init_declarator** `nB = int(_fColorB*255.0f)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L54) **call_expression** `color_argb_int( nA, nR, nG, nB )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L54) **return_statement** `return color_argb_int( nA, nR, nG, nB );`

### color_argb_rgb — [L57–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L57-L61)

`DWORD color_argb_rgb( COLORREF _color )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **binary_expression** `(255 << 24) \| (GetRValue(_color) << 16)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **binary_expression** `(255 << 24) \| (GetRValue(_color) << 16) \| (GetGValue(_color) << 8)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **binary_expression** `(255 << 24) \| (GetRValue(_color) << 16) \| (GetGValue(_color) << 8) \| (GetBValue(_color))`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **binary_expression** `255 << 24`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **binary_expression** `GetGValue(_color) << 8`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **binary_expression** `GetRValue(_color) << 16`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **call_expression** `GetBValue(_color)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **call_expression** `GetGValue(_color)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **call_expression** `GetRValue(_color)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59) **init_declarator** `dwColor = (255 << 24) \| (GetRValue(_color) << 16) \| (GetGValue(_color) << 8) \| (GetBValue(_color))`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L60) **return_statement** `return dwColor;`

### color_get_int_a — [L63–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L63-L67)

`int color_get_int_a( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L65) **binary_expression** `(_dwColor) >> 24`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L65) **init_declarator** `nColor = ((_dwColor) >> 24)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L66) **return_statement** `return nColor;`

### color_get_int_r — [L69–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L69-L73)

`int color_get_int_r( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L71) **binary_expression** `((_dwColor) >> 16) & 0xff`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L71) **binary_expression** `(_dwColor) >> 16`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L71) **init_declarator** `nColor = (((_dwColor) >> 16) & 0xff)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L72) **return_statement** `return nColor;`

### color_get_int_g — [L75–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L75-L79)

`int color_get_int_g( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L77) **binary_expression** `((_dwColor) >> 8) & 0xff`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L77) **binary_expression** `(_dwColor) >> 8`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L77) **init_declarator** `nColor = (((_dwColor) >> 8) & 0xff)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L78) **return_statement** `return nColor;`

### color_get_int_b — [L81–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L81-L85)

`int color_get_int_b( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L83) **binary_expression** `(_dwColor) & 0xff`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L83) **init_declarator** `nColor = ((_dwColor) & 0xff)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L84) **return_statement** `return nColor;`

### color_get_float_a — [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L87-L90)

`float color_get_float_a( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L89) **binary_expression** `color_get_int_a(_dwColor) / 255.0f`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L89) **call_expression** `color_get_int_a(_dwColor)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L89) **call_expression** `float( color_get_int_a(_dwColor) / 255.0f )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L89) **return_statement** `return float( color_get_int_a(_dwColor) / 255.0f );`

### color_get_float_r — [L92–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L92-L95)

`float color_get_float_r( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L94) **binary_expression** `color_get_int_r(_dwColor) / 255.0f`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L94) **call_expression** `color_get_int_r(_dwColor)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L94) **call_expression** `float( color_get_int_r(_dwColor) / 255.0f )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L94) **return_statement** `return float( color_get_int_r(_dwColor) / 255.0f );`

### color_get_float_g — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L97-L100)

`float color_get_float_g( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L99) **binary_expression** `color_get_int_g(_dwColor) / 255.0f`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L99) **call_expression** `color_get_int_g(_dwColor)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L99) **call_expression** `float( color_get_int_g(_dwColor) / 255.0f )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L99) **return_statement** `return float( color_get_int_g(_dwColor) / 255.0f );`

### color_get_float_b — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L102-L105)

`float color_get_float_b( DWORD _dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L104) **binary_expression** `color_get_int_b(_dwColor) / 255.0f`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L104) **call_expression** `color_get_int_b(_dwColor)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L104) **call_expression** `float( color_get_int_b(_dwColor) / 255.0f )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L104) **return_statement** `return float( color_get_int_b(_dwColor) / 255.0f );`

## Call-name cross-reference candidates
- [`GetBValue`](../../symbols/c8.md#sym-c8e478c47f50c6f2edd200531d6a7ad9e5299b68): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59)
- [`GetGValue`](../../symbols/56.md#sym-56244c902b933fb7df1a028077b7d5ed956b74e4): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59)
- [`GetRValue`](../../symbols/3c.md#sym-3c87e04314c458251011b83faf4688ec0166b1b0): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L59)
- [`WORD`](../../symbols/98.md#sym-986b96d045e3b44c351b49c804df41703506da7c): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L18), [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L19), [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L20), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L30), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L31), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L32)
- [`color_argb_int`](../../symbols/b8.md#sym-b8e1c0c06faa2747428a9281e39494d42a2c9407): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L54)
- [`color_get_int_a`](../../symbols/4d.md#sym-4dd992732424ca81c75b44f2343c98c99d287a0d): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L89)
- [`color_get_int_b`](../../symbols/41.md#sym-413c59f2580f88c080a9b3ee61480fc712d615c7): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L104)
- [`color_get_int_g`](../../symbols/1b.md#sym-1b4f9d542387498aafa83634532650b2034ab862): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L99)
- [`color_get_int_r`](../../symbols/d1.md#sym-d1de2ce6eea3c1ec37e2ae1c61cad5dc548f807e): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L94)
- [`float`](../../symbols/68.md#sym-685e80366130387cb75c055248326976d16fdf8d): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L89), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L94), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L99), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L104)
- [`int`](../../symbols/46.md#sym-46f8ab7c0cff9df7cd124852e26022a6bf89e315): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.cpp#L52)
