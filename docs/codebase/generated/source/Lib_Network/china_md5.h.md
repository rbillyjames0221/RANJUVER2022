# RanSource/Lib_Network/china_md5.h

Source: [RanSource/Lib_Network/china_md5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h)

- Encoding: `utf-8-sig`; lines: 246
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L7) `memory.h` — external/unresolved
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L8) `string` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L5-L6) **preproc_def** `#define _4A83ED61477FA930_F472C929D56B1227_44A6_A2AA_B2EC_C401_`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L6-L7) **preproc_def** `#define _CRT_SECURE_DEPRECATE_MEMORY`
- [L13–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L13-L18) **struct_specifier** `MD5Context`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L15) **field_declaration** `unsigned long state[4];`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L16) **field_declaration** `unsigned long count[2];`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L17) **field_declaration** `unsigned char buffer[64];`
- [L20–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L20-L243) **class_specifier** `MD5`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L76) **field_declaration** `mutable unsigned char digest[16];`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L4) `#ifndef _4A83ED61477FA930_F472C929D56B1227_44A6_A2AA_B2EC_C401_`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L5) `#define _4A83ED61477FA930_F472C929D56B1227_44A6_A2AA_B2EC_C401_`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L6) `#define _CRT_SECURE_DEPRECATE_MEMORY`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L246) `#endif`

