# RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h)

- Encoding: `utf-8-sig`; lines: 521
- Parsed function definitions: 25; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L10–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L10-L26) **struct_specifier** `SNETPC_REQ_CONFRONT`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L12) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L13) **field_declaration** `EMCONFT_TYPE emTYPE;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L14) **field_declaration** `DWORD dwID;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L16) **field_declaration** `SCONFT_OPTION sOption;`
- [L29–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L29-L45) **struct_specifier** `SNETPC_REQ_CONFRONT_TAR`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L31) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L32) **field_declaration** `EMCONFT_TYPE emTYPE;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L33) **field_declaration** `DWORD dwID;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L35) **field_declaration** `SCONFT_OPTION sOption;`
- [L48–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L48-L66) **struct_specifier** `SNETPC_REQ_CONFRONT_ANS`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L50) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L51) **field_declaration** `EMCONFT_TYPE emTYPE;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L52) **field_declaration** `DWORD dwID;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L53) **field_declaration** `EMCONFRONT_FB emFB;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L55) **field_declaration** `SCONFT_OPTION sOption;`
- [L69–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L69-L87) **struct_specifier** `SNETPC_REQ_CONFRONT_FB`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L71) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L72) **field_declaration** `EMCONFT_TYPE emTYPE;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L73) **field_declaration** `DWORD dwID;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L74) **field_declaration** `EMCONFRONT_FB emFB;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L75) **field_declaration** `float fTIME;`
- [L89–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L89-L105) **struct_specifier** `SNETPC_CONFRONT_START2_FLD`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L91) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L92) **field_declaration** `EMCONFT_TYPE emTYPE;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L93) **field_declaration** `DWORD dwTARID;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L95) **field_declaration** `SCONFT_OPTION sOption;`
- [L107–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L107-L125) **struct_specifier** `SNETPC_CONFRONT_START2_CLT`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L109) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L110) **field_declaration** `EMCONFT_TYPE emTYPE;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L111) **field_declaration** `DWORD dwTARID;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L113) **field_declaration** `D3DXVECTOR3 vPosition;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L114) **field_declaration** `SCONFT_OPTION sOption;`
- [L127–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L127-L137) **struct_specifier** `SNETPC_CONFRONT_FIGHT2_CLT`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L129) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L139–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L139-L151) **struct_specifier** `SNETPC_CONFRONT_END2_FLD`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L141) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L142) **field_declaration** `EMCONFRONT_END emEND;`
- [L153–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L153-L165) **struct_specifier** `SNETPC_CONFRONT_END2_CLT`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L155) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L156) **field_declaration** `EMCONFRONT_END emEND;`
- [L167–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L167-L179) **struct_specifier** `SNETPC_CONFRONT_END2_CLT_MBR`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L169) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L170) **field_declaration** `DWORD dwID;`
- [L181–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L181-L192) **struct_specifier** `SNETPC_CONFRONT_END2_CLT_BRD`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L183) **field_declaration** `EMCONFRONT_END emEND;`
- [L194–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L194-L206) **struct_specifier** `SNETPC_CONFRONT_END2_AGT`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L196) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L197) **field_declaration** `EMCONFRONT_END emEND;`
- [L208–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L208-L227) **struct_specifier** `SNETPC_CONFRONTPTY_CHECKMBR2_FLD`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L210) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L211) **field_declaration** `SNATIVEID sMapID;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L213) **field_declaration** `DWORD dwPARTY_A;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L214) **field_declaration** `DWORD dwPARTY_B;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L216) **field_declaration** `SCONFT_OPTION sOption;`
- [L229–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L229-L257) **struct_specifier** `SNETPC_CONFRONTPTY_CHECKMBR2_AGT`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L231) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L233) **field_declaration** `SNATIVEID sMapID;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L235) **field_declaration** `D3DXVECTOR3 vPosition;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L236) **field_declaration** `DWORD dwPARTY_A;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L237) **field_declaration** `DWORD dwPARTY_B;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L239) **field_declaration** `DWORD dwPARTY_A_MEMBER[MAXPARTY];`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L240) **field_declaration** `DWORD dwPARTY_B_MEMBER[MAXPARTY];`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L242) **field_declaration** `SCONFT_OPTION sOption;`
- [L259–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L259-L286) **struct_specifier** `SNETPC_CONFRONTPTY_START2_FLD`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L261) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L262) **field_declaration** `SNATIVEID sMapID;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L264) **field_declaration** `DWORD dwPARTY_A;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L265) **field_declaration** `DWORD dwPARTY_B;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L267) **field_declaration** `DWORD dwPARTY_A_MEMBER[MAXPARTY];`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L268) **field_declaration** `DWORD dwPARTY_B_MEMBER[MAXPARTY];`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L270) **field_declaration** `D3DXVECTOR3 vPos;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L271) **field_declaration** `SCONFT_OPTION sOption;`
- [L288–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L288-L311) **struct_specifier** `SNETPC_CONFRONTPTY_START2_CLT`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L290) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L292) **field_declaration** `CHAR szName[CHR_ID_LENGTH+1];`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L294) **field_declaration** `DWORD dwconftPARTY;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L295) **field_declaration** `DWORD dwCONFRONT_MY_MEMBER[MAXPARTY];`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L296) **field_declaration** `DWORD dwCONFRONT_TAR_MEMBER[MAXPARTY];`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L298) **field_declaration** `D3DXVECTOR3 vPosition;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L299) **field_declaration** `SCONFT_OPTION sOption;`
- [L313–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L313-L333) **struct_specifier** `SNETPC_CONFRONTPTY_END2_FLD`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L315) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L317) **field_declaration** `DWORD dwPARTY_A;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L318) **field_declaration** `DWORD dwPARTY_B;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L320) **field_declaration** `EMCONFRONT_END emEND_A;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L321) **field_declaration** `EMCONFRONT_END emEND_B;`
- [L335–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L335-L347) **struct_specifier** `SNETPC_CONFRONTPTY_END2_CLT`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L337) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L338) **field_declaration** `EMCONFRONT_END emEND;`
- [L349–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L349-L361) **struct_specifier** `SNETPC_CONFRONT_RECOVE`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L351) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L352) **field_declaration** `WORD wRECOVER;`
- [L363–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L363-L382) **struct_specifier** `SNET_CONFRONTCLB_CHECKMBR_FLD`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L365) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L367) **field_declaration** `SNATIVEID sMapID;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L369) **field_declaration** `DWORD dwCLUB_A;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L370) **field_declaration** `DWORD dwCLUB_B;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L372) **field_declaration** `SCONFT_OPTION sOption;`
- [L384–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L384-L415) **struct_specifier** `SNET_CONFRONTCLB_CHECKMBR_AGT`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L386) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L388) **field_declaration** `SNATIVEID sMapID;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L390) **field_declaration** `D3DXVECTOR3 vPosition;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L391) **field_declaration** `DWORD dwCLUB_A;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L392) **field_declaration** `DWORD dwCLUB_B;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L394) **field_declaration** `DWORD dwCLUB_A_NUM;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L395) **field_declaration** `DWORD dwCLUB_A_MEMBER[EMMAX_CLUB_NUM];`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L397) **field_declaration** `DWORD dwCLUB_B_NUM;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L398) **field_declaration** `DWORD dwCLUB_B_MEMBER[EMMAX_CLUB_NUM];`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L400) **field_declaration** `SCONFT_OPTION sOption;`
- [L417–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L417-L449) **struct_specifier** `SNETPC_CONFRONTCLB_START2_FLD`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L419) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L420) **field_declaration** `SNATIVEID sMapID;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L422) **field_declaration** `DWORD dwCLUB_A;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L423) **field_declaration** `DWORD dwCLUB_B;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L425) **field_declaration** `DWORD dwCLUB_A_NUM;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L426) **field_declaration** `DWORD dwCLUB_A_MEMBER[EMMAX_CLUB_NUM];`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L428) **field_declaration** `DWORD dwCLUB_B_NUM;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L429) **field_declaration** `DWORD dwCLUB_B_MEMBER[EMMAX_CLUB_NUM];`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L431) **field_declaration** `D3DXVECTOR3 vPos;`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L432) **field_declaration** `SCONFT_OPTION sOption;`
- [L451–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L451-L481) **struct_specifier** `SNETPC_CONFRONTCLB_START2_CLT`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L453) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L455) **field_declaration** `CHAR szName[CHR_ID_LENGTH+1];`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L457) **field_declaration** `DWORD dwconftCLUB;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L459) **field_declaration** `DWORD dwCLUB_MY_NUM;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L460) **field_declaration** `DWORD dwCONFRONT_MY_MEMBER[EMMAX_CLUB_NUM];`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L462) **field_declaration** `DWORD dwCLUB_TAR_NUM;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L463) **field_declaration** `DWORD dwCONFRONT_TAR_MEMBER[EMMAX_CLUB_NUM];`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L465) **field_declaration** `D3DXVECTOR3 vPosition;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L466) **field_declaration** `SCONFT_OPTION sOption;`
- [L483–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L483-L503) **struct_specifier** `SNETPC_CONFRONTCLB_END2_FLD`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L485) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L487) **field_declaration** `DWORD dwCLUB_A;`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L488) **field_declaration** `DWORD dwCLUB_B;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L490) **field_declaration** `EMCONFRONT_END emEND_A;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L491) **field_declaration** `EMCONFRONT_END emEND_B;`
- [L505–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L505-L517) **struct_specifier** `SNETPC_CONFRONTCLB_END2_CLT`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L507) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L508) **field_declaration** `EMCONFRONT_END emEND;`

## Function list
- [L18–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L18-L25) `SNETPC_REQ_CONFRONT () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL)` → [`SNETPC_REQ_CONFRONT`](../../../symbols/5e.md#sym-5eca8cb16bd726afb10e06880cb9b8cbe3098e83)
- [L37–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L37-L44) `SNETPC_REQ_CONFRONT_TAR () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL)` → [`SNETPC_REQ_CONFRONT_TAR`](../../../symbols/08.md#sym-0882aff12e7a12e10980dd82bb88cb0051efe88d)
- [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L57-L65) `SNETPC_REQ_CONFRONT_ANS () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL) , emFB(EMCONFRONT_FAIL)` → [`SNETPC_REQ_CONFRONT_ANS`](../../../symbols/83.md#sym-8358743bc13b019c0d870b392698dddbdf11d758)
- [L77–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L77-L86) `SNETPC_REQ_CONFRONT_FB () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL) , emFB(EMCONFRONT_FAIL) , fTIME(0.0f)` → [`SNETPC_REQ_CONFRONT_FB`](../../../symbols/67.md#sym-676b31f0923af94db9fa0ba71a392e6646434373)
- [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L97-L104) `SNETPC_CONFRONT_START2_FLD () : emTYPE(EMCONFT_ONE) , dwTARID(GAEAID_NULL)` → [`SNETPC_CONFRONT_START2_FLD`](../../../symbols/88.md#sym-88bf30f6e56e2385ba2141825fb1497c2cb169e9)
- [L116–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L116-L124) `SNETPC_CONFRONT_START2_CLT () : emTYPE(EMCONFT_ONE) , dwTARID(GAEAID_NULL) , vPosition(FLT_MAX,FLT_MAX,FLT_MAX)` → [`SNETPC_CONFRONT_START2_CLT`](../../../symbols/62.md#sym-620fb716068702d869bc771553e690844d537903)
- [L131–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L131-L136) `SNETPC_CONFRONT_FIGHT2_CLT ()` → [`SNETPC_CONFRONT_FIGHT2_CLT`](../../../symbols/90.md#sym-90a8dc30218b15a50004922b48295235adac46a8)
- [L144–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L144-L150) `SNETPC_CONFRONT_END2_FLD() : emEND(EMCONFRONT_END_FAIL)` → [`SNETPC_CONFRONT_END2_FLD`](../../../symbols/b3.md#sym-b30397c6bd3180a13592320b3f4e3ff31fa27aa2)
- [L158–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L158-L164) `SNETPC_CONFRONT_END2_CLT() : emEND(EMCONFRONT_END_FAIL)` → [`SNETPC_CONFRONT_END2_CLT`](../../../symbols/ff.md#sym-ffff7760c0de145ef965ed312191ecc42462b482)
- [L172–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L172-L178) `SNETPC_CONFRONT_END2_CLT_MBR() : dwID(0)` → [`SNETPC_CONFRONT_END2_CLT_MBR`](../../../symbols/78.md#sym-788ddd55000f87e788392c1a8ebc41fcfb9d161a)
- [L185–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L185-L191) `SNETPC_CONFRONT_END2_CLT_BRD() : emEND(EMCONFRONT_END_FAIL)` → [`SNETPC_CONFRONT_END2_CLT_BRD`](../../../symbols/dc.md#sym-dc9426d3a2fec5d677c8678f34b4b4c8e7201412)
- [L199–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L199-L205) `SNETPC_CONFRONT_END2_AGT() : emEND(EMCONFRONT_END_FAIL)` → [`SNETPC_CONFRONT_END2_AGT`](../../../symbols/c6.md#sym-c61e198b4a4bc01a051454de1edf0eb48d2c15f3)
- [L218–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L218-L226) `SNETPC_CONFRONTPTY_CHECKMBR2_FLD () : sMapID(false) , dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL)` → [`SNETPC_CONFRONTPTY_CHECKMBR2_FLD`](../../../symbols/2b.md#sym-2b877317774b4366a085ba66ed5a1a5d9c9157fa)
- [L244–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L244-L256) `SNETPC_CONFRONTPTY_CHECKMBR2_AGT () : sMapID(false) , vPosition(0,0,0) , dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL)` → [`SNETPC_CONFRONTPTY_CHECKMBR2_AGT`](../../../symbols/7b.md#sym-7bfde5cbf1f4ab95d88ca8049506ada1b61badb7)
- [L273–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L273-L285) `SNETPC_CONFRONTPTY_START2_FLD () : sMapID(SNATIVEID(false)) , dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL) , vPos(0,0,0)` → [`SNETPC_CONFRONTPTY_START2_FLD`](../../../symbols/6c.md#sym-6cf88ebc0243a3edf66ab92e2e62a0e7c8aaa135)
- [L301–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L301-L310) `SNETPC_CONFRONTPTY_START2_CLT () : dwconftPARTY(PARTY_NULL) , vPosition(FLT_MAX,FLT_MAX,FLT_MAX)` → [`SNETPC_CONFRONTPTY_START2_CLT`](../../../symbols/fd.md#sym-fd8f7842550c841e6cd3bd9ac661a74aae5dd82f)
- [L323–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L323-L332) `SNETPC_CONFRONTPTY_END2_FLD() : dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL) , emEND_A(EMCONFRONT_END_PLOSS) , emEND_B(EMCONFRONT_END_PLOSS)` → [`SNETPC_CONFRONTPTY_END2_FLD`](../../../symbols/b0.md#sym-b002c5a53b6780fabe5b044833ae0550fa2126f2)
- [L340–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L340-L346) `SNETPC_CONFRONTPTY_END2_CLT() : emEND(EMCONFRONT_END_PLOSS)` → [`SNETPC_CONFRONTPTY_END2_CLT`](../../../symbols/7c.md#sym-7cff0c3655903a373ff3ac588190b6ddf6aab359)
- [L354–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L354-L360) `SNETPC_CONFRONT_RECOVE() : wRECOVER(0)` → [`SNETPC_CONFRONT_RECOVE`](../../../symbols/73.md#sym-73fd905884c819556d05bb6b5e563fa10c1a597f)
- [L374–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L374-L381) `SNET_CONFRONTCLB_CHECKMBR_FLD () : dwCLUB_A(0) , dwCLUB_B(0)` → [`SNET_CONFRONTCLB_CHECKMBR_FLD`](../../../symbols/61.md#sym-6122549a0892021e2fbc2e41d5cb7f7bfe15b741)
- [L402–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L402-L414) `SNET_CONFRONTCLB_CHECKMBR_AGT () : vPosition(0,0,0) , dwCLUB_A(0) , dwCLUB_B(0) , dwCLUB_A_NUM(0) , dwCLUB_B_NUM(0)` → [`SNET_CONFRONTCLB_CHECKMBR_AGT`](../../../symbols/ac.md#sym-ac6d1ee604d058f33758dbe76855c4c570a3dec5)
- [L434–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L434-L448) `SNETPC_CONFRONTCLB_START2_FLD () : sMapID(SNATIVEID(false)) , dwCLUB_A(CLUB_NULL) , dwCLUB_B(CLUB_NULL) , dwCLUB_A_NUM(0) , dwCLUB_B_NUM(0) , vPos(0,0,0)` → [`SNETPC_CONFRONTCLB_START2_FLD`](../../../symbols/28.md#sym-28b8e46a9bdab79461643c9365add0574d049eac)
- [L468–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L468-L480) `SNETPC_CONFRONTCLB_START2_CLT () : dwconftCLUB(PARTY_NULL) , vPosition(FLT_MAX,FLT_MAX,FLT_MAX) , dwCLUB_MY_NUM(0) , dwCLUB_TAR_NUM(0)` → [`SNETPC_CONFRONTCLB_START2_CLT`](../../../symbols/31.md#sym-31de8926d14b5210f6ef07d7705a1edeeaa5dd9b)
- [L493–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L493-L502) `SNETPC_CONFRONTCLB_END2_FLD() : dwCLUB_A(PARTY_NULL) , dwCLUB_B(PARTY_NULL) , emEND_A(EMCONFRONT_END_CLOSS) , emEND_B(EMCONFRONT_END_CLOSS)` → [`SNETPC_CONFRONTCLB_END2_FLD`](../../../symbols/78.md#sym-7871c2bcad238bab4807353dd841a1cec139fee9)
- [L510–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L510-L516) `SNETPC_CONFRONTCLB_END2_CLT() : emEND(EMCONFRONT_END_CLOSS)` → [`SNETPC_CONFRONTCLB_END2_CLT`](../../../symbols/79.md#sym-7918eb1272850449a757f458a2e3b89bcc58c8c7)

### SNETPC_REQ_CONFRONT — [L18–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L18-L25)

`SNETPC_REQ_CONFRONT () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L22) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CONFRONT)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L22) **sizeof_expression** `sizeof(SNETPC_REQ_CONFRONT)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L23) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L24) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L24) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CONFRONT_TAR — [L37–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L37-L44)

`SNETPC_REQ_CONFRONT_TAR () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L41) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CONFRONT_TAR)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L41) **sizeof_expression** `sizeof(SNETPC_REQ_CONFRONT_TAR)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L42) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_TAR`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L43) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L43) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CONFRONT_ANS — [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L57-L65)

