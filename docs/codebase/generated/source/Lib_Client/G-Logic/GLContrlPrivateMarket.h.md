# RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h)

- Encoding: `cp949`; lines: 353
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L5-L13) **enum_specifier** `EMPMARKET_REGITEM_FB`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L7) **enumerator** `EMPMARKET_REGITEM_FB_FAIL = 0`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L8) **enumerator** `EMPMARKET_REGITEM_FB_OK = 1`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L10) **enumerator** `EMPMARKET_REGITEM_FB_MAXNUM = 2`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L11) **enumerator** `EMPMARKET_REGITEM_FB_REGITEM = 3`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L12) **enumerator** `EMPMARKET_REGITEM_FB_NOSALE = 4`
- [L15–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L15-L24) **enum_specifier** `EMPMARKET_OPEN_FB`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L17) **enumerator** `EMPMARKET_OPEN_FB_FAIL = 0`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L18) **enumerator** `EMPMARKET_OPEN_FB_OK = 1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L19) **enumerator** `EMPMARKET_OPEN_FB_ALREADY = 2`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L20) **enumerator** `EMPMARKET_OPEN_FB_EMPTY = 3`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L21) **enumerator** `EMPMARKET_OPEN_FB_NOITEM = 4`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L22) **enumerator** `EMPMARKET_OPEN_FB_NOMAP = 5`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L23) **enumerator** `EMPMARKET_OPEN_FB_NOTALLOWED = 6`
- [L26–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L26-L35) **enum_specifier** `EMPMARKET_BUY_FB`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L28) **enumerator** `EMPMARKET_BUY_FB_FAIL = 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L29) **enumerator** `EMPMARKET_BUY_FB_OK = 1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L30) **enumerator** `EMPMARKET_BUY_FB_NUM = 2`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L31) **enumerator** `EMPMARKET_BUY_FB_LOWMONEY = 3`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L32) **enumerator** `EMPMARKET_BUY_FB_SOLD = 4`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L33) **enumerator** `EMPMARKET_BUY_FB_NOINVEN = 5`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L34) **enumerator** `EMPMARKET_BUY_FB_NOTIME = 6`
- [L41–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L41-L53) **struct_specifier** `SNETPC_PMARKET_TITLE`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L43) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L44) **field_declaration** `char szPMarketTitle[CHAT_MSG_SIZE+1];`
- [L55–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L55-L67) **struct_specifier** `SNETPC_PMARKET_TITLE_FB`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L57) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L58) **field_declaration** `char szPMarketTitle[CHAT_MSG_SIZE+1];`
- [L69–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L69-L89) **struct_specifier** `SNETPC_PMARKET_REGITEM`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L71) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L73) **field_declaration** `WORD wPosX;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L74) **field_declaration** `WORD wPosY;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L76) **field_declaration** `LONGLONG llMoney;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L77) **field_declaration** `DWORD dwNum;`
- [L91–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L91-L119) **struct_specifier** `SNETPC_PMARKET_REGITEM_FB`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L93) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L95) **field_declaration** `EMPMARKET_REGITEM_FB emFB;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L97) **field_declaration** `WORD wPosX;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L98) **field_declaration** `WORD wPosY;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L100) **field_declaration** `LONGLONG llMoney;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L101) **field_declaration** `DWORD dwNum;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L103) **field_declaration** `SNATIVEID sSALEPOS;`
- [L121–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L121-L134) **struct_specifier** `SNETPC_PMARKET_DISITEM`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L123) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L125) **field_declaration** `SNATIVEID sSALEPOS;`
- [L136–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L136-L149) **struct_specifier** `SNETPC_PMARKET_DISITEM_FB`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L138) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L140) **field_declaration** `SNATIVEID sSALEPOS;`
- [L151–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L151-L165) **struct_specifier** `SNETPC_PMARKET_OPEN`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L153) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L154) **field_declaration** `WORD wPosX;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L155) **field_declaration** `WORD wPosY;`
- [L167–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L167-L180) **struct_specifier** `SNETPC_PMARKET_OPEN_FB`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L169) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L171) **field_declaration** `EMPMARKET_OPEN_FB emFB;`
- [L182–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L182-L193) **struct_specifier** `SNETPC_PMARKET_OPEN_BRD`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L184) **field_declaration** `char szPMarketTitle[CHAT_MSG_SIZE+1];`
- [L195–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L195-L205) **struct_specifier** `SNETPC_PMARKET_CLOSE`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L197) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L207–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L207-L216) **struct_specifier** `SNETPC_PMARKET_CLOSE_BRD`
- [L218–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L218-L232) **struct_specifier** `SNETPC_PMARKET_BUY`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L220) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L222) **field_declaration** `DWORD dwGaeaID;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L223) **field_declaration** `SNATIVEID sSALEPOS;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L224) **field_declaration** `DWORD dwNum;`
- [L234–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L234-L254) **struct_specifier** `SNETPC_PMARKET_BUY_FB`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L236) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L238) **field_declaration** `EMPMARKET_BUY_FB emFB;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L240) **field_declaration** `DWORD dwGaeaID;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L241) **field_declaration** `SNATIVEID sSALEPOS;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L242) **field_declaration** `DWORD dwNum;`
- [L256–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L256-L268) **struct_specifier** `SNETPC_PMARKET_ITEM_INFO`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L258) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L259) **field_declaration** `DWORD dwGaeaID;`
- [L270–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L270-L288) **struct_specifier** `SNETPC_PMARKET_ITEM_INFO_BRD`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L272) **field_declaration** `SNATIVEID sSALEPOS;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L273) **field_declaration** `SNATIVEID sINVENPOS;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L274) **field_declaration** `SITEMCUSTOM sITEMCUSTOM;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L275) **field_declaration** `LONGLONG llPRICE;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L276) **field_declaration** `DWORD dwNUMBER;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L277) **field_declaration** `bool bSOLD;`
- [L290–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L290-L304) **struct_specifier** `SNETPC_PMARKET_ITEM_UPDATE_BRD`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L292) **field_declaration** `SNATIVEID sSALEPOS;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L293) **field_declaration** `DWORD dwNUMBER;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L294) **field_declaration** `bool bSOLD;`
- [L306–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L306-L317) **struct_specifier** `SNETPC_PMARKET_SEARCH_ITEM`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L308) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L309) **field_declaration** `SSEARCHITEMDATA sSearchData;`
- [L319–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L319-L334) **struct_specifier** `SNETPC_PMARKET_SEARCH_ITEM_RESULT`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L321) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L322) **field_declaration** `DWORD dwSearchNum;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L323) **field_declaration** `SSEARCHITEMRESULT sSearchResult[MAX_SEARCH_RESULT];`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L324) **field_declaration** `DWORD dwPageNum;`
- [L336–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L336-L348) **struct_specifier** `SNETPC_PMARKET_SEARCH_ITEM_RESULT_REQ`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L338) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L339) **field_declaration** `DWORD dwPageNum;`

## Function list
- [L46–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L46-L52) `SNETPC_PMARKET_TITLE ()` → [`SNETPC_PMARKET_TITLE`](../../../symbols/52.md#sym-5216a674b9b9ac299c11efc8fbc97257a103a8f6)
- [L60–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L60-L66) `SNETPC_PMARKET_TITLE_FB ()` → [`SNETPC_PMARKET_TITLE_FB`](../../../symbols/7c.md#sym-7cf274d710d13da12e2f0422e24ad03dcd29832b)
- [L79–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L79-L88) `SNETPC_PMARKET_REGITEM () : wPosX(0) , wPosY(0) , llMoney(0) , dwNum(0)` → [`SNETPC_PMARKET_REGITEM`](../../../symbols/35.md#sym-35140f242c169ea921993505dc52059c486eaeaf)
- [L105–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L105-L118) `SNETPC_PMARKET_REGITEM_FB () : emFB(EMPMARKET_REGITEM_FB_FAIL), wPosX(0), wPosY(0), llMoney(0), dwNum(0), sSALEPOS(false)` → [`SNETPC_PMARKET_REGITEM_FB`](../../../symbols/9d.md#sym-9d58e7bbc13436a22a13bd294e026a9f3d9f4103)
- [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L127-L133) `SNETPC_PMARKET_DISITEM () : sSALEPOS(false)` → [`SNETPC_PMARKET_DISITEM`](../../../symbols/94.md#sym-94b9233a6dcd818bfd866b0d4864f6e79b3bc00e)
- [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L142-L148) `SNETPC_PMARKET_DISITEM_FB () : sSALEPOS(false)` → [`SNETPC_PMARKET_DISITEM_FB`](../../../symbols/65.md#sym-656e34af053e8587b56bb92d90f01937b9ab524c)
- [L157–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L157-L164) `SNETPC_PMARKET_OPEN () : wPosX(0), wPosY(0)` → [`SNETPC_PMARKET_OPEN`](../../../symbols/23.md#sym-23bc5210c4b240707eff87e02f07e02c6fe729ed)
- [L173–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L173-L179) `SNETPC_PMARKET_OPEN_FB () : emFB(EMPMARKET_OPEN_FB_FAIL)` → [`SNETPC_PMARKET_OPEN_FB`](../../../symbols/21.md#sym-21e45b5ee8b8ab1a0310e20afe6691dd29a9cc46)
- [L186–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L186-L192) `SNETPC_PMARKET_OPEN_BRD ()` → [`SNETPC_PMARKET_OPEN_BRD`](../../../symbols/01.md#sym-0155075a4ef7ba114c7a45fbadcdfb89747004fd)
- [L199–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L199-L204) `SNETPC_PMARKET_CLOSE ()` → [`SNETPC_PMARKET_CLOSE`](../../../symbols/c1.md#sym-c128b89e5de62e7dc74a3a077b4c94c17ae4414a)
- [L210–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L210-L215) `SNETPC_PMARKET_CLOSE_BRD ()` → [`SNETPC_PMARKET_CLOSE_BRD`](../../../symbols/a5.md#sym-a55dc5f7fdf7f982a11e63ea820f97be922bed15)
- [L226–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L226-L231) `SNETPC_PMARKET_BUY ()` → [`SNETPC_PMARKET_BUY`](../../../symbols/c6.md#sym-c6773084a304d47b126477ab0d37561ab4d8d6bd)
- [L244–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L244-L253) `SNETPC_PMARKET_BUY_FB () : emFB(EMPMARKET_BUY_FB_FAIL), dwGaeaID(0), sSALEPOS(false), dwNum(0)` → [`SNETPC_PMARKET_BUY_FB`](../../../symbols/88.md#sym-88f853c2ae43500d1f1a22dc27de2f53c79682c3)
- [L261–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L261-L267) `SNETPC_PMARKET_ITEM_INFO () : dwGaeaID(0)` → [`SNETPC_PMARKET_ITEM_INFO`](../../../symbols/d7.md#sym-d78afbb0d22692eedb285f86c0bad57a16238755)
- [L279–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L279-L287) `SNETPC_PMARKET_ITEM_INFO_BRD () : llPRICE(0), dwNUMBER(0), bSOLD(false)` → [`SNETPC_PMARKET_ITEM_INFO_BRD`](../../../symbols/33.md#sym-33da95ed6bf2162b5ba5bcd33e6b69adc845089a)
- [L296–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L296-L303) `SNETPC_PMARKET_ITEM_UPDATE_BRD () : dwNUMBER(0), bSOLD(false)` → [`SNETPC_PMARKET_ITEM_UPDATE_BRD`](../../../symbols/f8.md#sym-f832aeda48103337cc9ec296aa54bdf3e770d0c9)
- [L311–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L311-L316) `SNETPC_PMARKET_SEARCH_ITEM ()` → [`SNETPC_PMARKET_SEARCH_ITEM`](../../../symbols/28.md#sym-28905e5311be3e3a79e236d92c57444e511eaf84)
- [L326–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L326-L333) `SNETPC_PMARKET_SEARCH_ITEM_RESULT () : dwSearchNum(0), dwPageNum(0)` → [`SNETPC_PMARKET_SEARCH_ITEM_RESULT`](../../../symbols/6a.md#sym-6a1fc9de0e8e160a982ba023bc445f59073fa97b)
- [L341–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L341-L347) `SNETPC_PMARKET_SEARCH_ITEM_RESULT_REQ () : dwPageNum(0)` → [`SNETPC_PMARKET_SEARCH_ITEM_RESULT_REQ`](../../../symbols/a0.md#sym-a0c8b27489a6ff489c06c0704c7e4e027e8ece60)

### SNETPC_PMARKET_TITLE — [L46–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L46-L52)

`SNETPC_PMARKET_TITLE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L48) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_PMARKET_TITLE)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L48) **sizeof_expression** `sizeof(SNETPC_PMARKET_TITLE)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L49) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_TITLE`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L50) **binary_expression** `CHAT_MSG_SIZE+1`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L50) **binary_expression** `sizeof(char) * (CHAT_MSG_SIZE+1)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L50) **call_expression** `memset(szPMarketTitle, 0, sizeof(char) * (CHAT_MSG_SIZE+1))`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L50) **sizeof_expression** `sizeof(char)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L51) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L51) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_TITLE_FB — [L60–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L60-L66)