## Function list
- [L23–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L23-L30) `MD5()` → [`MD5`](../../symbols/b7.md#sym-b773bed04a48de200b96981bb79467413a222066)
- [L31–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L31-L57) `void update( const unsigned char* input, size_t inputLen )` → [`update`](../../symbols/0a.md#sym-0a25ba5991316bdda4a9b3abcee2106016df28a0)
- [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L58-L63) `unsigned char* get() const` → [`get`](../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L64–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L64-L74) `std::string asString() const` → [`asString`](../../symbols/0b.md#sym-0bca93700cfc31e700b32e3cd516c0b3ecb38c8e)
- [L77–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L77-L96) `unsigned char* pget()` → [`pget`](../../symbols/a6.md#sym-a63a44e27f4894c8390d93167cf11f8c706498b3)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L97-L100) `static unsigned long F( unsigned long x, unsigned long y, unsigned long z )` → [`F`](../../symbols/e6.md#sym-e69f20e9f683920d3fb4329abd951e878b1f9372)
- [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L101-L104) `static unsigned long G( unsigned long x, unsigned long y, unsigned long z )` → [`G`](../../symbols/a3.md#sym-a36a6718f54524d846894fb04b5b885b4e43e63b)
- [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L105-L108) `static unsigned long H( unsigned long x, unsigned long y, unsigned long z)` → [`H`](../../symbols/7c.md#sym-7cf184f4c67ad58283ecb19349720b0cae756829)
- [L109–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L109-L112) `static unsigned long I( unsigned long x, unsigned long y, unsigned long z)` → [`I`](../../symbols/ca.md#sym-ca73ab65568cd125c2d27a22bbd9e863c10b675d)
- [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L113-L116) `static unsigned long ROTATE_LEFT( unsigned long x, unsigned long n )` → [`ROTATE_LEFT`](../../symbols/82.md#sym-82fc6491edcb0eed55a37c1b5dc7edd29d8c797c)
- [L117–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L117-L122) `static void FF( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )` → [`FF`](../../symbols/d6.md#sym-d6a871e0aaac2cce35a871b17990806bc10a1705)
- [L123–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L123-L128) `static void GG( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )` → [`GG`](../../symbols/c7.md#sym-c762569522da161c2f2c92d76d40d8f5cc092c5c)
- [L129–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L129-L134) `static void HH( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )` → [`HH`](../../symbols/fc.md#sym-fc5d4b9117ba9e87388174aee4f4970bdfe8d066)
- [L135–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L135-L140) `static void II( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )` → [`II`](../../symbols/e9.md#sym-e95267a3d7c90357edbf0c964cb1dce18c03ec87)
- [L141–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L141-L226) `static void transform( unsigned long state[4], const unsigned char block[64] )` → [`transform`](../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155)
- [L227–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L227-L236) `static void encode( unsigned char* output, const unsigned long *input, size_t len )` → [`encode`](../../symbols/a8.md#sym-a8923bb6da5574628a6fe481bd8aa669ffb468fa)
- [L237–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L237-L242) `static void decode( unsigned long* output, const unsigned char* input, size_t len )` → [`decode`](../../symbols/e4.md#sym-e4e9751395bb2da42831b71b73a599f83d48e68a)

### MD5 — [L23–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L23-L30)

`MD5()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L25) **assignment_expression** `count[0] = count[1] = 0`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L25) **assignment_expression** `count[1] = 0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L26) **assignment_expression** `state[0] = 0x67452301`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L27) **assignment_expression** `state[1] = 0xefcdab89`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L28) **assignment_expression** `state[2] = 0x98badcfe`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L29) **assignment_expression** `state[3] = 0x10325476`

### update — [L31–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L31-L57)

`void update( const unsigned char* input, size_t inputLen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L35) **assignment_expression** `index = (unsigned int)( ( count[0] >> 3 ) & 0x3F )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L35) **binary_expression** `( count[0] >> 3 ) & 0x3F`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L35) **binary_expression** `count[0] >> 3`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L35) **cast_expression** `(unsigned int)( ( count[0] >> 3 ) & 0x3F )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L37) **assignment_expression** `count[0] += ( (unsigned long)inputLen << 3 )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L37) **binary_expression** `( count[0] += ( (unsigned long)inputLen << 3 ) ) < ( (unsigned long)inputLen << 3 )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L37) **binary_expression** `(unsigned long)inputLen << 3`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L37) **cast_expression** `(unsigned long)inputLen`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L37) **if_statement** `if( ( count[0] += ( (unsigned long)inputLen << 3 ) ) < ( (unsigned long)inputLen << 3 ) )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L38) **update_expression** `++count[1]`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L39) **assignment_expression** `count[1] += ( (unsigned long)inputLen >> 29 )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L39) **binary_expression** `(unsigned long)inputLen >> 29`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L39) **cast_expression** `(unsigned long)inputLen`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L41) **assignment_expression** `partLen = 64 - index`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L41) **binary_expression** `64 - index`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L43) **binary_expression** `inputLen >= partLen`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L43) **if_statement** `if( inputLen >= partLen )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L45) **call_expression** `memcpy( &buffer[index], input, partLen )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L46) **call_expression** `transform( state, buffer )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L48) **assignment_expression** `i += 64`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L48) **assignment_expression** `i = partLen`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L48) **binary_expression** `i + 63`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L48) **binary_expression** `i + 63 < inputLen`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L48) **for_statement** `for( i = partLen; i + 63 < inputLen; i += 64 )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L49) **call_expression** `transform( state, &input[i] )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L51) **assignment_expression** `index = 0`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L54) **assignment_expression** `i = 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L56) **binary_expression** `inputLen - i`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L56) **call_expression** `memcpy( &buffer[index], &input[i], inputLen - i )`

### get — [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L58-L63)

`unsigned char* get() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L60) **init_declarator** `m( *this )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L61) **call_expression** `m.pget()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L61) **call_expression** `memcpy( digest, m.pget(), sizeof( digest ) )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L61) **sizeof_expression** `sizeof( digest )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L62) **return_statement** `return digest;`

### asString — [L64–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L64-L74)

