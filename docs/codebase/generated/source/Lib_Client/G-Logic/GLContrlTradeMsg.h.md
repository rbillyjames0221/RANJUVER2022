# RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h)

- Encoding: `utf-8-sig`; lines: 292
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L10–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L10-L23) **struct_specifier** `SNET_TRADE`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L12) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L14) **field_declaration** `DWORD dwTargetID;`
- [L26–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L26-L41) **struct_specifier** `SNET_TRADE_FB`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L28) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L30) **field_declaration** `DWORD dwTargetID;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L31) **field_declaration** `EMTRADE_ANS emAns;`
- [L44–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L44-L57) **struct_specifier** `SNET_TRADE_TAR`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L46) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L48) **field_declaration** `DWORD dwMasterID;`
- [L60–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L60-L75) **struct_specifier** `SNET_TRADE_TAR_ANS`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L62) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L64) **field_declaration** `DWORD dwMasterID;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L65) **field_declaration** `EMTRADE_ANS emAns;`
- [L78–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L78-L88) **struct_specifier** `SNET_TRADE_AGREE`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L80) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L91–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L91-L105) **struct_specifier** `SNET_TRADE_AGREE_TAR`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L93) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L94) **field_declaration** `DWORD dwGaeaID;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L95) **field_declaration** `EMTRADE_AGREE_FB emFB;`
- [L108–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L108-L128) **struct_specifier** `SNET_TRADE_ITEM_REGIST`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L110) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L112) **field_declaration** `WORD wPosX;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L113) **field_declaration** `WORD wPosY;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L115) **field_declaration** `WORD wInvenX;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L116) **field_declaration** `WORD wInvenY;`
- [L131–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L131-L145) **struct_specifier** `SNET_TRADE_ITEM_REGIST_TAR`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L133) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L135) **field_declaration** `DWORD dwGaeaID;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L136) **field_declaration** `SINVENITEM sInsert;`
- [L148–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L148-L163) **struct_specifier** `SNET_TRADE_ITEM_REMOVE`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L150) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L152) **field_declaration** `WORD wPosX;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L153) **field_declaration** `WORD wPosY;`
- [L166–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L166-L182) **struct_specifier** `SNET_TRADE_ITEM_REMOVE_TAR`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L168) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L170) **field_declaration** `DWORD dwGaeaID;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L171) **field_declaration** `WORD wPosX;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L172) **field_declaration** `WORD wPosY;`
- [L185–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L185-L198) **struct_specifier** `SNET_TRADE_MONEY`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L187) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L189) **field_declaration** `LONGLONG lnMoney;`
- [L201–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L201-L216) **struct_specifier** `SNET_TRADE_MONEY_TAR`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L203) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L205) **field_declaration** `DWORD dwGaeaID;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L206) **field_declaration** `LONGLONG lnMoney;`
- [L219–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L219-L229) **struct_specifier** `SNET_TRADE_COMPLETE_TAR`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L221) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L232–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L232-L242) **struct_specifier** `SNET_TRADE_CANCEL`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L234) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L245–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L245-L257) **struct_specifier** `SNET_TRADE_CANCEL_TAR`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L247) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L248) **field_declaration** `EMTRADE_CANCEL_TAR emCancel;`
- [L261–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L261-L271) **struct_specifier** `SNET_TRADE_LOCK`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L263) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L274–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L274-L288) **struct_specifier** `SNET_TRADE_LOCK_TAR`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L276) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L277) **field_declaration** `DWORD dwGaeaID;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L278) **field_declaration** `EMTRADE_LOCK_FB emFB;`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L16-L22) `SNET_TRADE () : dwTargetID(0)` → [`SNET_TRADE`](../../../symbols/28.md#sym-280a0c4cdd60664402bc8bf150f9844f776f6fac)
- [L33–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L33-L40) `SNET_TRADE_FB () : dwTargetID(0), emAns(EMTRADE_OK)` → [`SNET_TRADE_FB`](../../../symbols/6f.md#sym-6fb08d9982ca1bb975624236eb6b34b218c6d25f)
- [L50–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L50-L56) `SNET_TRADE_TAR () : dwMasterID(0)` → [`SNET_TRADE_TAR`](../../../symbols/73.md#sym-7312b079bc5f3ef998dc042d417b5c6348ad5edf)
- [L67–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L67-L74) `SNET_TRADE_TAR_ANS () : dwMasterID(0), emAns(EMTRADE_OK)` → [`SNET_TRADE_TAR_ANS`](../../../symbols/c5.md#sym-c5cd584a1f519fd456c98be63d11195cea95879e)
- [L82–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L82-L87) `SNET_TRADE_AGREE ()` → [`SNET_TRADE_AGREE`](../../../symbols/c4.md#sym-c4caa19d47cc24b671759da8c5e78110fd501abe)
- [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L97-L104) `SNET_TRADE_AGREE_TAR () : dwGaeaID(0), emFB(EMTRADE_AGREE_OK)` → [`SNET_TRADE_AGREE_TAR`](../../../symbols/16.md#sym-16d69b04c3596e55db5073e04207c4651c3b3dd2)
- [L118–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L118-L127) `SNET_TRADE_ITEM_REGIST () : wPosX(0), wPosY(0), wInvenX(0), wInvenY(0)` → [`SNET_TRADE_ITEM_REGIST`](../../../symbols/cc.md#sym-cc461706e6c4a5c8786d98b388a9b8ba727858f0)
- [L138–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L138-L144) `SNET_TRADE_ITEM_REGIST_TAR () : dwGaeaID(0)` → [`SNET_TRADE_ITEM_REGIST_TAR`](../../../symbols/13.md#sym-135b71989993446c1d1119819c557a1bf5f97c87)
- [L155–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L155-L162) `SNET_TRADE_ITEM_REMOVE () : wPosX(0), wPosY(0)` → [`SNET_TRADE_ITEM_REMOVE`](../../../symbols/82.md#sym-823aa439469cd1310659baad18e1bf6413482de1)
- [L174–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L174-L181) `SNET_TRADE_ITEM_REMOVE_TAR () : wPosX(0), wPosY(0)` → [`SNET_TRADE_ITEM_REMOVE_TAR`](../../../symbols/e2.md#sym-e2f1ae006d7b626f4a943f582f247226398fd319)
- [L191–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L191-L197) `SNET_TRADE_MONEY () : lnMoney(0)` → [`SNET_TRADE_MONEY`](../../../symbols/04.md#sym-04b1f285e6f4a978b4439657a7b2eefd964e2d02)
- [L208–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L208-L215) `SNET_TRADE_MONEY_TAR () : dwGaeaID(0), lnMoney(0)` → [`SNET_TRADE_MONEY_TAR`](../../../symbols/d7.md#sym-d7b3bc74a812c0852b9e57c1b0d3990949fda5cd)
- [L223–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L223-L228) `SNET_TRADE_COMPLETE_TAR ()` → [`SNET_TRADE_COMPLETE_TAR`](../../../symbols/ee.md#sym-eecef6e63801f9a9befef74aa477455381e2fed6)
- [L236–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L236-L241) `SNET_TRADE_CANCEL ()` → [`SNET_TRADE_CANCEL`](../../../symbols/ae.md#sym-ae65b8bb28c3eab43b0aa978eda9963d13cb4e93)
- [L250–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L250-L256) `SNET_TRADE_CANCEL_TAR () : emCancel(EMTRADE_CANCEL_NORMAL)` → [`SNET_TRADE_CANCEL_TAR`](../../../symbols/ee.md#sym-ee023f7cacdffb08a7744f9571343b028dc51762)
- [L265–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L265-L270) `SNET_TRADE_LOCK ()` → [`SNET_TRADE_LOCK`](../../../symbols/00.md#sym-005d34c8e478ccaa17517a0801a2eda6aa9d7fd7)
- [L280–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L280-L287) `SNET_TRADE_LOCK_TAR () : dwGaeaID(0), emFB(EMTRADE_LOCK_OK)` → [`SNET_TRADE_LOCK_TAR`](../../../symbols/76.md#sym-766c52cf2a0b9cab80a9f0f5ef36c83561b61b24)

### SNET_TRADE — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L16-L22)

`SNET_TRADE () : dwTargetID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L19) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L19) **sizeof_expression** `sizeof(*this)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L20) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L21) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L21) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_FB — [L33–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L33-L40)

`SNET_TRADE_FB () : dwTargetID(0), emAns(EMTRADE_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L37) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L37) **sizeof_expression** `sizeof(*this)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L38) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_FB`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L39) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L39) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_TAR — [L50–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L50-L56)

`SNET_TRADE_TAR () : dwMasterID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L53) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L53) **sizeof_expression** `sizeof(*this)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L54) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_TAR`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L55) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L55) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_TAR_ANS — [L67–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L67-L74)

`SNET_TRADE_TAR_ANS () : dwMasterID(0), emAns(EMTRADE_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L71) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L71) **sizeof_expression** `sizeof(*this)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L72) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_TAR_ANS`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L73) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L73) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_AGREE — [L82–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L82-L87)

`SNET_TRADE_AGREE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L84) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L84) **sizeof_expression** `sizeof(*this)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L85) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_AGREE`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L86) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L86) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_AGREE_TAR — [L97–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L97-L104)

`SNET_TRADE_AGREE_TAR () : dwGaeaID(0), emFB(EMTRADE_AGREE_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L101) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L101) **sizeof_expression** `sizeof(*this)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L102) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_AGREE_TAR`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L103) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L103) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_ITEM_REGIST — [L118–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L118-L127)

`SNET_TRADE_ITEM_REGIST () : wPosX(0), wPosY(0), wInvenX(0), wInvenY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L124) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L124) **sizeof_expression** `sizeof(*this)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L125) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_ITEM_REGIST`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L126) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L126) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_ITEM_REGIST_TAR — [L138–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L138-L144)