`SNETPC_REQ_CONFRONT_ANS () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL) , emFB(EMCONFRONT_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L62) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CONFRONT_ANS)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L62) **sizeof_expression** `sizeof(SNETPC_REQ_CONFRONT_ANS)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L63) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_ANS`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L64) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L64) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CONFRONT_FB — [L77–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L77-L86)

`SNETPC_REQ_CONFRONT_FB () : emTYPE(EMCONFT_ONE) , dwID(GAEAID_NULL) , emFB(EMCONFRONT_FAIL) , fTIME(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L83) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CONFRONT_FB)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L83) **sizeof_expression** `sizeof(SNETPC_REQ_CONFRONT_FB)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L84) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_FB`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L85) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L85) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_START2_FLD — [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L97-L104)

`SNETPC_CONFRONT_START2_FLD () : emTYPE(EMCONFT_ONE) , dwTARID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L101) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_START2_FLD)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L101) **sizeof_expression** `sizeof(SNETPC_CONFRONT_START2_FLD)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L102) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_START2_FLD`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L103) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L103) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_START2_CLT — [L116–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L116-L124)

`SNETPC_CONFRONT_START2_CLT () : emTYPE(EMCONFT_ONE) , dwTARID(GAEAID_NULL) , vPosition(FLT_MAX,FLT_MAX,FLT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L121) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_START2_CLT)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L121) **sizeof_expression** `sizeof(SNETPC_CONFRONT_START2_CLT)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L122) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_START2_CLT`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L123) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L123) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_FIGHT2_CLT — [L131–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L131-L136)

