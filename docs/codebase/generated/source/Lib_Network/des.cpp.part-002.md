# RanSource/Lib_Network/des.cpp — part 2

[Back to file index](des.cpp.md)

- [`unscrun`](../../symbols/ba.md#sym-bad2ea8449e13c182e047f4ae2155d2eed318685): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L215)
- [`usekey`](../../symbols/92.md#sym-924ae5cd01093b1eb88602b79be6fb81cb5bf8a6): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L285)


## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L13) `bool DES_ConvertToFixed(const char *szFrom, int nFrom, char *szTo, int nTo, bool bAppend)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L34) `bool DES_XOR(char *szDst, int nDst, const char *szKey, int nKey)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L53) `bool DES_XOR_AC_EN(unsigned char *szDst, int nDst, const unsigned char *szKey, int nKey)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L77) `bool DES_XOR_AC_DE(unsigned char *szDst, int nDst, const unsigned char *szKey, int nKey)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L102) `void DES_MEM_XOR(unsigned char *szDst, const unsigned char *cszSrc, int nLen)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L109) `void DES_BYTE_PERMUTE(unsigned char *szDst, int nLen)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L131) `bool CDES::encrypt ( unsigned char key[8], unsigned char* data, int blocks )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L140) `bool CDES::decrypt ( unsigned char key[8], unsigned char* data, int blocks )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L149) `bool CDES::yencrypt ( unsigned char key[8], unsigned char* data, int size )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L163) `bool CDES::ydecrypt ( unsigned char key[8], unsigned char* data, int blocks, int* size )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L194) `void CDES::des ( unsigned char* in, unsigned char* out, int blocks )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L209) `void CDES::des_block(unsigned char *in, unsigned char *out)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L267) `void CDES::cookey(register unsigned long *raw1)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L269) `register unsigned long *cook, *raw0;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L294) `void CDES::usekey(register unsigned long *from)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L296) `register unsigned long *to, *endp;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L303) `void CDES::scrunch(register unsigned char *outof, register unsigned long *into )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L316) `void CDES::unscrun(register unsigned long *outof, register unsigned char *into)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L329) `void CDES::desfunc(register unsigned long *block,register unsigned long *keys)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L581) `bool CCFBDes::encrypt( unsigned char * in, unsigned char* out, size_t size, unsigned char * key, unsigned char *iv )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L583) `unsigned char *pin,*presult;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L618) `bool CCFBDes::decrypt( unsigned char * in, unsigned char* out, size_t size, unsigned char * key, unsigned char *iv )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L620) `unsigned char *pin,*presult;`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L656) `bool CSimpleDES::encrypt(unsigned char* data, int len)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L670) `bool CSimpleDES::decrypt(unsigned char* data, int len)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L694) `bool CMessageStreamDES::SetSeed(unsigned char *pSeed0)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L706) `bool CMessageStreamDES::SetKey(unsigned char *pKey, int nUnitNum, bool bEncrypt)`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L722) `else`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L731) `bool CMessageStreamDES::Encrypt(unsigned char *pMsgData, int nLen)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/des.cpp#L759) `bool CMessageStreamDES::Decrypt(unsigned char *pMsgData, int nLen)`
