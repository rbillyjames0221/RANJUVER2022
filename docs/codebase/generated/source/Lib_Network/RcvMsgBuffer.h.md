# RanSource/Lib_Network/RcvMsgBuffer.h

Source: [RanSource/Lib_Network/RcvMsgBuffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h)

- Encoding: `cp949`; lines: 75
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L2) `SendMsgBuffer.h` — relative-exact: [RanSource/Lib_Network/SendMsgBuffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/SendMsgBuffer.h)

## Types, fields, declarations, enumerators and macros
- [L31–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L31-L75) **class_specifier** `CRcvMsgBuffer`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L36) **declaration** `CRcvMsgBuffer(/*CMinLzo* pMinLzo*/);`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L37) **declaration** `~CRcvMsgBuffer(void);`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L44) **field_declaration** `int addRcvMsg(void* pMsg, int nSize);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L56) **field_declaration** `void* getMsg(bool bClient);`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L58) **field_declaration** `void resetPosition();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L59) **field_declaration** `int getRcvSize();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L60) **field_declaration** `void reset();`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L64) **field_declaration** `void* getOneMsg(bool bClient);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L65) **field_declaration** `int SetGarbageNum();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L69) **field_declaration** `BYTE* m_pRcvBuffer;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L70) **field_declaration** `BYTE* m_pOneMsg;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L71) **field_declaration** `BYTE* m_pDecompressBuffer;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L72) **field_declaration** `int m_nRcvSize;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L73) **field_declaration** `char m_szRecvGarbageMsg[12];`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L74) **field_declaration** `CRITICAL_SECTION m_CriticalSection;`

## Function list
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L61) `char* getGarbageMsg()` → [`getGarbageMsg`](../../symbols/36.md#sym-367d13a92cb8cf3e384306ef0527b0c3ca6710a0)

### getGarbageMsg — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L61)

`char* getGarbageMsg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L61) **return_statement** `return m_szRecvGarbageMsg;`

## Lexical fallback (review macro or parser coverage)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L44) `int addRcvMsg(void* pMsg, int nSize);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L56) `void* getMsg(bool bClient);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L64) `void* getOneMsg(bool bClient);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L69) `BYTE* m_pRcvBuffer;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L70) `BYTE* m_pOneMsg;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/RcvMsgBuffer.h#L71) `BYTE* m_pDecompressBuffer;`
