# RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h

Source: [RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h)

- Encoding: `utf-8-sig`; lines: 104
- Parsed function definitions: 6; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L16) `./GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L11-L12) **preproc_def** `#define GLCROWDATA_ITEM_EXCHANGE_H_`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L19-L20) **preproc_def** `#define NPC_ITEM_EXCHANGE_MAX_REQ 5`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L20-L21) **preproc_def** `#define NPC_ITEM_EXCHANGE_NULL 512`
- [L22–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L22-L32) **struct_specifier** `SNPC_ITEM_EXCHANGE_ITEM`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L24) **field_declaration** `SNATIVEID sidItem;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L25) **field_declaration** `WORD wItemNum;`
- [L34–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L34-L69) **struct_specifier** `SNPC_ITEM_EXCHANGE_DATA`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L36) **field_declaration** `WORD wID;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L37) **field_declaration** `SNPC_ITEM_EXCHANGE_ITEM sidItemResult;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L38) **field_declaration** `SNPC_ITEM_EXCHANGE_ITEM sidItemRequire[NPC_ITEM_EXCHANGE_MAX_REQ];`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L40) **field_declaration** `BYTE cDAMAGE;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L41) **field_declaration** `BYTE cDEFENSE;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L42) **field_declaration** `BYTE cRESIST_FIRE;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L43) **field_declaration** `BYTE cRESIST_ICE;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L44) **field_declaration** `BYTE cRESIST_ELEC;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L45) **field_declaration** `BYTE cRESIST_POISON;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L46) **field_declaration** `BYTE cRESIST_SPIRIT;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L47) **field_declaration** `BOOL bGenerateRandomValue;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L72) **type_definition** `typedef std::map<WORD,SNPC_ITEM_EXCHANGE_DATA> SNPC_ITEM_EXCHANGE_DATA_MAP;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L73) **type_definition** `typedef SNPC_ITEM_EXCHANGE_DATA_MAP::iterator SNPC_ITEM_EXCHANGE_DATA_MAP_ITER;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L74) **type_definition** `typedef std::vector<SNPC_ITEM_EXCHANGE_DATA> SNPC_ITEM_EXCHANGE_DATA_VEC;`
- [L76–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L76-L102) **struct_specifier** `SNPC_ITEM_EXCHANGE`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L78) **field_declaration** `std::string strTitle;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L79) **field_declaration** `SNPC_ITEM_EXCHANGE_DATA_MAP mapItem;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L100) **field_declaration** `BOOL LoadData( std::string strItemExchange );`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L101) **field_declaration** `SNPC_ITEM_EXCHANGE_DATA* findData( WORD wExchangeID );`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L10) `#ifndef GLCROWDATA_ITEM_EXCHANGE_H_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L11) `#define GLCROWDATA_ITEM_EXCHANGE_H_`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L13) `#if _MSC_VER > 1000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L15) `#endif`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L19) `#define NPC_ITEM_EXCHANGE_MAX_REQ 5`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L20) `#define NPC_ITEM_EXCHANGE_NULL 512`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L104) `#endif`

## Function list
- [L27–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L27-L31) `SNPC_ITEM_EXCHANGE_ITEM() : sidItem(false) , wItemNum(1)` → [`SNPC_ITEM_EXCHANGE_ITEM`](../../../symbols/fd.md#sym-fd920891fefcd8c79bb492d64837c44d4b0644f8)
- [L49–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L49-L60) `SNPC_ITEM_EXCHANGE_DATA() : wID( NPC_ITEM_EXCHANGE_NULL ) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , bGenerateRandomValue(FALSE)` → [`SNPC_ITEM_EXCHANGE_DATA`](../../../symbols/5a.md#sym-5a9379caa9fa719ddeebd16c328daf22ad2b94c0)
- [L62–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L62-L68) `bool operator < ( const SNPC_ITEM_EXCHANGE_DATA& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L81–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L81-L85) `SNPC_ITEM_EXCHANGE() : strTitle("<string>")` → [`SNPC_ITEM_EXCHANGE`](../../../symbols/71.md#sym-710473a772214caf4d5be22b13098a9b4fd6072a)
- [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L87-L90) `SNPC_ITEM_EXCHANGE ( const SNPC_ITEM_EXCHANGE &value )` → [`SNPC_ITEM_EXCHANGE`](../../../symbols/71.md#sym-710473a772214caf4d5be22b13098a9b4fd6072a)
- [L92–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L92-L98) `SNPC_ITEM_EXCHANGE& operator = ( const SNPC_ITEM_EXCHANGE& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SNPC_ITEM_EXCHANGE_ITEM — [L27–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L27-L31)

`SNPC_ITEM_EXCHANGE_ITEM() : sidItem(false) , wItemNum(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SNPC_ITEM_EXCHANGE_DATA — [L49–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L49-L60)

`SNPC_ITEM_EXCHANGE_DATA() : wID( NPC_ITEM_EXCHANGE_NULL ) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , bGenerateRandomValue(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L62–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L62-L68)

`bool operator < ( const SNPC_ITEM_EXCHANGE_DATA& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L64) **binary_expression** `wID < sData.wID`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L64) **if_statement** `if ( wID < sData.wID )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L65) **return_statement** `return true;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L67) **return_statement** `return false;`

### SNPC_ITEM_EXCHANGE — [L81–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L81-L85)

`SNPC_ITEM_EXCHANGE() : strTitle("<string>")`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SNPC_ITEM_EXCHANGE — [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L87-L90)

`SNPC_ITEM_EXCHANGE ( const SNPC_ITEM_EXCHANGE &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L92–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L92-L98)

`SNPC_ITEM_EXCHANGE& operator = ( const SNPC_ITEM_EXCHANGE& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L94) **assignment_expression** `strTitle = rvalue.strTitle`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L95) **assignment_expression** `mapItem = rvalue.mapItem`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L97) **return_statement** `return *this;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L13) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L92) `SNPC_ITEM_EXCHANGE& operator = ( const SNPC_ITEM_EXCHANGE& rvalue )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L101) `SNPC_ITEM_EXCHANGE_DATA* findData( WORD wExchangeID );`

## Parser issue locations
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataItemExchange.h#L89) ERROR