`std::string asString() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L66) **call_expression** `get()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L66) **init_declarator** `* hash = get()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L68) **binary_expression** `i < 16`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L68) **for_statement** `for( int i = 0; i < 16; ++i )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L68) **init_declarator** `i = 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L68) **update_expression** `++i`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L70) **assignment_expression** `result += ( hash[i] / 16 ) < 10 ? "<string>" + ( hash[i] / 16 ) : "<string>" + ( hash[i] / 16 ) - 10`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L70) **binary_expression** `"<string>" + ( hash[i] / 16 )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L70) **binary_expression** `"<string>" + ( hash[i] / 16 ) - 10`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L70) **binary_expression** `( hash[i] / 16 ) < 10`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L70) **binary_expression** `hash[i] / 16`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L70) **conditional_expression** `( hash[i] / 16 ) < 10 ? "<string>" + ( hash[i] / 16 ) : "<string>" + ( hash[i] / 16 ) - 10`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L71) **assignment_expression** `result += ( hash[i] % 16 ) < 10 ? "<string>" + ( hash[i] % 16 ) : "<string>" + ( hash[i] % 16 ) - 10`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L71) **binary_expression** `"<string>" + ( hash[i] % 16 )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L71) **binary_expression** `"<string>" + ( hash[i] % 16 ) - 10`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L71) **binary_expression** `( hash[i] % 16 ) < 10`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L71) **binary_expression** `hash[i] % 16`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L71) **conditional_expression** `( hash[i] % 16 ) < 10 ? "<string>" + ( hash[i] % 16 ) : "<string>" + ( hash[i] % 16 ) - 10`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L73) **return_statement** `return result;`

### pget — [L77–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L77-L96)

`unsigned char* pget()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L82) **call_expression** `encode( bits, count, 8 )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L84) **assignment_expression** `index = (unsigned int)( ( count[0] >> 3 ) & 0x3f )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L84) **binary_expression** `( count[0] >> 3 ) & 0x3f`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L84) **binary_expression** `count[0] >> 3`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L84) **cast_expression** `(unsigned int)( ( count[0] >> 3 ) & 0x3f )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L85) **assignment_expression** `padLen = ( index < 56 ) ? ( 56 - index ) : ( 120 - index )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L85) **binary_expression** `120 - index`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L85) **binary_expression** `56 - index`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L85) **binary_expression** `index < 56`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L85) **conditional_expression** `( index < 56 ) ? ( 56 - index ) : ( 120 - index )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L87) **init_declarator** `PADDING[64] = { 0x80 }`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L88) **call_expression** `update( PADDING, padLen )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L90) **call_expression** `update( bits, 8 )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L92) **call_expression** `encode( digest, state, 16 )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L94) **call_expression** `memset( (MD5Context*)this, 0, sizeof( MD5Context ) )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L94) **cast_expression** `(MD5Context*)this`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L94) **sizeof_expression** `sizeof( MD5Context )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L95) **return_statement** `return digest;`

### F — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L97-L100)

`static unsigned long F( unsigned long x, unsigned long y, unsigned long z )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L99) **binary_expression** `( x & y ) \| ( ~x & z )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L99) **binary_expression** `x & y`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L99) **binary_expression** `~x & z`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L99) **return_statement** `return ( x & y ) \| ( ~x & z );`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L99) **unary_expression** `~x`

### G — [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L101-L104)

`static unsigned long G( unsigned long x, unsigned long y, unsigned long z )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L103) **binary_expression** `( x & z) \| ( y & ~z )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L103) **binary_expression** `x & z`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L103) **binary_expression** `y & ~z`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L103) **return_statement** `return ( x & z) \| ( y & ~z );`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L103) **unary_expression** `~z`

### H — [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L105-L108)

`static unsigned long H( unsigned long x, unsigned long y, unsigned long z)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L107) **binary_expression** `x ^ y`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L107) **binary_expression** `x ^ y ^ z`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L107) **return_statement** `return x ^ y ^ z;`

### I — [L109–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L109-L112)

`static unsigned long I( unsigned long x, unsigned long y, unsigned long z)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L111) **binary_expression** `x \| ~z`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L111) **binary_expression** `y ^ ( x \| ~z )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L111) **return_statement** `return y ^ ( x \| ~z );`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L111) **unary_expression** `~z`

### ROTATE_LEFT — [L113–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L113-L116)

`static unsigned long ROTATE_LEFT( unsigned long x, unsigned long n )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L115) **binary_expression** `( x << n ) \| ( x >> ( 32 - n ) )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L115) **binary_expression** `32 - n`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L115) **binary_expression** `x << n`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L115) **binary_expression** `x >> ( 32 - n )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L115) **return_statement** `return ( x << n ) \| ( x >> ( 32 - n ) );`

