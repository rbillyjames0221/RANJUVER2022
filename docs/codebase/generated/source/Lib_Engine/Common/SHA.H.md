# RanSource/Lib_Engine/Common/SHA.H

Source: [RanSource/Lib_Engine/Common/SHA.H](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H)

- Encoding: `utf-8-sig`; lines: 107
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L5) `string` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L4-L5) **preproc_def** `#define __SHA_H__`
- [L17–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L17-L54) **class_specifier** `CSHA`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L21) **declaration** `CSHA();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L23) **field_declaration** `void AddData(char const* pcData, int iDataLength);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L26) **field_declaration** `void FinalDigest(char* pcDigest);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L28) **field_declaration** `void Reset();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L31) **enumerator** `BLOCKSIZE=64`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L32) **enumerator** `SHA256LENGTH=8`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L34) **field_declaration** `unsigned int m_auiBuf[SHA256LENGTH];`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L35) **field_declaration** `unsigned int m_auiBits[2];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L36) **field_declaration** `unsigned char m_aucIn[BLOCKSIZE];`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L38) **field_declaration** `unsigned int CircularShift(unsigned int uiBits, unsigned int uiWord);`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L39) **field_declaration** `static unsigned int CH(unsigned int x, unsigned int y, unsigned int z);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L40) **field_declaration** `static unsigned int MAJ(unsigned int x, unsigned int y, unsigned int z);`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L41) **field_declaration** `static unsigned int SIG0(unsigned int x);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L42) **field_declaration** `static unsigned int SIG1(unsigned int x);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L43) **field_declaration** `static unsigned int sig0(unsigned int x);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L44) **field_declaration** `static unsigned int sig1(unsigned int x);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L45) **field_declaration** `static void Bytes2Word(unsigned char const* pcBytes, unsigned int& ruiWord);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L46) **field_declaration** `static void Word2Bytes(unsigned int const& ruiWord, unsigned char* pcBytes);`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L48) **field_declaration** `void Transform();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L50) **field_declaration** `static const unsigned int sm_K256[64];`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L51) **field_declaration** `static const unsigned int sm_H256[SHA256LENGTH];`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L53) **field_declaration** `bool m_bAddData;`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L3) `#ifndef __SHA_H__`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L4) `#define __SHA_H__`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L106) `#endif`

## Function list
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L56-L59) `inline unsigned int CSHA::CircularShift(unsigned int uiBits, unsigned int uiWord)` → [`CircularShift`](../../../symbols/1b.md#sym-1be070e29a8504eba4c2d035726cf3a48c406046)
- [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L61-L64) `inline unsigned int CSHA::CH(unsigned int x, unsigned int y, unsigned int z)` → [`CH`](../../../symbols/b4.md#sym-b4061022cd6180ebd0ebf9a724b6f1762017973b)
- [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L66-L69) `inline unsigned int CSHA::MAJ(unsigned int x, unsigned int y, unsigned int z)` → [`MAJ`](../../../symbols/82.md#sym-8220d932b454730357fbfdbcc3b27befca0a52bb)
- [L71–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L71-L74) `inline unsigned int CSHA::SIG0(unsigned int x)` → [`SIG0`](../../../symbols/c3.md#sym-c3d7a55df0b1c5179eff73259dc2c03dfadc5364)
- [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L76-L79) `inline unsigned int CSHA::SIG1(unsigned int x)` → [`SIG1`](../../../symbols/cc.md#sym-cc3e5b1f16a91cbd12b4839d9d597aaf95c03e46)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L81-L84) `inline unsigned int CSHA::sig0(unsigned int x)` → [`sig0`](../../../symbols/ee.md#sym-eea289d05e1dcf9fa7e85dee37b3c38b8e496cc8)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L86-L89) `inline unsigned int CSHA::sig1(unsigned int x)` → [`sig1`](../../../symbols/6c.md#sym-6ca1ed561093eabd9e32a6dc64cf97c53cec4b77)
- [L91–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L91-L95) `inline void CSHA::Bytes2Word(unsigned char const* pcBytes, unsigned int& ruiWord)` → [`Bytes2Word`](../../../symbols/22.md#sym-22f5c084ef846ffc8262f1c9c353dfb33140f53a)
- [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L97-L104) `inline void CSHA::Word2Bytes(unsigned int const& ruiWord, unsigned char* pcBytes)` → [`Word2Bytes`](../../../symbols/3e.md#sym-3e10de9c46cd2a8f5c0f59d5ab958fa16740d020)

### CSHA::CircularShift — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L56-L59)

`inline unsigned int CSHA::CircularShift(unsigned int uiBits, unsigned int uiWord)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L58) **binary_expression** `(uiWord << uiBits) \| (uiWord >> (32-uiBits))`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L58) **binary_expression** `32-uiBits`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L58) **binary_expression** `uiWord << uiBits`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L58) **binary_expression** `uiWord >> (32-uiBits)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L58) **return_statement** `return (uiWord << uiBits) \| (uiWord >> (32-uiBits));`

### CSHA::CH — [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L61-L64)

`inline unsigned int CSHA::CH(unsigned int x, unsigned int y, unsigned int z)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L63) **binary_expression** `(x&(y^z))^z`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L63) **binary_expression** `x&(y^z)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L63) **binary_expression** `y^z`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L63) **return_statement** `return ((x&(y^z))^z);`

### CSHA::MAJ — [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L66-L69)

`inline unsigned int CSHA::MAJ(unsigned int x, unsigned int y, unsigned int z)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L68) **binary_expression** `((x\|y)&z)\|(x&y)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L68) **binary_expression** `(x\|y)&z`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L68) **binary_expression** `x&y`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L68) **binary_expression** `x\|y`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L68) **return_statement** `return (((x\|y)&z)\|(x&y));`

