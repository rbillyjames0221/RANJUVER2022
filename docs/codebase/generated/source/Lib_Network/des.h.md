# RanSource/Lib_Network/des.h

Source: [RanSource/Lib_Network/des.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h)

- Encoding: `cp1252`; lines: 176
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L3) `stdlib.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L2-L3) **preproc_def** `#define __DES_H__`
- [L9–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L9-L79) **class_specifier** `CDES`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L17) **field_declaration** `bool encrypt( unsigned char key[8], unsigned char* data, int blocks = 1 );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L18) **field_declaration** `bool decrypt( unsigned char key[8], unsigned char* data, int blocks = 1 );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L44) **field_declaration** `bool yencrypt( unsigned char key[8], unsigned char* data, int size );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L45) **field_declaration** `bool ydecrypt( unsigned char key[8], unsigned char* in, int blocks, int* size = 0 );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L49) **field_declaration** `void des( unsigned char* in, unsigned char* out, int blocks );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L50) **field_declaration** `void des_block( unsigned char* in, unsigned char* out );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L53) **field_declaration** `unsigned long KnL[32];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L54) **enum_specifier** `Mode`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L54) **enumerator** `DECRYPT`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L54) **enumerator** `ENCRYPT`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L55) **field_declaration** `void deskey( unsigned char key[8], Mode md );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L56) **field_declaration** `void usekey( unsigned long * );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L57) **field_declaration** `void cookey( unsigned long * );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L60) **field_declaration** `void scrunch(unsigned char *, unsigned long *);`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L61) **field_declaration** `void unscrun(unsigned long *, unsigned char *);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L62) **field_declaration** `void desfunc(unsigned long *, unsigned long *);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L65) **field_declaration** `static unsigned char Df_Key[24];`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L66) **field_declaration** `static unsigned short bytebit[8];`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L67) **field_declaration** `static unsigned long bigbyte[24];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L68) **field_declaration** `static unsigned char pc1[56];`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L69) **field_declaration** `static unsigned char totrot[16];`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L70) **field_declaration** `static unsigned char pc2[48];`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L71) **field_declaration** `static unsigned long SP1[64];`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L72) **field_declaration** `static unsigned long SP2[64];`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L73) **field_declaration** `static unsigned long SP3[64];`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L74) **field_declaration** `static unsigned long SP4[64];`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L75) **field_declaration** `static unsigned long SP5[64];`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L76) **field_declaration** `static unsigned long SP6[64];`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L77) **field_declaration** `static unsigned long SP7[64];`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L78) **field_declaration** `static unsigned long SP8[64];`
- [L81–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L81-L86) **class_specifier** `CCFBDes`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L84) **field_declaration** `bool encrypt( unsigned char * in, unsigned char* out, size_t size, unsigned char * key, unsigned char *iv );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L85) **field_declaration** `bool decrypt( unsigned char * in, unsigned char* out, size_t size, unsigned char * key, unsigned char *iv );`
- [L88–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L88-L111) **class_specifier** `CSimpleDES`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L92) **field_declaration** `unsigned char m_key[8];`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L95) **field_declaration** `const char *m_pMask;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L96) **field_declaration** `int m_nMaskLen;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L98) **declaration** `CSimpleDES();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L99) **field_declaration** `bool encrypt(unsigned char* data, int len);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L100) **field_declaration** `bool decrypt(unsigned char* data, int len);`
- [L114–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L114-L158) **class_specifier** `CMessageStreamDES`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L119) **enumerator** `KEY_UNIT_SIZE = 8`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L120) **enumerator** `MAX_UNIT_NUM = 128`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L121) **enumerator** `MAX_KEY_SIZE = KEY_UNIT_SIZE*MAX_UNIT_NUM`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L125) **field_declaration** `int m_nUnitNum;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L127) **field_declaration** `unsigned short m_nCount;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L129) **field_declaration** `unsigned char m_key[MAX_KEY_SIZE];`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L131) **field_declaration** `unsigned char m_Seed0[KEY_UNIT_SIZE];`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L133) **field_declaration** `unsigned char m_SeedInUse[KEY_UNIT_SIZE];`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L135) **field_declaration** `CDES m_iDES1[MAX_UNIT_NUM];`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L137) **field_declaration** `int m_nCurKeyIdx;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L148) **declaration** `CMessageStreamDES();`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L149) **field_declaration** `bool SetSeed(unsigned char *pSeed0);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L151) **field_declaration** `void Reset();`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L153) **field_declaration** `bool SetKey(unsigned char *pKey, int nUnitNum, bool bEncrypt);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L155) **field_declaration** `bool Encrypt(unsigned char *pMsgData, int nLen);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L157) **field_declaration** `bool Decrypt(unsigned char *pMsgData, int nLen);`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L163) **declaration** `bool DES_ConvertToFixed(const char *szFrom, int nFrom, char *szTo, int nTo, bool bAppend=false);`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L165) **declaration** `bool DES_XOR(char *szDst, int nDst, const char *szKey, int nKey);`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L167) **declaration** `bool DES_XOR_AC_EN(unsigned char *szDst, int nDst, const unsigned char *szKey, int nKey);`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L168) **declaration** `bool DES_XOR_AC_DE(unsigned char *szDst, int nDst, const unsigned char *szKey, int nKey);`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L170) **declaration** `void DES_MEM_XOR(unsigned char *szDst, const unsigned char *cszSrc, int nLen);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L173) **declaration** `void DES_BYTE_PERMUTE(unsigned char *szDst, int nLen);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L1) `#ifndef __DES_H__`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L2) `#define __DES_H__`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L176) `#endif`