`SNETPC_PMARKET_TITLE_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L62) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_PMARKET_TITLE_FB)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L62) **sizeof_expression** `sizeof(SNETPC_PMARKET_TITLE_FB)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L63) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_TITLE_FB`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L64) **binary_expression** `CHAT_MSG_SIZE+1`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L64) **binary_expression** `sizeof(char) * (CHAT_MSG_SIZE+1)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L64) **call_expression** `memset(szPMarketTitle, 0, sizeof(char) * (CHAT_MSG_SIZE+1))`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L64) **sizeof_expression** `sizeof(char)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L65) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L65) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_REGITEM — [L79–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L79-L88)

`SNETPC_PMARKET_REGITEM () : wPosX(0) , wPosY(0) , llMoney(0) , dwNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L85) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L85) **sizeof_expression** `sizeof(*this)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L86) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_REGITEM`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L87) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L87) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_REGITEM_FB — [L105–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L105-L118)

`SNETPC_PMARKET_REGITEM_FB () : emFB(EMPMARKET_REGITEM_FB_FAIL), wPosX(0), wPosY(0), llMoney(0), dwNum(0), sSALEPOS(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L115) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L115) **sizeof_expression** `sizeof(*this)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L116) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_REGITEM_FB`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L117) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L117) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_DISITEM — [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L127-L133)

`SNETPC_PMARKET_DISITEM () : sSALEPOS(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L130) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L130) **sizeof_expression** `sizeof(*this)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L131) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_DISITEM`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L132) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L132) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_DISITEM_FB — [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L142-L148)