`SNETPC_CONFRONT_FIGHT2_CLT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L133) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_FIGHT2_CLT)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L133) **sizeof_expression** `sizeof(SNETPC_CONFRONT_FIGHT2_CLT)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L134) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_FIGHT2_CLT`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L135) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L135) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_END2_FLD — [L144–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L144-L150)

`SNETPC_CONFRONT_END2_FLD() : emEND(EMCONFRONT_END_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L147) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_END2_FLD)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L147) **sizeof_expression** `sizeof(SNETPC_CONFRONT_END2_FLD)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L148) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_END2_FLD`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L149) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L149) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_END2_CLT — [L158–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L158-L164)

`SNETPC_CONFRONT_END2_CLT() : emEND(EMCONFRONT_END_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L161) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_END2_CLT)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L161) **sizeof_expression** `sizeof(SNETPC_CONFRONT_END2_CLT)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L162) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_END2_CLT`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L163) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L163) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_END2_CLT_MBR — [L172–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L172-L178)

`SNETPC_CONFRONT_END2_CLT_MBR() : dwID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L175) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_END2_CLT_MBR)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L175) **sizeof_expression** `sizeof(SNETPC_CONFRONT_END2_CLT_MBR)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L176) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_END2_CLT_MBR`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L177) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L177) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_END2_CLT_BRD — [L185–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L185-L191)