### FF — [L117–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L117-L122)

`static void FF( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L119) **assignment_expression** `a += F( b , c , d ) + x + (unsigned long)ac`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L119) **binary_expression** `F( b , c , d ) + x`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L119) **binary_expression** `F( b , c , d ) + x + (unsigned long)ac`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L119) **call_expression** `F( b , c , d )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L119) **cast_expression** `(unsigned long)ac`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L120) **assignment_expression** `a = ROTATE_LEFT( a, s )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L120) **call_expression** `ROTATE_LEFT( a, s )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L121) **assignment_expression** `a += b`

### GG — [L123–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L123-L128)

`static void GG( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L125) **assignment_expression** `a += G( b , c , d ) + x + (unsigned long)ac`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L125) **binary_expression** `G( b , c , d ) + x`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L125) **binary_expression** `G( b , c , d ) + x + (unsigned long)ac`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L125) **call_expression** `G( b , c , d )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L125) **cast_expression** `(unsigned long)ac`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L126) **assignment_expression** `a = ROTATE_LEFT( a, s )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L126) **call_expression** `ROTATE_LEFT( a, s )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L127) **assignment_expression** `a += b`

### HH — [L129–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L129-L134)

`static void HH( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L131) **assignment_expression** `a += H( b , c , d ) + x + (unsigned long)ac`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L131) **binary_expression** `H( b , c , d ) + x`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L131) **binary_expression** `H( b , c , d ) + x + (unsigned long)ac`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L131) **call_expression** `H( b , c , d )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L131) **cast_expression** `(unsigned long)ac`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L132) **assignment_expression** `a = ROTATE_LEFT( a, s )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L132) **call_expression** `ROTATE_LEFT( a, s )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L133) **assignment_expression** `a += b`

### II — [L135–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L135-L140)

`static void II( unsigned long& a, unsigned long b, unsigned long c, unsigned long d, unsigned long x, unsigned long s, unsigned long ac )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L137) **assignment_expression** `a += I( b , c , d ) + x + (unsigned long)ac`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L137) **binary_expression** `I( b , c , d ) + x`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L137) **binary_expression** `I( b , c , d ) + x + (unsigned long)ac`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L137) **call_expression** `I( b , c , d )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L137) **cast_expression** `(unsigned long)ac`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L138) **assignment_expression** `a = ROTATE_LEFT( a, s )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L138) **call_expression** `ROTATE_LEFT( a, s )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L139) **assignment_expression** `a += b`

### transform — [L141–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L141-L226)