`SNETPC_PMARKET_DISITEM_FB () : sSALEPOS(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L145) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L145) **sizeof_expression** `sizeof(*this)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L146) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_DISITEM_FB`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L147) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L147) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_OPEN — [L157–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L157-L164)

`SNETPC_PMARKET_OPEN () : wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L161) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L161) **sizeof_expression** `sizeof(*this)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L162) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_OPEN`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L163) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L163) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_OPEN_FB — [L173–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L173-L179)

`SNETPC_PMARKET_OPEN_FB () : emFB(EMPMARKET_OPEN_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L176) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L176) **sizeof_expression** `sizeof(*this)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L177) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_OPEN_FB`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L178) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L178) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_OPEN_BRD — [L186–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L186-L192)

`SNETPC_PMARKET_OPEN_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L188) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_PMARKET_OPEN_BRD)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L188) **sizeof_expression** `sizeof(SNETPC_PMARKET_OPEN_BRD)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L189) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_OPEN_BRD`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L190) **binary_expression** `CHAT_MSG_SIZE+1`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L190) **binary_expression** `sizeof(char) * (CHAT_MSG_SIZE+1)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L190) **call_expression** `memset(szPMarketTitle, 0, sizeof(char) * (CHAT_MSG_SIZE+1))`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L190) **sizeof_expression** `sizeof(char)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L191) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L191) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_CLOSE — [L199–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L199-L204)