`SNETPC_CONFRONT_END2_CLT_BRD() : emEND(EMCONFRONT_END_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L188) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_END2_CLT_BRD)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L188) **sizeof_expression** `sizeof(SNETPC_CONFRONT_END2_CLT_BRD)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L189) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_END2_CLT_BRD`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L190) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L190) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_END2_AGT — [L199–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L199-L205)

`SNETPC_CONFRONT_END2_AGT() : emEND(EMCONFRONT_END_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L202) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_END2_AGT)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L202) **sizeof_expression** `sizeof(SNETPC_CONFRONT_END2_AGT)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L203) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_END2_AGT`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L204) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L204) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONTPTY_CHECKMBR2_FLD — [L218–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L218-L226)

`SNETPC_CONFRONTPTY_CHECKMBR2_FLD () : sMapID(false) , dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L223) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTPTY_CHECKMBR2_FLD)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L223) **sizeof_expression** `sizeof(SNETPC_CONFRONTPTY_CHECKMBR2_FLD)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L224) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTPTY_CHECKMBR_FLD`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L225) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L225) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONTPTY_CHECKMBR2_AGT — [L244–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L244-L256)

`SNETPC_CONFRONTPTY_CHECKMBR2_AGT () : sMapID(false) , vPosition(0,0,0) , dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L250) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTPTY_CHECKMBR2_AGT)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L250) **sizeof_expression** `sizeof(SNETPC_CONFRONTPTY_CHECKMBR2_AGT)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L251) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTPTY_CHECKMBR_AGT`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L252) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L252) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L254) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L254) **call_expression** `memset(dwPARTY_A_MEMBER, 0xff, sizeof(DWORD)*MAXPARTY )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L254) **sizeof_expression** `sizeof(DWORD)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L255) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L255) **call_expression** `memset(dwPARTY_B_MEMBER, 0xff, sizeof(DWORD)*MAXPARTY )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L255) **sizeof_expression** `sizeof(DWORD)`

### SNETPC_CONFRONTPTY_START2_FLD — [L273–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L273-L285)

`SNETPC_CONFRONTPTY_START2_FLD () : sMapID(SNATIVEID(false)) , dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL) , vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L274) **call_expression** `SNATIVEID(false)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L279) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTPTY_START2_FLD)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L279) **sizeof_expression** `sizeof(SNETPC_CONFRONTPTY_START2_FLD)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L280) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTPTY_START2_FLD`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L281) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L281) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L283) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L283) **call_expression** `memset(dwPARTY_A_MEMBER, 0xff, sizeof(DWORD)*MAXPARTY )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L283) **sizeof_expression** `sizeof(DWORD)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L284) **binary_expression** `sizeof(DWORD)*MAXPARTY`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L284) **call_expression** `memset(dwPARTY_B_MEMBER, 0xff, sizeof(DWORD)*MAXPARTY )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L284) **sizeof_expression** `sizeof(DWORD)`