### CSHA::SIG0 — [L71–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L71-L74)

`inline unsigned int CSHA::SIG0(unsigned int x)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `((x >> 2)\|(x << 30)) ^ ((x >> 13)\|(x << 19))`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `((x >> 2)\|(x << 30)) ^ ((x >> 13)\|(x << 19)) ^ ((x >> 22)\|(x << 10))`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `(x >> 13)\|(x << 19)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `(x >> 2)\|(x << 30)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `(x >> 22)\|(x << 10)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `x << 10`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `x << 19`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `x << 30`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `x >> 13`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `x >> 2`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **binary_expression** `x >> 22`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L73) **return_statement** `return ((x >> 2)\|(x << 30)) ^ ((x >> 13)\|(x << 19)) ^ ((x >> 22)\|(x << 10));`

### CSHA::SIG1 — [L76–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L76-L79)

`inline unsigned int CSHA::SIG1(unsigned int x)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `((x >> 6)\|(x << 26)) ^ ((x >> 11)\|(x << 21))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `((x >> 6)\|(x << 26)) ^ ((x >> 11)\|(x << 21)) ^ ((x >> 25)\|(x << 7))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `(x >> 11)\|(x << 21)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `(x >> 25)\|(x << 7)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `(x >> 6)\|(x << 26)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `x << 21`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `x << 26`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `x << 7`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `x >> 11`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `x >> 25`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **binary_expression** `x >> 6`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L78) **return_statement** `return ((x >> 6)\|(x << 26)) ^ ((x >> 11)\|(x << 21)) ^ ((x >> 25)\|(x << 7));`

### CSHA::sig0 — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L81-L84)

`inline unsigned int CSHA::sig0(unsigned int x)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `((x >> 7)\|(x << 25)) ^ ((x >> 18)\|(x << 14))`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `((x >> 7)\|(x << 25)) ^ ((x >> 18)\|(x << 14)) ^ (x >> 3)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `(x >> 18)\|(x << 14)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `(x >> 7)\|(x << 25)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `x << 14`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `x << 25`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `x >> 18`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `x >> 3`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **binary_expression** `x >> 7`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L83) **return_statement** `return ((x >> 7)\|(x << 25)) ^ ((x >> 18)\|(x << 14)) ^ (x >> 3);`

### CSHA::sig1 — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L86-L89)

