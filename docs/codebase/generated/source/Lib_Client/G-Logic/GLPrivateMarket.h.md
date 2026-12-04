# RanSource/Lib_Client/G-Logic/GLPrivateMarket.h

Source: [RanSource/Lib_Client/G-Logic/GLPrivateMarket.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h)

- Encoding: `utf-8-sig`; lines: 104
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L4) `./GLInventory.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLInventory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLInventory.h)

## Types, fields, declarations, enumerators and macros
- [L7–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L7-L23) **struct_specifier** `SSALEITEM`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L9) **field_declaration** `SNATIVEID sSALEPOS;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L10) **field_declaration** `SNATIVEID sINVENPOS;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L11) **field_declaration** `SITEMCUSTOM sITEMCUSTOM;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L12) **field_declaration** `LONGLONG llPRICE;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L13) **field_declaration** `DWORD dwNUMBER;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L14) **field_declaration** `bool bSOLD;`
- [L25–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L25-L35) **struct_specifier** `SFINDRESULT`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L27) **field_declaration** `SNATIVEID sSaleItemID;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L28) **field_declaration** `LONGLONG llPRICE;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L38) **type_definition** `typedef std::map<DWORD,SSEARCHITEMDATA> MAPSEARCH;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L39) **type_definition** `typedef MAPSEARCH::iterator MAPSEARCH_ITER;`
- [L41–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L41-L104) **class_specifier** `GLPrivateMarket`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L46) **enumerator** `EM_SALE_INVEN_X = 6`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L47) **enumerator** `EM_SALE_INVEN_Y = 4`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L48) **enumerator** `EMMAX_SALE_NUM = EM_SALE_INVEN_X * EM_SALE_INVEN_Y`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L51) **type_definition** `typedef std::map<DWORD,SSALEITEM> MAPITEM;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L52) **type_definition** `typedef MAPITEM::iterator MAPITEM_ITER;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L57) **field_declaration** `bool m_bOPEN;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L58) **field_declaration** `std::string m_strTITLE;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L59) **field_declaration** `MAPITEM m_mapSALE;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L60) **field_declaration** `GLInventory m_invenSALE;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L62) **field_declaration** `MAPSEARCH m_mapSearchItem;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L65) **field_declaration** `bool FindInsertPos ( SNATIVEID nidITEM, SNATIVEID &sSALEPOS );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L68) **field_declaration** `void SetTITLE ( std::string strTITLE );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L69) **field_declaration** `bool SetSaleState ( SNATIVEID sSALEPOS, DWORD dwNUM, bool bSOLD );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L71) **field_declaration** `bool DisItem ( SNATIVEID sSALEPOS, bool bSearchMarket = FALSE );`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L72) **field_declaration** `bool RegItem ( const SINVENITEM &sInvenItem, LONGLONG llPRICE, DWORD dwNUM, SNATIVEID sSALEPOS=SNATIVEID(false), bool bSearchMarket = FALSE );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L76) **field_declaration** `bool IsRegItem ( SNATIVEID nidITEM );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L77) **field_declaration** `bool IsRegInvenPos ( SNATIVEID sINVENPOS );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L84) **field_declaration** `DWORD GetItemTurnNum ( SNATIVEID nidITEM );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L87) **field_declaration** `SSALEITEM* GetItem ( SNATIVEID sSALEPOS );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L90) **field_declaration** `bool DoSale ( SNATIVEID sSALEPOS, DWORD dwNUM, bool bSearchMarket = FALSE );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L93) **field_declaration** `bool DoMarketOpen ();`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L94) **field_declaration** `void DoMarketClose();`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L96) **field_declaration** `void DoMarketInfoRelease ();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L99) **field_declaration** `std::vector<SFINDRESULT> FindItem( SSEARCHITEMDATA sSearchData );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L102) **declaration** `GLPrivateMarket(void);`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L103) **declaration** `~GLPrivateMarket(void);`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L16-L22) `SSALEITEM () : sINVENPOS(false), llPRICE(0), dwNUMBER(1), bSOLD(false)` → [`SSALEITEM`](../../../symbols/c0.md#sym-c037ae0db0f80f100035118d05f8e58a8bc04487)
- [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L30-L34) `SFINDRESULT () : sSaleItemID(false), llPRICE(0)` → [`SFINDRESULT`](../../../symbols/14.md#sym-149ee53abd444bd1b685cbc6a51d5d3dd60178bb)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L75) `bool IsOpen ()` → [`IsOpen`](../../../symbols/cc.md#sym-cc84edd968071fe2a07fad199c836497b65140ba)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L80) `const std::string& GetTitle ()` → [`GetTitle`](../../../symbols/ac.md#sym-acea08acdcf715450f179c15002011813a3eff3a)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81) `DWORD GetItemNum ()` → [`GetItemNum`](../../../symbols/a5.md#sym-a5eec7b09e8c4f9eeaa9ea5e442f481909d7b5f2)
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L82) `GLInventory& GetInven ()` → [`GetInven`](../../../symbols/53.md#sym-533b9faa274cdeee6f97d9e386da336b3012407f)
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L86) `GLPrivateMarket::MAPITEM& GetItemList ()` → [`GetItemList`](../../../symbols/de.md#sym-ded3c68851cbd6eae29d3ef0e888d7e10830643e)
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L98) `MAPSEARCH GetSearchItemList() const` → [`GetSearchItemList`](../../../symbols/f4.md#sym-f407e9c182d59fb4fde64d5e49dae21c7c30ae28)

### SSALEITEM — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L16-L22)

`SSALEITEM () : sINVENPOS(false), llPRICE(0), dwNUMBER(1), bSOLD(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SFINDRESULT — [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L30-L34)

`SFINDRESULT () : sSaleItemID(false), llPRICE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsOpen — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L75)

`bool IsOpen ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L75) **return_statement** `return m_bOPEN;`

### GetTitle — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L80)

`const std::string& GetTitle ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L80) **return_statement** `return m_strTITLE;`

### GetItemNum — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81)

`DWORD GetItemNum ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81) **call_expression** `m_mapSALE.size()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81) **call_expression** `static_cast<DWORD>(m_mapSALE.size())`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81) **return_statement** `return static_cast<DWORD>(m_mapSALE.size());`

### GetInven — [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L82)

`GLInventory& GetInven ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L82) **return_statement** `return m_invenSALE;`

### GetItemList — [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L86)

`GLPrivateMarket::MAPITEM& GetItemList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L86) **return_statement** `return m_mapSALE;`

### GetSearchItemList — [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L98)

`MAPSEARCH GetSearchItemList() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L98) **return_statement** `return m_mapSearchItem;`

## Global, member initializer and inline expression evidence
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L48) **binary_expression** `EM_SALE_INVEN_X * EM_SALE_INVEN_Y`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L72) **call_expression** `SNATIVEID(false)`

## Call-name cross-reference candidates
- [`SNATIVEID`](../../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L72)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81)
- [`static_cast`](../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L81)

## Lexical fallback (review macro or parser coverage)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L46) `EM_SALE_INVEN_X = 6,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L47) `EM_SALE_INVEN_Y = 4,`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L71) `bool DisItem ( SNATIVEID sSALEPOS, bool bSearchMarket = FALSE );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L87) `SSALEITEM* GetItem ( SNATIVEID sSALEPOS );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPrivateMarket.h#L90) `bool DoSale ( SNATIVEID sSALEPOS, DWORD dwNUM, bool bSearchMarket = FALSE );`