### SNETPC_CONFRONTPTY_START2_CLT — [L301–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L301-L310)

`SNETPC_CONFRONTPTY_START2_CLT () : dwconftPARTY(PARTY_NULL) , vPosition(FLT_MAX,FLT_MAX,FLT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L305) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTPTY_START2_CLT)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L305) **sizeof_expression** `sizeof(SNETPC_CONFRONTPTY_START2_CLT)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L306) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTPTY_START2_CLT`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L307) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L307) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L309) **binary_expression** `CHR_ID_LENGTH+1`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L309) **binary_expression** `sizeof(CHAR) * (CHR_ID_LENGTH+1)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L309) **call_expression** `memset(szName, 0, sizeof(CHAR) * (CHR_ID_LENGTH+1))`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L309) **sizeof_expression** `sizeof(CHAR)`

### SNETPC_CONFRONTPTY_END2_FLD — [L323–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L323-L332)

`SNETPC_CONFRONTPTY_END2_FLD() : dwPARTY_A(PARTY_NULL) , dwPARTY_B(PARTY_NULL) , emEND_A(EMCONFRONT_END_PLOSS) , emEND_B(EMCONFRONT_END_PLOSS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L329) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTPTY_END2_FLD)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L329) **sizeof_expression** `sizeof(SNETPC_CONFRONTPTY_END2_FLD)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L330) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTPTY_END2_FLD`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L331) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L331) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONTPTY_END2_CLT — [L340–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L340-L346)

`SNETPC_CONFRONTPTY_END2_CLT() : emEND(EMCONFRONT_END_PLOSS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L343) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTPTY_END2_CLT)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L343) **sizeof_expression** `sizeof(SNETPC_CONFRONTPTY_END2_CLT)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L344) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTPTY_END2_CLT`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L345) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L345) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONT_RECOVE — [L354–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L354-L360)