`inline unsigned int CSHA::sig1(unsigned int x)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `((x >> 17)\|(x << 15)) ^ ((x >> 19)\|(x << 13))`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `((x >> 17)\|(x << 15)) ^ ((x >> 19)\|(x << 13)) ^ (x >> 10)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `(x >> 17)\|(x << 15)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `(x >> 19)\|(x << 13)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `x << 13`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `x << 15`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `x >> 10`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `x >> 17`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **binary_expression** `x >> 19`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L88) **return_statement** `return ((x >> 17)\|(x << 15)) ^ ((x >> 19)\|(x << 13)) ^ (x >> 10);`

### CSHA::Bytes2Word — [L91–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L91-L95)

`inline void CSHA::Bytes2Word(unsigned char const* pcBytes, unsigned int& ruiWord)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93) **binary_expression** `(unsigned int)*(pcBytes+3) \| (unsigned int)(*(pcBytes+2)<<8)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93) **binary_expression** `*(pcBytes+2)<<8`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93) **binary_expression** `pcBytes+2`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93) **binary_expression** `pcBytes+3`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93) **cast_expression** `(unsigned int)(*(pcBytes+2)<<8)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93) **cast_expression** `(unsigned int)*(pcBytes+3)`
- [L93–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93-L94) **assignment_expression** `ruiWord = (unsigned int)*(pcBytes+3) \| (unsigned int)(*(pcBytes+2)<<8) \| (unsigned int)(*(pcBytes+1)<<16) \| (unsigned int)(*pcBytes<<24)`
- [L93–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93-L94) **binary_expression** `(unsigned int)*(pcBytes+3) \| (unsigned int)(*(pcBytes+2)<<8) \| (unsigned int)(*(pcBytes+1)<<16)`
- [L93–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L93-L94) **binary_expression** `(unsigned int)*(pcBytes+3) \| (unsigned int)(*(pcBytes+2)<<8) \| (unsigned int)(*(pcBytes+1)<<16) \| (unsigned int)(*pcBytes<<24)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L94) **binary_expression** `*(pcBytes+1)<<16`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L94) **binary_expression** `*pcBytes<<24`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L94) **binary_expression** `pcBytes+1`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L94) **cast_expression** `(unsigned int)(*(pcBytes+1)<<16)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L94) **cast_expression** `(unsigned int)(*pcBytes<<24)`

### CSHA::Word2Bytes — [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L97-L104)

`inline void CSHA::Word2Bytes(unsigned int const& ruiWord, unsigned char* pcBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L99) **assignment_expression** `pcBytes += 3`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L100) **assignment_expression** `*pcBytes = ruiWord & 0xff`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L100) **binary_expression** `ruiWord & 0xff`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L101) **assignment_expression** `*--pcBytes = (ruiWord>>8) & 0xff`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L101) **binary_expression** `(ruiWord>>8) & 0xff`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L101) **binary_expression** `ruiWord>>8`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L101) **update_expression** `--pcBytes`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L102) **assignment_expression** `*--pcBytes = (ruiWord>>16) & 0xff`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L102) **binary_expression** `(ruiWord>>16) & 0xff`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L102) **binary_expression** `ruiWord>>16`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L102) **update_expression** `--pcBytes`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L103) **assignment_expression** `*--pcBytes = (ruiWord>>24) & 0xff`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L103) **binary_expression** `(ruiWord>>24) & 0xff`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L103) **binary_expression** `ruiWord>>24`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L103) **update_expression** `--pcBytes`

## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L23) `void AddData(char const* pcData, int iDataLength);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L26) `void FinalDigest(char* pcDigest);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L45) `static void Bytes2Word(unsigned char const* pcBytes, unsigned int& ruiWord);`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L46) `static void Word2Bytes(unsigned int const& ruiWord, unsigned char* pcBytes);`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L91) `inline void CSHA::Bytes2Word(unsigned char const* pcBytes, unsigned int& ruiWord)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H#L97) `inline void CSHA::Word2Bytes(unsigned int const& ruiWord, unsigned char* pcBytes)`