`static void transform( unsigned long state[4], const unsigned char block[64] )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L143) **init_declarator** `a = state[0]`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L143) **init_declarator** `b = state[1]`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L143) **init_declarator** `c = state[2]`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L143) **init_declarator** `d = state[3]`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L145) **call_expression** `decode( x, block, 64 )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L148) **call_expression** `FF( a, b, c, d, x[0], 7, 0xd76aa478 )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L149) **call_expression** `FF( d, a, b, c, x[1], 12, 0xe8c7b756 )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L150) **call_expression** `FF( c, d, a, b, x[2], 17, 0x242070db )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L151) **call_expression** `FF( b, c, d, a, x[3], 22, 0xc1bdceee )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L152) **call_expression** `FF( a, b, c, d, x[4], 7, 0xf57c0faf )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L153) **call_expression** `FF( d, a, b, c, x[5], 12, 0x4787c62a )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L154) **call_expression** `FF( c, d, a, b, x[6], 17, 0xa8304613 )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L155) **call_expression** `FF( b, c, d, a, x[7], 22, 0xfd469501 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L156) **call_expression** `FF( a, b, c, d, x[8], 7, 0x698098d8 )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L157) **call_expression** `FF( d, a, b, c, x[9], 12, 0x8b44f7af )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L158) **call_expression** `FF( c, d, a, b, x[10], 17, 0xffff5bb1 )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L159) **call_expression** `FF( b, c, d, a, x[11], 22, 0x895cd7be )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L160) **call_expression** `FF( a, b, c, d, x[12], 7, 0x6b901122 )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L161) **call_expression** `FF( d, a, b, c, x[13], 12, 0xfd987193 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L162) **call_expression** `FF( c, d, a, b, x[14], 17, 0xa679438e )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L163) **call_expression** `FF( b, c, d, a, x[15], 22, 0x49b40821 )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L166) **call_expression** `GG( a, b, c, d, x[1], 5, 0xf61e2562 )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L167) **call_expression** `GG( d, a, b, c, x[6], 9, 0xc040b340 )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L168) **call_expression** `GG( c, d, a, b, x[11], 14, 0x265e5a51 )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L169) **call_expression** `GG( b, c, d, a, x[0], 20, 0xe9b6c7aa )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L170) **call_expression** `GG( a, b, c, d, x[5], 5, 0xd62f105d )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L171) **call_expression** `GG( d, a, b, c, x[10], 9, 0x2441453 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L172) **call_expression** `GG( c, d, a, b, x[15], 14, 0xd8a1e681 )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L173) **call_expression** `GG( b, c, d, a, x[4], 20, 0xe7d3fbc8 )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L174) **call_expression** `GG( a, b, c, d, x[9], 5, 0x21e1cde6 )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L175) **call_expression** `GG( d, a, b, c, x[14], 9, 0xc33707d6 )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L176) **call_expression** `GG( c, d, a, b, x[3], 14, 0xf4d50d87 )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L178) **call_expression** `GG( b, c, d, a, x[8], 20, 0x455a14ed )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L179) **call_expression** `GG( a, b, c, d, x[13], 5, 0xa9e3e905 )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L180) **call_expression** `GG( d, a, b, c, x[2], 9, 0xfcefa3f8 )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L181) **call_expression** `GG( c, d, a, b, x[7], 14, 0x676f02d9 )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L182) **call_expression** `GG( b, c, d, a, x[12], 20, 0x8d2a4c8a )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L185) **call_expression** `HH( a, b, c, d, x[5], 4, 0xfffa3942 )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L186) **call_expression** `HH( d, a, b, c, x[8], 11, 0x8771f681 )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L187) **call_expression** `HH( c, d, a, b, x[11], 16, 0x6d9d6122 )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L188) **call_expression** `HH( b, c, d, a, x[14], 23, 0xfde5380c )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L189) **call_expression** `HH( a, b, c, d, x[1], 4, 0xa4beea44 )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L190) **call_expression** `HH( d, a, b, c, x[4], 11, 0x4bdecfa9 )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L191) **call_expression** `HH( c, d, a, b, x[7], 16, 0xf6bb4b60 )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L192) **call_expression** `HH( b, c, d, a, x[10], 23, 0xbebfbc70 )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L193) **call_expression** `HH( a, b, c, d, x[13], 4, 0x289b7ec6 )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L194) **call_expression** `HH( d, a, b, c, x[0], 11, 0xeaa127fa )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L195) **call_expression** `HH( c, d, a, b, x[3], 16, 0xd4ef3085 )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L196) **call_expression** `HH( b, c, d, a, x[6], 23, 0x4881d05 )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L197) **call_expression** `HH( a, b, c, d, x[9], 4, 0xd9d4d039 )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L198) **call_expression** `HH( d, a, b, c, x[12], 11, 0xe6db99e5 )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L199) **call_expression** `HH( c, d, a, b, x[15], 16, 0x1fa27cf8 )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L200) **call_expression** `HH( b, c, d, a, x[2], 23, 0xc4ac5665 )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L203) **call_expression** `II( a, b, c, d, x[0], 6, 0xf4292244 )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L204) **call_expression** `II( d, a, b, c, x[7], 10, 0x432aff97 )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L205) **call_expression** `II( c, d, a, b, x[14], 15, 0xab9423a7 )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L206) **call_expression** `II( b, c, d, a, x[5], 21, 0xfc93a039 )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L207) **call_expression** `II( a, b, c, d, x[12], 6, 0x655b59c3 )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L208) **call_expression** `II( d, a, b, c, x[3], 10, 0x8f0ccc92 )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L209) **call_expression** `II( c, d, a, b, x[10], 15, 0xffeff47d )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L210) **call_expression** `II( b, c, d, a, x[1], 21, 0x85845dd1 )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L211) **call_expression** `II( a, b, c, d, x[8], 6, 0x6fa87e4f )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L212) **call_expression** `II( d, a, b, c, x[15], 10, 0xfe2ce6e0 )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L213) **call_expression** `II( c, d, a, b, x[6], 15, 0xa3014314 )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L214) **call_expression** `II( b, c, d, a, x[13], 21, 0x4e0811a1 )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L215) **call_expression** `II( a, b, c, d, x[4], 6, 0xf7537e82 )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L216) **call_expression** `II( d, a, b, c, x[11], 10, 0xbd3af235 )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L217) **call_expression** `II( c, d, a, b, x[2], 15, 0x2ad7d2bb )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L218) **call_expression** `II( b, c, d, a, x[9], 21, 0xeb86d391 )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L220) **assignment_expression** `state[0] += a`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L221) **assignment_expression** `state[1] += b`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L222) **assignment_expression** `state[2] += c`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L223) **assignment_expression** `state[3] += d`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L225) **call_expression** `memset( x, 0, sizeof( x ) )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L225) **sizeof_expression** `sizeof( x )`

### encode — [L227–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L227-L236)

`static void encode( unsigned char* output, const unsigned long *input, size_t len )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L229) **assignment_expression** `j += 4`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L229) **binary_expression** `j < len`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L229) **for_statement** `for( unsigned int i = 0, j = 0; j < len; ++i, j += 4)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L229) **init_declarator** `i = 0`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L229) **init_declarator** `j = 0`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L229) **update_expression** `++i`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L231) **assignment_expression** `output[j] = (unsigned char)( input[i] & 0xff)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L231) **binary_expression** `input[i] & 0xff`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L231) **cast_expression** `(unsigned char)( input[i] & 0xff)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L232) **assignment_expression** `output[j+1] = (unsigned char)( (input[i] >> 8 ) & 0xff )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L232) **binary_expression** `(input[i] >> 8 ) & 0xff`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L232) **binary_expression** `input[i] >> 8`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L232) **binary_expression** `j+1`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L232) **cast_expression** `(unsigned char)( (input[i] >> 8 ) & 0xff )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L233) **assignment_expression** `output[j+2] = (unsigned char)( (input[i] >> 16 ) & 0xff )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L233) **binary_expression** `(input[i] >> 16 ) & 0xff`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L233) **binary_expression** `input[i] >> 16`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L233) **binary_expression** `j+2`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L233) **cast_expression** `(unsigned char)( (input[i] >> 16 ) & 0xff )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L234) **assignment_expression** `output[j+3] = (unsigned char)( (input[i] >> 24 ) & 0xff )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L234) **binary_expression** `(input[i] >> 24 ) & 0xff`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L234) **binary_expression** `input[i] >> 24`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L234) **binary_expression** `j+3`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L234) **cast_expression** `(unsigned char)( (input[i] >> 24 ) & 0xff )`