`SNETPC_CONFRONT_RECOVE() : wRECOVER(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L357) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONT_RECOVE)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L357) **sizeof_expression** `sizeof(SNETPC_CONFRONT_RECOVE)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L358) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONT_RECOVE`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L359) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L359) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CONFRONTCLB_CHECKMBR_FLD — [L374–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L374-L381)

`SNET_CONFRONTCLB_CHECKMBR_FLD () : dwCLUB_A(0) , dwCLUB_B(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L378) **assignment_expression** `nmg.dwSize = sizeof(SNET_CONFRONTCLB_CHECKMBR_FLD)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L378) **sizeof_expression** `sizeof(SNET_CONFRONTCLB_CHECKMBR_FLD)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L379) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTCLB_CHECKMBR_FLD`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L380) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L380) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CONFRONTCLB_CHECKMBR_AGT — [L402–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L402-L414)

`SNET_CONFRONTCLB_CHECKMBR_AGT () : vPosition(0,0,0) , dwCLUB_A(0) , dwCLUB_B(0) , dwCLUB_A_NUM(0) , dwCLUB_B_NUM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L409) **assignment_expression** `nmg.dwSize = sizeof(SNET_CONFRONTCLB_CHECKMBR_AGT)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L409) **sizeof_expression** `sizeof(SNET_CONFRONTCLB_CHECKMBR_AGT)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L410) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTCLB_CHECKMBR_AGT`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L411) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L411) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L412) **binary_expression** `sizeof(DWORD) * EMMAX_CLUB_NUM`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L412) **call_expression** `memset(dwCLUB_A_MEMBER, 0, sizeof(DWORD) * EMMAX_CLUB_NUM)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L412) **sizeof_expression** `sizeof(DWORD)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L413) **binary_expression** `sizeof(DWORD) * EMMAX_CLUB_NUM`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L413) **call_expression** `memset(dwCLUB_B_MEMBER, 0, sizeof(DWORD) * EMMAX_CLUB_NUM)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L413) **sizeof_expression** `sizeof(DWORD)`