## Function list
- [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L21-L24) `inline void encrypt8_setkey( unsigned char key[8] )` → [`encrypt8_setkey`](../../symbols/1f.md#sym-1f4c69480905dc48d67df09a3b0117ceb78b8f97)
- [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L26-L29) `inline void encrypt8( unsigned char *data )` → [`encrypt8`](../../symbols/0b.md#sym-0bb508b44ef0938fbe9566696db9961502cd638f)
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L31-L34) `inline void decrypt8_setkey( unsigned char key[8] )` → [`decrypt8_setkey`](../../symbols/52.md#sym-52b274523a420b44d29caa07c2cb719b6e8579e6)
- [L36–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L36-L39) `inline void decrypt8( unsigned char *data )` → [`decrypt8`](../../symbols/2f.md#sym-2fdc5b3aed8a2ec49ee2f86222e4854a5f947959)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L46) `int extend( int size )` → [`extend`](../../symbols/de.md#sym-de93ba2d15f3dbf65f76e6fd21e1e4b002459dd8)
- [L101–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L101-L105) `inline void setmask(const char *pMask, int nMaskLen)` → [`setmask`](../../symbols/fe.md#sym-fe871caa5dd0aff4d423dd0f66b8f94a2a94ab8e)
- [L106–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L106-L110) `inline void clrmask()` → [`clrmask`](../../symbols/05.md#sym-0598355d7d2a61f96e82243e498d3ee8a8a3721a)
- [L139–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L139-L146) `inline void GoCurKeyToNext()` → [`GoCurKeyToNext`](../../symbols/96.md#sym-96d263dc52700f2a3cb62d02a6a16972e3a59b4a)

### encrypt8_setkey — [L21–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L21-L24)

`inline void encrypt8_setkey( unsigned char key[8] )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L23) **call_expression** `deskey( key, ENCRYPT )`

### encrypt8 — [L26–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L26-L29)

`inline void encrypt8( unsigned char *data )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L28) **call_expression** `des_block(data, data)`

### decrypt8_setkey — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L31-L34)

`inline void decrypt8_setkey( unsigned char key[8] )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L33) **call_expression** `deskey( key, DECRYPT )`

### decrypt8 — [L36–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L36-L39)

`inline void decrypt8( unsigned char *data )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L38) **call_expression** `des_block(data, data)`

### extend — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L46)

`int extend( int size )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L46) **binary_expression** `(size/8+1)*8`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L46) **binary_expression** `size/8`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L46) **binary_expression** `size/8+1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L46) **return_statement** `return (size/8+1)*8;`

### setmask — [L101–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L101-L105)

`inline void setmask(const char *pMask, int nMaskLen)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L103) **assignment_expression** `m_pMask = pMask`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L104) **assignment_expression** `m_nMaskLen = nMaskLen`

### clrmask — [L106–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L106-L110)

`inline void clrmask()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L108) **assignment_expression** `m_pMask = NULL`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L109) **assignment_expression** `m_nMaskLen = 0`

### GoCurKeyToNext — [L139–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L139-L146)

`inline void GoCurKeyToNext()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L141) **update_expression** `m_nCurKeyIdx ++`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L142) **binary_expression** `m_nCurKeyIdx>=m_nUnitNum`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L142) **if_statement** `if( m_nCurKeyIdx>=m_nUnitNum )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L144) **assignment_expression** `m_nCurKeyIdx= 0`