### decode — [L237–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L237-L242)

`static void decode( unsigned long* output, const unsigned char* input, size_t len )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L239) **assignment_expression** `j += 4`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L239) **binary_expression** `j < len`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L239) **for_statement** `for( unsigned int i = 0, j = 0; j < len; ++i, j += 4 )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L239) **init_declarator** `i = 0`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L239) **init_declarator** `j = 0`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L239) **update_expression** `++i`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L240) **binary_expression** `input[j+1] << 8`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L240) **binary_expression** `input[j] \| ( input[j+1] << 8)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L240) **binary_expression** `j+1`
- [L240–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L240-L241) **assignment_expression** `output[i] = input[j] \| ( input[j+1] << 8) \| ( input[j+2] << 16 ) \| ( input[j+3] << 24 )`
- [L240–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L240-L241) **binary_expression** `input[j] \| ( input[j+1] << 8) \| ( input[j+2] << 16 )`
- [L240–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L240-L241) **binary_expression** `input[j] \| ( input[j+1] << 8) \| ( input[j+2] << 16 ) \| ( input[j+3] << 24 )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L241) **binary_expression** `input[j+2] << 16`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L241) **binary_expression** `input[j+3] << 24`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L241) **binary_expression** `j+2`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L241) **binary_expression** `j+3`

