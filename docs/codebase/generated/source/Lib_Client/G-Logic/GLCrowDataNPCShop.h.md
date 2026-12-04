# RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h

Source: [RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h)

- Encoding: `utf-8-sig`; lines: 116
- Parsed function definitions: 6; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L16) `./GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L11-L12) **preproc_def** `#define GLCROWDATA_NPC_SHOP_H_`
- [L19–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L19-L31) **struct_specifier** `SNPC_SHOP_TYPE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L21) **field_declaration** `WORD wID;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L22) **field_declaration** `std::string strName;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L23) **field_declaration** `WORD wItemNum;`
- [L33–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L33-L72) **struct_specifier** `SNPC_SHOP_ITEM`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L35) **field_declaration** `SNATIVEID sidItem;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L36) **field_declaration** `WORD wType;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L38) **field_declaration** `BYTE cDAMAGE;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L39) **field_declaration** `BYTE cDEFENSE;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L40) **field_declaration** `BYTE cRESIST_FIRE;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L41) **field_declaration** `BYTE cRESIST_ICE;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L42) **field_declaration** `BYTE cRESIST_ELEC;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L43) **field_declaration** `BYTE cRESIST_POISON;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L44) **field_declaration** `BYTE cRESIST_SPIRIT;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L45) **field_declaration** `BOOL bGenerateRandomValue;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L74) **type_definition** `typedef std::map<WORD,SNPC_SHOP_TYPE> SNPC_SHOP_TYPE_MAP;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L75) **type_definition** `typedef SNPC_SHOP_TYPE_MAP::iterator SNPC_SHOP_TYPE_MAP_ITER;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L77) **type_definition** `typedef std::map<DWORD,SNPC_SHOP_ITEM> SNPC_SHOP_ITEM_MAP;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L78) **type_definition** `typedef SNPC_SHOP_ITEM_MAP::iterator SNPC_SHOP_ITEM_MAP_ITER;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L79) **type_definition** `typedef std::vector<SNPC_SHOP_ITEM> SNPC_SHOP_ITEM_VEC;`
- [L81–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L81-L114) **struct_specifier** `SNPC_SHOP`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L83) **field_declaration** `std::string strTitle;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L84) **field_declaration** `WORD wShopType;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L86) **field_declaration** `SNPC_SHOP_TYPE_MAP mapType;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L87) **field_declaration** `SNPC_SHOP_ITEM_MAP mapItem;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L111) **field_declaration** `BOOL LoadData( std::string strShop );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L112) **field_declaration** `SNPC_SHOP_TYPE* findShopType( WORD wType );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L113) **field_declaration** `SNPC_SHOP_ITEM* findShopItem( DWORD dwItemID );`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L10) `#ifndef GLCROWDATA_NPC_SHOP_H_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L11) `#define GLCROWDATA_NPC_SHOP_H_`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L13) `#if _MSC_VER > 1000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L15) `#endif`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L116) `#endif`

## Function list
- [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L25-L30) `SNPC_SHOP_TYPE() : wID(0) , strName("<string>") , wItemNum(0)` → [`SNPC_SHOP_TYPE`](../../../symbols/14.md#sym-14f39bcf6b3242a4b9acf6c140db56d8daea9dbc)
- [L47–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L47-L59) `SNPC_SHOP_ITEM() : sidItem(false) , wType(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , bGenerateRandomValue(FALSE)` → [`SNPC_SHOP_ITEM`](../../../symbols/bf.md#sym-bf2f5c1500e1b99aa16a0558471d759932c139b4)
- [L61–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L61-L71) `bool operator < ( const SNPC_SHOP_ITEM& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L89–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L89-L94) `SNPC_SHOP() : strTitle("<string>") , wShopType(0)` → [`SNPC_SHOP`](../../../symbols/e4.md#sym-e4f2447c3cde5641f6323312addcfaad9e001be4)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L96-L99) `SNPC_SHOP ( const SNPC_SHOP &value )` → [`SNPC_SHOP`](../../../symbols/e4.md#sym-e4f2447c3cde5641f6323312addcfaad9e001be4)
- [L101–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L101-L109) `SNPC_SHOP& operator = ( const SNPC_SHOP& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SNPC_SHOP_TYPE — [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L25-L30)

`SNPC_SHOP_TYPE() : wID(0) , strName("<string>") , wItemNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SNPC_SHOP_ITEM — [L47–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L47-L59)

`SNPC_SHOP_ITEM() : sidItem(false) , wType(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , bGenerateRandomValue(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L61–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L61-L71)

`bool operator < ( const SNPC_SHOP_ITEM& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L63) **binary_expression** `sidItem.wMainID < sData.sidItem.wMainID`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L63) **if_statement** `if ( sidItem.wMainID < sData.sidItem.wMainID )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L64) **return_statement** `return true;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L66) **binary_expression** `sidItem.wMainID == sData.sidItem.wMainID`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L66) **if_statement** `if ( sidItem.wMainID == sData.sidItem.wMainID && sidItem.wSubID < sData.sidItem.wSubID )`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L66-L67) **binary_expression** `sidItem.wMainID == sData.sidItem.wMainID && sidItem.wSubID < sData.sidItem.wSubID`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L67) **binary_expression** `sidItem.wSubID < sData.sidItem.wSubID`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L68) **return_statement** `return true;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L70) **return_statement** `return false;`

### SNPC_SHOP — [L89–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L89-L94)

`SNPC_SHOP() : strTitle("<string>") , wShopType(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SNPC_SHOP — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L96-L99)

`SNPC_SHOP ( const SNPC_SHOP &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L101–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L101-L109)

`SNPC_SHOP& operator = ( const SNPC_SHOP& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L103) **assignment_expression** `strTitle = rvalue.strTitle`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L104) **assignment_expression** `wShopType = rvalue.wShopType`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L105) **assignment_expression** `mapType = rvalue.mapType`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L106) **assignment_expression** `mapItem = rvalue.mapItem`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L108) **return_statement** `return *this;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L13) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L101) `SNPC_SHOP& operator = ( const SNPC_SHOP& rvalue )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L112) `SNPC_SHOP_TYPE* findShopType( WORD wType );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L113) `SNPC_SHOP_ITEM* findShopItem( DWORD dwItemID );`

## Parser issue locations
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowDataNPCShop.h#L98) ERROR
