# RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h)

- Encoding: `cp949`; lines: 273
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L5-L11) **enum_specifier** `EMFRIENDADD`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L7) **enumerator** `EMFRIENDADD_FAIL = 0`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L8) **enumerator** `EMFRIENDADD_OK = 1`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L9) **enumerator** `EMFRIENDADD_REFUSE = 2`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L10) **enumerator** `EMFRIENDADD_ABSENCE = 3`
- [L13–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L13-L17) **enum_specifier** `EMFRIENDDEL`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L15) **enumerator** `EMFRIENDDEL_FAIL = 0`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L16) **enumerator** `EMFRIENDDEL_OK = 1`
- [L19–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L19-L24) **enum_specifier** `EMFRIENDBLOCK`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L21) **enumerator** `EMFRIENDBLOCK_FAIL = 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L22) **enumerator** `EMFRIENDBLOCK_ON = 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L23) **enumerator** `EMFRIENDBLOCK_OFF = 2`
- [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L26-L30) **enum_specifier** `EMWINDOW_TYPE`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L28) **enumerator** `EMFRIEND_WINDOW = 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L29) **enumerator** `EMCLUB_WINDOW = 1`
- [L36–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L36-L45) **struct_specifier** `SNETPC_REQ_FRIENDLIST`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L38) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L48–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L48-L59) **struct_specifier** `SNETPC_REQ_FRIENDADD`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L50) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L51) **field_declaration** `char szADD_CHAR[CHR_ID_LENGTH+1];`
- [L61–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L61-L72) **struct_specifier** `SNETPC_REQ_FRIENDADD_LURE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L63) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L64) **field_declaration** `char szREQ_CHAR[CHR_ID_LENGTH+1];`
- [L74–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L74-L88) **struct_specifier** `SNETPC_REQ_FRIENDADD_ANS`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L76) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L78) **field_declaration** `bool bOK;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L79) **field_declaration** `char szREQ_CHAR[CHR_ID_LENGTH+1];`
- [L90–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L90-L104) **struct_specifier** `SNETPC_REQ_FRIENDADD_FB`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L92) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L94) **field_declaration** `EMFRIENDADD emFB;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L95) **field_declaration** `char szADD_CHAR[CHR_ID_LENGTH+1];`
- [L106–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L106-L118) **struct_specifier** `SNETPC_REQ_FRIENDDEL`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L108) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L110) **field_declaration** `char szDEL_CHAR[CHR_ID_LENGTH+1];`
- [L120–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L120-L134) **struct_specifier** `SNETPC_REQ_FRIENDDEL_FB`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L122) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L124) **field_declaration** `EMFRIENDDEL emFB;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L125) **field_declaration** `char szDEL_CHAR[CHR_ID_LENGTH+1];`
- [L136–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L136-L150) **struct_specifier** `SNETPC_REQ_FRIENDBLOCK`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L138) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L140) **field_declaration** `bool bBLOCK;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L141) **field_declaration** `char szCHAR[CHR_ID_LENGTH+1];`
- [L152–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L152-L166) **struct_specifier** `SNETPC_REQ_FRIENDBLOCK_FB`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L154) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L156) **field_declaration** `EMFRIENDBLOCK emFB;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L157) **field_declaration** `char szCHAR[CHR_ID_LENGTH+1];`
- [L168–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L168-L179) **struct_specifier** `SNETPC_REQ_FRIENDINFO`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L170) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L172) **field_declaration** `SFRIEND sFRIEND;`
- [L181–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L181-L200) **struct_specifier** `SNETPC_REQ_FRIENDSTATE`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L183) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L185) **field_declaration** `char szCHAR[CHR_ID_LENGTH+1];`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L186) **field_declaration** `int nChaFlag;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L188) **field_declaration** `bool bONLINE;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L189) **field_declaration** `int nCHANNEL;`
- [L202–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L202-L218) **struct_specifier** `SNETPC_REQ_FRIENDPHONENUMBER_CLT`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L204) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L206) **field_declaration** `DWORD dwGaeaID;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L207) **field_declaration** `char szName[CHAR_SZNAME];`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L208) **field_declaration** `char szNewPhoneNumber[SMS_RECEIVER];`
- [L220–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L220-L236) **struct_specifier** `SNETPC_REQ_FRIENDRENAME_CLT`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L222) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L224) **field_declaration** `DWORD dwGaeaID;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L225) **field_declaration** `char szOldName[CHAR_SZNAME];`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L226) **field_declaration** `char szNewName[CHAR_SZNAME];`
- [L238–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L238-L254) **struct_specifier** `SNETPC_REQ_FRIENDRENAME_FLD`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L240) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L242) **field_declaration** `DWORD dwGaeaID;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L243) **field_declaration** `char szOldName[CHAR_SZNAME];`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L244) **field_declaration** `char szNewName[CHAR_SZNAME];`
- [L256–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L256-L269) **struct_specifier** `SNETPC_REQ_FRIEND_CLUB_OPEN`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L258) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L259) **field_declaration** `EMWINDOW_TYPE emTYPE;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L260) **field_declaration** `bool bOpen;`

## Function list
- [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L40-L44) `SNETPC_REQ_FRIENDLIST ()` → [`SNETPC_REQ_FRIENDLIST`](../../../symbols/f1.md#sym-f11c08b3268df10cd03b28511420e2d3939b5df4)
- [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L53-L58) `SNETPC_REQ_FRIENDADD ()` → [`SNETPC_REQ_FRIENDADD`](../../../symbols/9d.md#sym-9daab9271024ac948c5baa63ebe22cb8e74a1f6f)
- [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L66-L71) `SNETPC_REQ_FRIENDADD_LURE ()` → [`SNETPC_REQ_FRIENDADD_LURE`](../../../symbols/2b.md#sym-2bcf2c8412229f7bf126c218ca612a56ac5c6e52)
- [L81–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L81-L87) `SNETPC_REQ_FRIENDADD_ANS () : bOK(false)` → [`SNETPC_REQ_FRIENDADD_ANS`](../../../symbols/76.md#sym-76a6161c1a7adb2020df0ebeba2aae8fa0bff8a7)
- [L97–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L97-L103) `SNETPC_REQ_FRIENDADD_FB () : emFB(EMFRIENDADD_FAIL)` → [`SNETPC_REQ_FRIENDADD_FB`](../../../symbols/33.md#sym-3305e93e87a82978dc16482d11421ab016b59229)
- [L112–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L112-L117) `SNETPC_REQ_FRIENDDEL ()` → [`SNETPC_REQ_FRIENDDEL`](../../../symbols/ff.md#sym-ffdc955f20de5240a8cdd9eb705e6e47f5465dc4)
- [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L127-L133) `SNETPC_REQ_FRIENDDEL_FB () : emFB(EMFRIENDDEL_FAIL)` → [`SNETPC_REQ_FRIENDDEL_FB`](../../../symbols/24.md#sym-24f9318f32389afc3b5297eb57e6d0f3e67f5baa)
- [L143–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L143-L149) `SNETPC_REQ_FRIENDBLOCK () : bBLOCK(false)` → [`SNETPC_REQ_FRIENDBLOCK`](../../../symbols/f5.md#sym-f5a26754b2c0702dcf3901f9ed3104caf1347e72)
- [L159–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L159-L165) `SNETPC_REQ_FRIENDBLOCK_FB () : emFB(EMFRIENDBLOCK_FAIL)` → [`SNETPC_REQ_FRIENDBLOCK_FB`](../../../symbols/ab.md#sym-abeb1a2595acc094ddec696ef6602b9b3942f843)
- [L174–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L174-L178) `SNETPC_REQ_FRIENDINFO ()` → [`SNETPC_REQ_FRIENDINFO`](../../../symbols/71.md#sym-718e94c1dcfc9508e6c696d572f58eb359b667fc)
- [L191–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L191-L199) `SNETPC_REQ_FRIENDSTATE () : nChaFlag(0) , bONLINE(false) , nCHANNEL(0)` → [`SNETPC_REQ_FRIENDSTATE`](../../../symbols/16.md#sym-16df1dcfb89fecb8d606b1ebe31c0d327831097b)
- [L210–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L210-L217) `SNETPC_REQ_FRIENDPHONENUMBER_CLT () : dwGaeaID(0)` → [`SNETPC_REQ_FRIENDPHONENUMBER_CLT`](../../../symbols/0c.md#sym-0ce88d176fc720517d55dadac1b40df773839472)
- [L228–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L228-L235) `SNETPC_REQ_FRIENDRENAME_CLT () : dwGaeaID(0)` → [`SNETPC_REQ_FRIENDRENAME_CLT`](../../../symbols/80.md#sym-8041b7c5304fe5e5907c569f54c56cea5fad5d23)
- [L246–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L246-L253) `SNETPC_REQ_FRIENDRENAME_FLD () : dwGaeaID(0)` → [`SNETPC_REQ_FRIENDRENAME_FLD`](../../../symbols/94.md#sym-940c510a8004b9ed0f40e507d2f1a9f85b3d9b89)
- [L262–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L262-L268) `SNETPC_REQ_FRIEND_CLUB_OPEN () : emTYPE(EMFRIEND_WINDOW) , bOpen(false)` → [`SNETPC_REQ_FRIEND_CLUB_OPEN`](../../../symbols/df.md#sym-dfbc3e9eccf67d629393e97443c3578c1800fa92)

### SNETPC_REQ_FRIENDLIST — [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L40-L44)

`SNETPC_REQ_FRIENDLIST ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L42) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDLIST)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L42) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDLIST)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L43) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDLIST`

### SNETPC_REQ_FRIENDADD — [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L53-L58)

`SNETPC_REQ_FRIENDADD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L55) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDADD)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L55) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDADD)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L56) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDADD`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L57) **binary_expression** `CHR_ID_LENGTH+1`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L57) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L57) **call_expression** `memset(szADD_CHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L57) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDADD_LURE — [L66–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L66-L71)