## Call-name cross-reference candidates
- [`F`](../../symbols/e6.md#sym-e69f20e9f683920d3fb4329abd951e878b1f9372): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L119)
- [`FF`](../../symbols/d6.md#sym-d6a871e0aaac2cce35a871b17990806bc10a1705): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L148), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L149), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L150), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L151), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L152), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L154), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L155), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L156), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L157), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L158), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L159), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L160), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L161), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L162), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L163)
- [`G`](../../symbols/a3.md#sym-a36a6718f54524d846894fb04b5b885b4e43e63b): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L125)
- [`GG`](../../symbols/c7.md#sym-c762569522da161c2f2c92d76d40d8f5cc092c5c): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L166), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L167), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L170), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L171), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L172), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L173), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L174), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L175), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L176), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L178), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L179), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L180), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L181), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L182)
- [`H`](../../symbols/7c.md#sym-7cf184f4c67ad58283ecb19349720b0cae756829): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L131)
- [`HH`](../../symbols/fc.md#sym-fc5d4b9117ba9e87388174aee4f4970bdfe8d066): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L185), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L186), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L187), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L188), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L189), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L190), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L191), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L192), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L193), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L194), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L195), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L196), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L197), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L198), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L199), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L200)
- [`I`](../../symbols/ca.md#sym-ca73ab65568cd125c2d27a22bbd9e863c10b675d): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L137)
- [`II`](../../symbols/e9.md#sym-e95267a3d7c90357edbf0c964cb1dce18c03ec87): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L203), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L204), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L205), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L206), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L207), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L208), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L209), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L210), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L211), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L212), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L213), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L214), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L216), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L218)
- [`ROTATE_LEFT`](../../symbols/82.md#sym-82fc6491edcb0eed55a37c1b5dc7edd29d8c797c): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L120), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L126), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L132), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L138)
- [`decode`](../../symbols/e4.md#sym-e4e9751395bb2da42831b71b73a599f83d48e68a): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L145)
- [`encode`](../../symbols/a8.md#sym-a8923bb6da5574628a6fe481bd8aa669ffb468fa): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L82), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L92)
- [`get`](../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L66)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L45), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L56), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L61)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L94), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L225)
- [`pget`](../../symbols/a6.md#sym-a63a44e27f4894c8390d93167cf11f8c706498b3): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L61)
- [`transform`](../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L46), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L49)
- [`update`](../../symbols/0a.md#sym-0a25ba5991316bdda4a9b3abcee2106016df28a0): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L88), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L90)

## Lexical fallback (review macro or parser coverage)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L31) `void update( const unsigned char* input, size_t inputLen )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L53) `else`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L58) `unsigned char* get() const`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L77) `unsigned char* pget()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L227) `static void encode( unsigned char* output, const unsigned long *input, size_t len )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/china_md5.h#L237) `static void decode( unsigned long* output, const unsigned char* input, size_t len )`