`SNETPC_PMARKET_CLOSE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L201) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L201) **sizeof_expression** `sizeof(*this)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L202) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_CLOSE`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L203) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L203) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_CLOSE_BRD — [L210–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L210-L215)

`SNETPC_PMARKET_CLOSE_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L212) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L212) **sizeof_expression** `sizeof(*this)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L213) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_CLOSE_BRD`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L214) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L214) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_BUY — [L226–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L226-L231)

`SNETPC_PMARKET_BUY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L228) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L228) **sizeof_expression** `sizeof(*this)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L229) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_BUY`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L230) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L230) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_BUY_FB — [L244–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L244-L253)

`SNETPC_PMARKET_BUY_FB () : emFB(EMPMARKET_BUY_FB_FAIL), dwGaeaID(0), sSALEPOS(false), dwNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L250) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L250) **sizeof_expression** `sizeof(*this)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L251) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_BUY_FB`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L252) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L252) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_ITEM_INFO — [L261–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L261-L267)

`SNETPC_PMARKET_ITEM_INFO () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L264) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L264) **sizeof_expression** `sizeof(*this)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L265) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_ITEM_INFO`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L266) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L266) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_ITEM_INFO_BRD — [L279–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L279-L287)

`SNETPC_PMARKET_ITEM_INFO_BRD () : llPRICE(0), dwNUMBER(0), bSOLD(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L284) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L284) **sizeof_expression** `sizeof(*this)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L285) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_ITEM_INFO_BRD`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L286) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L286) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_ITEM_UPDATE_BRD — [L296–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L296-L303)