## Global, member initializer and inline expression evidence
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L121) **binary_expression** `KEY_UNIT_SIZE*MAX_UNIT_NUM`

## Call-name cross-reference candidates
- [`des_block`](../../symbols/49.md#sym-491165d2bc1b57e515a683048c2bbde8bb0bdb6b): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L28), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L38)
- [`deskey`](../../symbols/aa.md#sym-aa5f47168ec3331b1c6262917b43b681a3055aa3): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L23), [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L33)

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L17) `bool encrypt( unsigned char key[8], unsigned char* data, int blocks = 1 );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L18) `bool decrypt( unsigned char key[8], unsigned char* data, int blocks = 1 );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L26) `inline void encrypt8( unsigned char *data )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L36) `inline void decrypt8( unsigned char *data )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L44) `bool yencrypt( unsigned char key[8], unsigned char* data, int size );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L45) `bool ydecrypt( unsigned char key[8], unsigned char* in, int blocks, int* size = 0 );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L49) `void des( unsigned char* in, unsigned char* out, int blocks );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L50) `void des_block( unsigned char* in, unsigned char* out );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L56) `void usekey( unsigned long * );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L57) `void cookey( unsigned long * );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L60) `void scrunch(unsigned char *, unsigned long *);`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L61) `void unscrun(unsigned long *, unsigned char *);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L62) `void desfunc(unsigned long *, unsigned long *);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L84) `bool encrypt( unsigned char * in, unsigned char* out, size_t size, unsigned char * key, unsigned char *iv );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L85) `bool decrypt( unsigned char * in, unsigned char* out, size_t size, unsigned char * key, unsigned char *iv );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L95) `const char *m_pMask;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L99) `bool encrypt(unsigned char* data, int len);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L100) `bool decrypt(unsigned char* data, int len);`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L101) `inline void setmask(const char *pMask, int nMaskLen)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L119) `KEY_UNIT_SIZE = 8,`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L120) `MAX_UNIT_NUM = 128,`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L149) `bool SetSeed(unsigned char *pSeed0);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L153) `bool SetKey(unsigned char *pKey, int nUnitNum, bool bEncrypt);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L155) `bool Encrypt(unsigned char *pMsgData, int nLen);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L157) `bool Decrypt(unsigned char *pMsgData, int nLen);`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L163) `bool DES_ConvertToFixed(const char *szFrom, int nFrom, char *szTo, int nTo, bool bAppend=false);`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L165) `bool DES_XOR(char *szDst, int nDst, const char *szKey, int nKey);`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L167) `bool DES_XOR_AC_EN(unsigned char *szDst, int nDst, const unsigned char *szKey, int nKey);`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L168) `bool DES_XOR_AC_DE(unsigned char *szDst, int nDst, const unsigned char *szKey, int nKey);`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L170) `void DES_MEM_XOR(unsigned char *szDst, const unsigned char *cszSrc, int nLen);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.h#L173) `void DES_BYTE_PERMUTE(unsigned char *szDst, int nLen);`