### SNETPC_CONFRONTCLB_START2_FLD — [L434–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L434-L448)

`SNETPC_CONFRONTCLB_START2_FLD () : sMapID(SNATIVEID(false)) , dwCLUB_A(CLUB_NULL) , dwCLUB_B(CLUB_NULL) , dwCLUB_A_NUM(0) , dwCLUB_B_NUM(0) , vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L435) **call_expression** `SNATIVEID(false)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L442) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTCLB_START2_FLD)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L442) **sizeof_expression** `sizeof(SNETPC_CONFRONTCLB_START2_FLD)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L443) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTCLB_START2_FLD`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L444) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L444) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L446) **binary_expression** `sizeof(DWORD) * EMMAX_CLUB_NUM`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L446) **call_expression** `memset(dwCLUB_A_MEMBER, 0, sizeof(DWORD) * EMMAX_CLUB_NUM)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L446) **sizeof_expression** `sizeof(DWORD)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L447) **binary_expression** `sizeof(DWORD) * EMMAX_CLUB_NUM`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L447) **call_expression** `memset(dwCLUB_B_MEMBER, 0, sizeof(DWORD) * EMMAX_CLUB_NUM)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L447) **sizeof_expression** `sizeof(DWORD)`

### SNETPC_CONFRONTCLB_START2_CLT — [L468–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L468-L480)

`SNETPC_CONFRONTCLB_START2_CLT () : dwconftCLUB(PARTY_NULL) , vPosition(FLT_MAX,FLT_MAX,FLT_MAX) , dwCLUB_MY_NUM(0) , dwCLUB_TAR_NUM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L474) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTCLB_START2_CLT)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L474) **sizeof_expression** `sizeof(SNETPC_CONFRONTCLB_START2_CLT)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L475) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTCLB_START2_CLT`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L476) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L476) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L477) **binary_expression** `CHR_ID_LENGTH+1`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L477) **binary_expression** `sizeof(CHAR) * (CHR_ID_LENGTH+1)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L477) **call_expression** `memset(szName, 0, sizeof(CHAR) * (CHR_ID_LENGTH+1))`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L477) **sizeof_expression** `sizeof(CHAR)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L478) **binary_expression** `sizeof(DWORD) * EMMAX_CLUB_NUM`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L478) **call_expression** `memset(dwCONFRONT_MY_MEMBER, 0, sizeof(DWORD) * EMMAX_CLUB_NUM)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L478) **sizeof_expression** `sizeof(DWORD)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L479) **binary_expression** `sizeof(DWORD) * EMMAX_CLUB_NUM`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L479) **call_expression** `memset(dwCONFRONT_TAR_MEMBER, 0, sizeof(DWORD) * EMMAX_CLUB_NUM)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L479) **sizeof_expression** `sizeof(DWORD)`

### SNETPC_CONFRONTCLB_END2_FLD — [L493–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L493-L502)

`SNETPC_CONFRONTCLB_END2_FLD() : dwCLUB_A(PARTY_NULL) , dwCLUB_B(PARTY_NULL) , emEND_A(EMCONFRONT_END_CLOSS) , emEND_B(EMCONFRONT_END_CLOSS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L499) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTCLB_END2_FLD)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L499) **sizeof_expression** `sizeof(SNETPC_CONFRONTCLB_END2_FLD)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L500) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTCLB_END2_FLD`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L501) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L501) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CONFRONTCLB_END2_CLT — [L510–516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L510-L516)

`SNETPC_CONFRONTCLB_END2_CLT() : emEND(EMCONFRONT_END_CLOSS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L513) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_CONFRONTCLB_END2_CLT)`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L513) **sizeof_expression** `sizeof(SNETPC_CONFRONTCLB_END2_CLT)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L514) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CONFRONTCLB_END2_CLT`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L515) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L515) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Global, member initializer and inline expression evidence
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L292) **binary_expression** `CHR_ID_LENGTH+1`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L455) **binary_expression** `CHR_ID_LENGTH+1`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L24), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L43), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L64), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L85), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L103), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L123), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L135), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L149), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L163), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L177), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L190), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L204), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L225), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L252), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L281), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L307), [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L331), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L345), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L359), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L380), [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L411), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L444), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L476), [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L501), [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L515)
- [`SNATIVEID`](../../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L274), [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L435)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L254), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L255), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L283), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L284), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L309), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L412), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L413), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L446), [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L447), [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L477), [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L478), [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlConflictMsg.h#L479)
