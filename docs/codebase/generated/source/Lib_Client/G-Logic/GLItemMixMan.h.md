# RanSource/Lib_Client/G-Logic/GLItemMixMan.h

Source: [RanSource/Lib_Client/G-Logic/GLItemMixMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h)

- Encoding: `cp949`; lines: 110
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L7) `string` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L9) `./GLItem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L11) `./GLItemMix.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemMix.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMix.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L2-L3) **preproc_def** `#define GLITEMMIX_MAN_H_`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L13) **type_definition** `typedef std::map<std::string,ITEM_MIX> ITEMMIX_STRMAP;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L14) **type_definition** `typedef std::map<DWORD,ITEM_MIX> ITEMMIX_KEYMAP;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L15) **type_definition** `typedef ITEMMIX_STRMAP::iterator ITEMMIX_STRMAP_ITER;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L16) **type_definition** `typedef ITEMMIX_KEYMAP::iterator ITEMMIX_KEYMAP_ITER;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L19) **type_definition** `typedef std::vector<ITEM_MIX> ITEMMIX_VEC;`
- [L21–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L21-L77) **class_specifier** `GLItemMixMan`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L26) **enumerator** `VERSION = 0x0200`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L27) **enumerator** `VERSION_ENCODE = 0x0200`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L28) **enumerator** `VERSION_ENCODE_OLD = 0x0100`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L29) **enumerator** `ITEMMIX_MAXKEY = 1000`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L33) **field_declaration** `static const char* _FILEHEAD;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L35) **field_declaration** `char m_szFileName[MAX_PATH];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L36) **field_declaration** `ITEMMIX_STRMAP m_mapStrItemMix;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L37) **field_declaration** `ITEMMIX_KEYMAP m_mapKeyItemMix;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L40) **field_declaration** `ITEMMIX_KEYMAP m_mapKeyProduct;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L42) **field_declaration** `std::string m_strPATH;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L49) **field_declaration** `bool m_bServer;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L52) **field_declaration** `HRESULT Import ( const char* szFile );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L54) **field_declaration** `HRESULT LoadFile ( const char* szFile, BOOL bServer );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L55) **field_declaration** `HRESULT SaveFile ( const char* szFile );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L57) **field_declaration** `void insert ( ITEM_MIX& sItemMix );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L59) **field_declaration** `void SortMeterialItem( ITEM_MIX& sItemMix );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L60) **field_declaration** `void SortInvenItem ( SINVENITEM* pInvenItem );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L62) **field_declaration** `const ITEM_MIX* GetItemMix( const ITEM_MIX& sItemMix );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L63) **field_declaration** `const ITEM_MIX* GetItemMix( DWORD dwKey );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L66) **field_declaration** `const ITEM_MIX* GetProduct( DWORD dwKey );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L69) **declaration** `GLItemMixMan ();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L72) **declaration** `~GLItemMixMan ();`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L73) **field_declaration** `void CleanUp();`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L76) **field_declaration** `static GLItemMixMan& GetInstance();`
- [L79–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L79-L92) **class_specifier** `ITEMMIX_DATA_CMP`
- [L94–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L94-L107) **class_specifier** `ITEMMIX_INVEN_CMP`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L1) `#ifndef GLITEMMIX_MAN_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L2) `#define GLITEMMIX_MAN_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L6) `#endif`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L110) `#endif`

## Function list
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L45) `void SetPath ( std::string strPATH )` → [`SetPath`](../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L46) `std::string GetPath ()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L82–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L82-L91) `bool operator() ( const ITEMMIX_DATA &lvalue, const ITEMMIX_DATA &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L97–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L97-L106) `bool operator() ( const SINVENITEM &lvalue, const SINVENITEM &rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SetPath — [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L45)

`void SetPath ( std::string strPATH )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L45) **assignment_expression** `m_strPATH = strPATH`

### GetPath — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L46)

`std::string GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L46) **call_expression** `m_strPATH.c_str()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L46) **return_statement** `return m_strPATH.c_str();`

### operator() — [L82–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L82-L91)

`bool operator() ( const ITEMMIX_DATA &lvalue, const ITEMMIX_DATA &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L84) **binary_expression** `lvalue.sNID.dwID < rvalue.sNID.dwID`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L84) **if_statement** `if ( lvalue.sNID.dwID < rvalue.sNID.dwID )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L84) **return_statement** `return true;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L85) **binary_expression** `lvalue.sNID.dwID == rvalue.sNID.dwID`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L85) **if_statement** `if ( lvalue.sNID.dwID == rvalue.sNID.dwID )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L87) **binary_expression** `lvalue.nNum < rvalue.nNum`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L87) **if_statement** `if ( lvalue.nNum < rvalue.nNum )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L87) **return_statement** `return true;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L90) **return_statement** `return false;`

### operator() — [L97–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L97-L106)

`bool operator() ( const SINVENITEM &lvalue, const SINVENITEM &rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L99) **binary_expression** `lvalue.sItemCustom.sNativeID.dwID < rvalue.sItemCustom.sNativeID.dwID`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L99) **if_statement** `if ( lvalue.sItemCustom.sNativeID.dwID < rvalue.sItemCustom.sNativeID.dwID )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L99) **return_statement** `return true;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L100) **binary_expression** `lvalue.sItemCustom.sNativeID.dwID == rvalue.sItemCustom.sNativeID.dwID`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L100) **if_statement** `if ( lvalue.sItemCustom.sNativeID.dwID == rvalue.sItemCustom.sNativeID.dwID )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L102) **binary_expression** `lvalue.sItemCustom.wTurnNum < rvalue.sItemCustom.wTurnNum`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L102) **if_statement** `if ( lvalue.sItemCustom.wTurnNum < rvalue.sItemCustom.wTurnNum )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L102) **return_statement** `return true;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L105) **return_statement** `return false;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L46)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L26) `VERSION = 0x0200,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L27) `VERSION_ENCODE = 0x0200,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L28) `VERSION_ENCODE_OLD = 0x0100,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L29) `ITEMMIX_MAXKEY = 1000,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L33) `static const char* _FILEHEAD;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L52) `HRESULT Import ( const char* szFile );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L54) `HRESULT LoadFile ( const char* szFile, BOOL bServer );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L55) `HRESULT SaveFile ( const char* szFile );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L60) `void SortInvenItem ( SINVENITEM* pInvenItem );`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L62) `const ITEM_MIX* GetItemMix( const ITEM_MIX& sItemMix );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L63) `const ITEM_MIX* GetItemMix( DWORD dwKey );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMixMan.h#L66) `const ITEM_MIX* GetProduct( DWORD dwKey );`