`SNETPC_PMARKET_ITEM_UPDATE_BRD () : dwNUMBER(0), bSOLD(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L300) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L300) **sizeof_expression** `sizeof(*this)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L301) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_ITEM_UPDATE_BRD`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L302) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L302) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_SEARCH_ITEM — [L311–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L311-L316)

`SNETPC_PMARKET_SEARCH_ITEM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L313) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L313) **sizeof_expression** `sizeof(*this)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L314) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_SEARCH_ITEM`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L315) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L315) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_SEARCH_ITEM_RESULT — [L326–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L326-L333)

`SNETPC_PMARKET_SEARCH_ITEM_RESULT () : dwSearchNum(0), dwPageNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L330) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L330) **sizeof_expression** `sizeof(*this)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L331) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_SEARCH_ITEM_RESULT`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L332) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L332) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_PMARKET_SEARCH_ITEM_RESULT_REQ — [L341–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L341-L347)

`SNETPC_PMARKET_SEARCH_ITEM_RESULT_REQ () : dwPageNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L344) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L344) **sizeof_expression** `sizeof(*this)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L345) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_PMARKET_SEARCH_ITEM_RESULT_REQ`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L346) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L346) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Global, member initializer and inline expression evidence
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L44) **binary_expression** `CHAT_MSG_SIZE+1`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L58) **binary_expression** `CHAT_MSG_SIZE+1`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L184) **binary_expression** `CHAT_MSG_SIZE+1`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L51), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L65), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L87), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L117), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L132), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L147), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L163), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L178), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L191), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L203), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L214), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L230), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L252), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L266), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L286), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L302), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L315), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L332), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L346)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L50), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L64), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L190)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L7) `EMPMARKET_REGITEM_FB_FAIL = 0,`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L8) `EMPMARKET_REGITEM_FB_OK = 1,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L10) `EMPMARKET_REGITEM_FB_MAXNUM = 2,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L11) `EMPMARKET_REGITEM_FB_REGITEM = 3,`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L12) `EMPMARKET_REGITEM_FB_NOSALE = 4,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L17) `EMPMARKET_OPEN_FB_FAIL = 0,`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L18) `EMPMARKET_OPEN_FB_OK = 1,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L19) `EMPMARKET_OPEN_FB_ALREADY = 2,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L20) `EMPMARKET_OPEN_FB_EMPTY = 3,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L21) `EMPMARKET_OPEN_FB_NOITEM = 4,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L22) `EMPMARKET_OPEN_FB_NOMAP = 5,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L23) `EMPMARKET_OPEN_FB_NOTALLOWED = 6,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L28) `EMPMARKET_BUY_FB_FAIL = 0,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L29) `EMPMARKET_BUY_FB_OK = 1,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L30) `EMPMARKET_BUY_FB_NUM = 2,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L31) `EMPMARKET_BUY_FB_LOWMONEY = 3,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L32) `EMPMARKET_BUY_FB_SOLD = 4,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L33) `EMPMARKET_BUY_FB_NOINVEN = 5,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPrivateMarket.h#L34) `EMPMARKET_BUY_FB_NOTIME = 6`