`SNETPC_REQ_FRIENDADD_LURE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L68) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDADD_LURE)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L68) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDADD_LURE)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L69) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDADD_LURE`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L70) **binary_expression** `CHR_ID_LENGTH+1`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L70) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L70) **call_expression** `memset(szREQ_CHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L70) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDADD_ANS — [L81–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L81-L87)

`SNETPC_REQ_FRIENDADD_ANS () : bOK(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L84) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDADD_ANS)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L84) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDADD_ANS)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L85) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDADD_ANS`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L86) **binary_expression** `CHR_ID_LENGTH+1`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L86) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L86) **call_expression** `memset(szREQ_CHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L86) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDADD_FB — [L97–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L97-L103)

`SNETPC_REQ_FRIENDADD_FB () : emFB(EMFRIENDADD_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L100) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDADD_FB)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L100) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDADD_FB)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L101) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDADD_FB`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L102) **binary_expression** `CHR_ID_LENGTH+1`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L102) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L102) **call_expression** `memset(szADD_CHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L102) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDDEL — [L112–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L112-L117)

`SNETPC_REQ_FRIENDDEL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L114) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDDEL)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L114) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDDEL)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L115) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDDEL`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L116) **binary_expression** `CHR_ID_LENGTH+1`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L116) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L116) **call_expression** `memset(szDEL_CHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L116) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDDEL_FB — [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L127-L133)

