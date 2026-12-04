# RanSource/Lib_Engine/TextTexture/TextColor.h

Source: [RanSource/Lib_Engine/TextTexture/TextColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h)

- Encoding: `cp949`; lines: 108
- Parsed function definitions: 18; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L2-L3) **preproc_def** `#define _TEXT_COLOR_H_`
- [L12–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L12-L46) **struct_specifier** `COLOR_16`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L14) **field_declaration** `WORD argb;`
- [L54–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L54-L88) **struct_specifier** `COLOR_32`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L56) **field_declaration** `DWORD argb;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L97) **declaration** `extern COLOR_32 Conv16to32( COLOR_16 src );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L106) **declaration** `extern COLOR_16 Conv32to16( COLOR_32 src );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L1) `#ifndef _TEXT_COLOR_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L2) `#define _TEXT_COLOR_H_`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L108) `#endif`

## Function list
- [L16–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L16-L19) `COLOR_16() : argb( 0 )` → [`COLOR_16`](../../../symbols/a8.md#sym-a8e1c9c18390f2efa15d510734424c099bb6887c)
- [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L21-L24) `COLOR_16( WORD _argb ) : argb( _argb )` → [`COLOR_16`](../../../symbols/a8.md#sym-a8e1c9c18390f2efa15d510734424c099bb6887c)
- [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L26-L29) `COLOR_16( BYTE a, BYTE r, BYTE g, BYTE b )` → [`COLOR_16`](../../../symbols/a8.md#sym-a8e1c9c18390f2efa15d510734424c099bb6887c)
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L31-L34) `operator WORD() const` → [`WORD`](../../../symbols/98.md#sym-986b96d045e3b44c351b49c804df41703506da7c)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L36-L40) `COLOR_16& operator = ( const WORD& _argb )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42) `BYTE GetA()` → [`GetA`](../../../symbols/77.md#sym-7761880d9d1cc5ecaae965db6163c0b9b382d7b5)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43) `BYTE GetR()` → [`GetR`](../../../symbols/ad.md#sym-adae0b3f0ca965b89be6522aba97739ed9517e0a)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44) `BYTE GetG()` → [`GetG`](../../../symbols/d1.md#sym-d10c28b4863395f0289381b004b7a4f7f50220b0)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L45) `BYTE GetB()` → [`GetB`](../../../symbols/2e.md#sym-2e5e3802fbded3cbb23cc2a3ff3e342b0510f377)
- [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L58-L61) `COLOR_32() : argb( 0 )` → [`COLOR_32`](../../../symbols/c2.md#sym-c25f41e1e46b5288937b7c57d88d0b0c4f89e9dd)
- [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L63-L66) `COLOR_32( DWORD _argb ) : argb( _argb )` → [`COLOR_32`](../../../symbols/c2.md#sym-c25f41e1e46b5288937b7c57d88d0b0c4f89e9dd)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L68-L71) `COLOR_32( BYTE a, BYTE r, BYTE g, BYTE b )` → [`COLOR_32`](../../../symbols/c2.md#sym-c25f41e1e46b5288937b7c57d88d0b0c4f89e9dd)
- [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L73-L76) `operator DWORD() const` → [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a)
- [L78–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L78-L82) `COLOR_32& operator = ( const DWORD& _argb )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L84) `BYTE GetA()` → [`GetA`](../../../symbols/77.md#sym-7761880d9d1cc5ecaae965db6163c0b9b382d7b5)
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L85) `BYTE GetR()` → [`GetR`](../../../symbols/ad.md#sym-adae0b3f0ca965b89be6522aba97739ed9517e0a)
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L86) `BYTE GetG()` → [`GetG`](../../../symbols/d1.md#sym-d10c28b4863395f0289381b004b7a4f7f50220b0)
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L87) `BYTE GetB()` → [`GetB`](../../../symbols/2e.md#sym-2e5e3802fbded3cbb23cc2a3ff3e342b0510f377)

### COLOR_16 — [L16–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L16-L19)

`COLOR_16() : argb( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### COLOR_16 — [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L21-L24)

`COLOR_16( WORD _argb ) : argb( _argb )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### COLOR_16 — [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L26-L29)

`COLOR_16( BYTE a, BYTE r, BYTE g, BYTE b )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **assignment_expression** `argb = (WORD)( ( ( a & 0xF ) << 12 ) \| ( ( r & 0xF ) << 8 ) \| ( ( g & 0xF ) << 4 ) \| ( b & 0xF ) )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `( ( a & 0xF ) << 12 ) \| ( ( r & 0xF ) << 8 )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `( ( a & 0xF ) << 12 ) \| ( ( r & 0xF ) << 8 ) \| ( ( g & 0xF ) << 4 )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `( ( a & 0xF ) << 12 ) \| ( ( r & 0xF ) << 8 ) \| ( ( g & 0xF ) << 4 ) \| ( b & 0xF )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `( a & 0xF ) << 12`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `( g & 0xF ) << 4`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `( r & 0xF ) << 8`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `a & 0xF`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `b & 0xF`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `g & 0xF`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **binary_expression** `r & 0xF`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28) **call_expression** `(WORD)( ( ( a & 0xF ) << 12 ) \| ( ( r & 0xF ) << 8 ) \| ( ( g & 0xF ) << 4 ) \| ( b & 0xF ) )`

### operator WORD — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L31-L34)

`operator WORD() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L33) **return_statement** `return argb;`

### operator = — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L36-L40)

`COLOR_16& operator = ( const WORD& _argb )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L38) **assignment_expression** `argb = _argb`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L39) **return_statement** `return *this;`

### GetA — [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42)

`BYTE GetA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42) **binary_expression** `( argb >> 12 ) & 0xF`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42) **binary_expression** `argb >> 12`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42) **call_expression** `(BYTE)( ( argb >> 12 ) & 0xF )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42) **return_statement** `return (BYTE)( ( argb >> 12 ) & 0xF );`

### GetR — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43)

`BYTE GetR()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43) **binary_expression** `( argb >> 8 ) & 0xF`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43) **binary_expression** `argb >> 8`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43) **call_expression** `(BYTE)( ( argb >> 8 ) & 0xF )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43) **return_statement** `return (BYTE)( ( argb >> 8 ) & 0xF );`

### GetG — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44)

`BYTE GetG()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44) **binary_expression** `( argb >> 4 ) & 0xF`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44) **binary_expression** `argb >> 4`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44) **call_expression** `(BYTE)( ( argb >> 4 ) & 0xF )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44) **return_statement** `return (BYTE)( ( argb >> 4 ) & 0xF );`