`SNET_TRADE_ITEM_REGIST_TAR () : dwGaeaID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L141) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L141) **sizeof_expression** `sizeof(*this)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L142) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_ITEM_REGIST_TAR`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L143) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L143) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_ITEM_REMOVE — [L155–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L155-L162)

`SNET_TRADE_ITEM_REMOVE () : wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L159) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L159) **sizeof_expression** `sizeof(*this)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L160) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_ITEM_REMOVE`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L161) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L161) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_ITEM_REMOVE_TAR — [L174–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L174-L181)

`SNET_TRADE_ITEM_REMOVE_TAR () : wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L178) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L178) **sizeof_expression** `sizeof(*this)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L179) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_ITEM_REMOVE_TAR`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L180) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L180) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_MONEY — [L191–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L191-L197)

`SNET_TRADE_MONEY () : lnMoney(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L194) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L194) **sizeof_expression** `sizeof(*this)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L195) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_MONEY`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L196) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L196) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_MONEY_TAR — [L208–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L208-L215)

`SNET_TRADE_MONEY_TAR () : dwGaeaID(0), lnMoney(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L212) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L212) **sizeof_expression** `sizeof(*this)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L213) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_MONEY_TAR`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L214) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L214) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_COMPLETE_TAR — [L223–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L223-L228)

`SNET_TRADE_COMPLETE_TAR ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L225) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L225) **sizeof_expression** `sizeof(*this)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L226) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_COMPLETE_TAR`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L227) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L227) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_CANCEL — [L236–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L236-L241)

`SNET_TRADE_CANCEL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L238) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L238) **sizeof_expression** `sizeof(*this)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L239) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_CANCEL`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L240) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L240) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_CANCEL_TAR — [L250–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L250-L256)

`SNET_TRADE_CANCEL_TAR () : emCancel(EMTRADE_CANCEL_NORMAL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L253) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L253) **sizeof_expression** `sizeof(*this)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L254) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_CANCEL_TAR`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L255) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L255) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_LOCK — [L265–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L265-L270)

`SNET_TRADE_LOCK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L267) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L267) **sizeof_expression** `sizeof(*this)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L268) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_LOCK`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L269) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L269) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TRADE_LOCK_TAR — [L280–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L280-L287)

`SNET_TRADE_LOCK_TAR () : dwGaeaID(0), emFB(EMTRADE_LOCK_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L284) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L284) **sizeof_expression** `sizeof(*this)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L285) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TRADE_LOCK_TAR`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L286) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L286) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L21), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L39), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L55), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L73), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L86), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L103), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L126), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L143), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L161), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L180), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L196), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L214), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L227), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L240), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L255), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L269), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTradeMsg.h#L286)