`SNETPC_REQ_FRIENDDEL_FB () : emFB(EMFRIENDDEL_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L130) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDDEL_FB)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L130) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDDEL_FB)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L131) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDDEL_FB`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L132) **binary_expression** `CHR_ID_LENGTH+1`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L132) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L132) **call_expression** `memset(szDEL_CHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L132) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDBLOCK — [L143–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L143-L149)

`SNETPC_REQ_FRIENDBLOCK () : bBLOCK(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L146) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDBLOCK)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L146) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDBLOCK)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L147) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDBLOCK`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L148) **binary_expression** `CHR_ID_LENGTH+1`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L148) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L148) **call_expression** `memset(szCHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L148) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDBLOCK_FB — [L159–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L159-L165)

`SNETPC_REQ_FRIENDBLOCK_FB () : emFB(EMFRIENDBLOCK_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L162) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDBLOCK_FB)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L162) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDBLOCK_FB)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L163) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIENDBLOCK_FB`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L164) **binary_expression** `CHR_ID_LENGTH+1`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L164) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L164) **call_expression** `memset(szCHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L164) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDINFO — [L174–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L174-L178)

`SNETPC_REQ_FRIENDINFO ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L176) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDINFO)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L176) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDINFO)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L177) **assignment_expression** `nmg.nType = NET_MSG_FRIENDINFO`