### GetB — [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L45)

`BYTE GetB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L45) **binary_expression** `argb & 0xF`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L45) **call_expression** `(BYTE)( argb & 0xF )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L45) **return_statement** `return (BYTE)( argb & 0xF );`

### COLOR_32 — [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L58-L61)

`COLOR_32() : argb( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### COLOR_32 — [L63–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L63-L66)

`COLOR_32( DWORD _argb ) : argb( _argb )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### COLOR_32 — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L68-L71)

`COLOR_32( BYTE a, BYTE r, BYTE g, BYTE b )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **assignment_expression** `argb = (DWORD)( ( a << 24 ) \| ( r << 16 ) \| ( g << 8 ) \| ( b ) )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **binary_expression** `( a << 24 ) \| ( r << 16 )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **binary_expression** `( a << 24 ) \| ( r << 16 ) \| ( g << 8 )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **binary_expression** `( a << 24 ) \| ( r << 16 ) \| ( g << 8 ) \| ( b )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **binary_expression** `a << 24`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **binary_expression** `g << 8`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **binary_expression** `r << 16`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70) **call_expression** `(DWORD)( ( a << 24 ) \| ( r << 16 ) \| ( g << 8 ) \| ( b ) )`

### operator DWORD — [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L73-L76)

`operator DWORD() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L75) **return_statement** `return argb;`

### operator = — [L78–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L78-L82)

`COLOR_32& operator = ( const DWORD& _argb )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L80) **assignment_expression** `argb = _argb`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L81) **return_statement** `return *this;`

### GetA — [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L84)

`BYTE GetA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L84) **binary_expression** `argb >> 24`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L84) **call_expression** `(BYTE)( argb >> 24 )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L84) **return_statement** `return (BYTE)( argb >> 24 );`

### GetR — [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L85)

`BYTE GetR()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L85) **binary_expression** `argb >> 16`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L85) **call_expression** `(BYTE)( argb >> 16 )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L85) **return_statement** `return (BYTE)( argb >> 16 );`

### GetG — [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L86)

`BYTE GetG()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L86) **binary_expression** `argb >> 8`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L86) **call_expression** `(BYTE)( argb >> 8 )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L86) **return_statement** `return (BYTE)( argb >> 8 );`

### GetB — [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L87)

`BYTE GetB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L87) **call_expression** `(BYTE)( argb )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L87) **return_statement** `return (BYTE)( argb );`

## Call-name cross-reference candidates
- [`BYTE`](../../../symbols/1d.md#sym-1d7caa593761d5e9b3a933c7c28bf276e5fe0725): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L45), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L84), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L85), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L86), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L87)
- [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L70)
- [`WORD`](../../../symbols/98.md#sym-986b96d045e3b44c351b49c804df41703506da7c): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L28)

## Lexical fallback (review macro or parser coverage)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L36) `COLOR_16& operator = ( const WORD& _argb )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h#L78) `COLOR_32& operator = ( const DWORD& _argb )`
