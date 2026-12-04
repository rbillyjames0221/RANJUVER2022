# RanSource/Lib_Client/G-Logic/GLTradeClient.h

Source: [RanSource/Lib_Client/G-Logic/GLTradeClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h)

- Encoding: `utf-8-sig`; lines: 70
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L2) `gltrade.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLTrade.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTrade.h)

## Types, fields, declarations, enumerators and macros
- [L5–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L5-L70) **class_specifier** `GLTradeClient`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L8) **field_declaration** `BOOL m_bTrade;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L9) **field_declaration** `GLTrade m_sMyTrade;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L10) **field_declaration** `GLTrade m_sTarTrade;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L11) **field_declaration** `SINVEN_POS m_sPreTradeItem;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L14) **field_declaration** `BOOL Start ( DWORD dwTargetID );`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L15) **field_declaration** `BOOL Reset ();`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L17) **field_declaration** `BOOL Valid ();`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L21) **field_declaration** `void SetPreItem ( const SINVEN_POS& sPreItem );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L27) **field_declaration** `SINVENITEM* FindPosItem ( const WORD wPosX, const WORD wPosY );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L28) **field_declaration** `SINVENITEM* FindItemBack ( const WORD wBackX, const WORD wBackY );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L29) **field_declaration** `BOOL IsInsertable ( const WORD wSX, const WORD wSY, const WORD wPosX, const WORD wPosY );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L30) **field_declaration** `BOOL IsExInsertable ( const WORD wSX, const WORD wSY, const WORD wPosX, const WORD wPosY );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L33) **field_declaration** `BOOL IsAgreeAble ();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L34) **field_declaration** `void BlockAgree ();`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L44) **field_declaration** `BOOL ReqTradeMoney ( LONGLONG lnMoney );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L47) **field_declaration** `BOOL MsgTradeFB ( NET_MSG_GENERIC* nmg );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L48) **field_declaration** `BOOL MsgTradeAgreeTar ( NET_MSG_GENERIC* nmg );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L49) **field_declaration** `BOOL MsgTradeLockTar ( NET_MSG_GENERIC* nmg );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L50) **field_declaration** `BOOL MsgTradeItemResistTar ( NET_MSG_GENERIC* nmg );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L51) **field_declaration** `BOOL MsgTradeItemReMoveTar ( NET_MSG_GENERIC* nmg );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L52) **field_declaration** `BOOL MsgTradeMoneyTar ( NET_MSG_GENERIC* nmg );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L53) **field_declaration** `BOOL MsgTradeCompleteTar ( NET_MSG_GENERIC* nmg );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L54) **field_declaration** `BOOL MsgTradeCancelTar ( NET_MSG_GENERIC* nmg );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L57) **field_declaration** `void MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L60) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L63) **field_declaration** `static GLTradeClient& GetInstance();`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L66) **declaration** `GLTradeClient(void);`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L69) **declaration** `~GLTradeClient(void);`

## Function list
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L20) `const SINVEN_POS& GetPreItem ()` → [`GetPreItem`](../../../symbols/c2.md#sym-c2fb108e9b06942cbc78cb181438908859efaddd)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L23) `BOOL ValidPreItem ()` → [`ValidPreItem`](../../../symbols/8d.md#sym-8dda48387aa0c9985a7c5101a2232c3d1994838b)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L24) `void ReSetPreItem ()` → [`ReSetPreItem`](../../../symbols/57.md#sym-57198d4467dff2a68c6b81ac4e2daa09c864332d)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L37) `GLTrade& GetMyTrade()` → [`GetMyTrade`](../../../symbols/76.md#sym-761151e8ddb5e0d2d1c765634f3ed34dd66cf5e5)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L38) `GLTrade& GetTarTrade()` → [`GetTarTrade`](../../../symbols/b0.md#sym-b08b3b079cc82b77bf6bf655bd354fe41ca42965)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L40) `GLInventory& GetMyTradeBox ()` → [`GetMyTradeBox`](../../../symbols/f6.md#sym-f6bec0cdb0697f1e15f448a45326013b097aa52d)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L41) `GLInventory& GetTarTradeBox ()` → [`GetTarTradeBox`](../../../symbols/c8.md#sym-c886c1264cce4e231bf1eb82a81f8aaa12417053)

### GetPreItem — [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L20)

`const SINVEN_POS& GetPreItem ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L20) **return_statement** `return m_sPreTradeItem;`

### ValidPreItem — [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L23)

`BOOL ValidPreItem ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L23) **call_expression** `m_sPreTradeItem.VALID()`

### ReSetPreItem — [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L24)

`void ReSetPreItem ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L24) **call_expression** `m_sPreTradeItem.RESET()`

### GetMyTrade — [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L37)

`GLTrade& GetMyTrade()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L37) **return_statement** `return m_sMyTrade;`

### GetTarTrade — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L38)

`GLTrade& GetTarTrade()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L38) **return_statement** `return m_sTarTrade;`

### GetMyTradeBox — [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L40)

`GLInventory& GetMyTradeBox ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L40) **call_expression** `m_sMyTrade.GetTradeBox()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L40) **return_statement** `return m_sMyTrade.GetTradeBox();`

### GetTarTradeBox — [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L41)

`GLInventory& GetTarTradeBox ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L41) **call_expression** `m_sTarTrade.GetTradeBox()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L41) **return_statement** `return m_sTarTrade.GetTradeBox();`

## Call-name cross-reference candidates
- [`GetTradeBox`](../../../symbols/d2.md#sym-d24f5ef418aeadc8e1b111208b30484c63a059da): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L41)
- [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L24)
- [`VALID`](../../../symbols/66.md#sym-66bb2fab8ad1b47eddbf7ad0e3300d759d4150d7): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L23)

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L27) `SINVENITEM* FindPosItem ( const WORD wPosX, const WORD wPosY );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L28) `SINVENITEM* FindItemBack ( const WORD wBackX, const WORD wBackY );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L47) `BOOL MsgTradeFB ( NET_MSG_GENERIC* nmg );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L48) `BOOL MsgTradeAgreeTar ( NET_MSG_GENERIC* nmg );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L49) `BOOL MsgTradeLockTar ( NET_MSG_GENERIC* nmg );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L50) `BOOL MsgTradeItemResistTar ( NET_MSG_GENERIC* nmg );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L51) `BOOL MsgTradeItemReMoveTar ( NET_MSG_GENERIC* nmg );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L52) `BOOL MsgTradeMoneyTar ( NET_MSG_GENERIC* nmg );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L53) `BOOL MsgTradeCompleteTar ( NET_MSG_GENERIC* nmg );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L54) `BOOL MsgTradeCancelTar ( NET_MSG_GENERIC* nmg );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLTradeClient.h#L57) `void MsgProcess ( NET_MSG_GENERIC* nmg );`