### SNETPC_REQ_FRIENDSTATE — [L191–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L191-L199)

`SNETPC_REQ_FRIENDSTATE () : nChaFlag(0) , bONLINE(false) , nCHANNEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L196) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDSTATE)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L196) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDSTATE)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L197) **assignment_expression** `nmg.nType = NET_MSG_FRIENDSTATE`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L198) **binary_expression** `CHR_ID_LENGTH+1`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L198) **binary_expression** `sizeof(char) * (CHR_ID_LENGTH+1)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L198) **call_expression** `memset(szCHAR, 0, sizeof(char) * (CHR_ID_LENGTH+1))`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L198) **sizeof_expression** `sizeof(char)`

### SNETPC_REQ_FRIENDPHONENUMBER_CLT — [L210–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L210-L217)

`SNETPC_REQ_FRIENDPHONENUMBER_CLT () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L213) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDPHONENUMBER_CLT)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L213) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDPHONENUMBER_CLT)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L214) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FRIEND_PHONENUMBER_CLT`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L215) **call_expression** `memset(szName, 0, CHAR_SZNAME)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L216) **call_expression** `memset(szNewPhoneNumber, 0, SMS_RECEIVER)`

### SNETPC_REQ_FRIENDRENAME_CLT — [L228–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L228-L235)

`SNETPC_REQ_FRIENDRENAME_CLT () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L231) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDRENAME_CLT)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L231) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDRENAME_CLT)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L232) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FRIEND_RENAME_CLT`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L233) **call_expression** `memset(szOldName, 0, CHAR_SZNAME)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L234) **call_expression** `memset(szNewName, 0, CHAR_SZNAME)`

### SNETPC_REQ_FRIENDRENAME_FLD — [L246–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L246-L253)

`SNETPC_REQ_FRIENDRENAME_FLD () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L249) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIENDRENAME_FLD)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L249) **sizeof_expression** `sizeof(SNETPC_REQ_FRIENDRENAME_FLD)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L250) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_FRIEND_RENAME_FLD`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L251) **call_expression** `memset(szOldName, 0, CHAR_SZNAME)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L252) **call_expression** `memset(szNewName, 0, CHAR_SZNAME)`

### SNETPC_REQ_FRIEND_CLUB_OPEN — [L262–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L262-L268)

`SNETPC_REQ_FRIEND_CLUB_OPEN () : emTYPE(EMFRIEND_WINDOW) , bOpen(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L266) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_FRIEND_CLUB_OPEN)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L266) **sizeof_expression** `sizeof(SNETPC_REQ_FRIEND_CLUB_OPEN)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L267) **assignment_expression** `nmg.nType = NET_MSG_REQ_FRIEND_CLUB_OPEN`

## Global, member initializer and inline expression evidence
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L51) **binary_expression** `CHR_ID_LENGTH+1`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L64) **binary_expression** `CHR_ID_LENGTH+1`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L79) **binary_expression** `CHR_ID_LENGTH+1`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L95) **binary_expression** `CHR_ID_LENGTH+1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L110) **binary_expression** `CHR_ID_LENGTH+1`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L125) **binary_expression** `CHR_ID_LENGTH+1`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L141) **binary_expression** `CHR_ID_LENGTH+1`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L157) **binary_expression** `CHR_ID_LENGTH+1`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L185) **binary_expression** `CHR_ID_LENGTH+1`

## Call-name cross-reference candidates
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L57), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L70), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L86), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L102), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L116), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L132), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L148), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L164), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L198), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L215), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L216), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L233), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L234), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L251), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L252)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L7) `EMFRIENDADD_FAIL = 0,`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L8) `EMFRIENDADD_OK = 1,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L9) `EMFRIENDADD_REFUSE = 2,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L10) `EMFRIENDADD_ABSENCE = 3,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L15) `EMFRIENDDEL_FAIL = 0,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L16) `EMFRIENDDEL_OK = 1,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L21) `EMFRIENDBLOCK_FAIL = 0,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L22) `EMFRIENDBLOCK_ON = 1,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L23) `EMFRIENDBLOCK_OFF = 2,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L28) `EMFRIEND_WINDOW = 0,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlFriendMsg.h#L29) `EMCLUB_WINDOW = 1,`
