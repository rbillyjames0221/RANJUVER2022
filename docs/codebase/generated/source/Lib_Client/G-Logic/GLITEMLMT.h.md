# RanSource/Lib_Client/G-Logic/GLITEMLMT.h

Source: [RanSource/Lib_Client/G-Logic/GLITEMLMT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h)

- Encoding: `cp949`; lines: 153
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L2) `map` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L3) `./GLItemMan.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L4) `../../Lib_Engine/G-Logic/GLDBMan.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDBMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L6) `../../Lib_Engine/G-Logic/DxMsgServer.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/DxMsgServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/DxMsgServer.h)

## Types, fields, declarations, enumerators and macros
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L10) **enumerator** `EMMONEY_LOG = 10000`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L11) **enumerator** `EMCLUBINCOMEMONEY_LOG = 100000000`
- [L15–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L15-L34) **enum_specifier** `EMITEM_ROUTE`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L17) **enumerator** `EMITEM_ROUTE_CHAR = 0`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L18) **enumerator** `EMITEM_ROUTE_GROUND = 1`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L19) **enumerator** `EMITEM_ROUTE_SHOP = 2`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L20) **enumerator** `EMITEM_ROUTE_USERINVEN = 3`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L21) **enumerator** `EMITEM_ROUTE_DELETE = 4`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L22) **enumerator** `EMITEM_ROUTE_CLUB = 5`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L23) **enumerator** `EMITEM_ROUTE_CLUBINCOME = 6`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L24) **enumerator** `EMITEM_ROUTE_NPCREMAKE = 7`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L25) **enumerator** `EMITEM_ROUTE_PETCARD = 8`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L26) **enumerator** `EMITEM_ROUTE_ODDEVEN = 9`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L27) **enumerator** `EMITEM_ROUTE_VEHICLE = 10`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L28) **enumerator** `EMITEM_ROUTE_VNINVEN = 11`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L29) **enumerator** `EMITEM_ROUTE_GARBAGE = 12`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L30) **enumerator** `EMITEM_ROUTE_NPCCOME = 13`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L31) **enumerator** `EMITEM_ROUTE_ITEMMIX = 14`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L32) **enumerator** `EMITEM_ROUTE_GATHERING = 15`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L33) **enumerator** `EMITEM_ROUTE_SYSTEM = 16`
- [L36–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L36-L41) **enum_specifier** `EMVEHICLE_ACTION`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L38) **enumerator** `EMVEHICLE_ACTION_BATTERY_BEFORE = 0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L39) **enumerator** `EMVEHICLE_ACTION_BATTERY_AFTER = 1`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L40) **enumerator** `EMVEHICLE_ACTION_BOOSTER_ENABLE = 2`
- [L44–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L44-L56) **enum_specifier** `EMPET_ACTION`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L46) **enumerator** `EMPET_ACTION_FOOD_BEFORE = 0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L47) **enumerator** `EMPET_ACTION_FOOD_AFTER = 1`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L48) **enumerator** `EMPET_ACTION_RENAME = 2`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L49) **enumerator** `EMPET_ACTION_COLOR = 3`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L50) **enumerator** `EMPET_ACTION_STYLE = 4`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L51) **enumerator** `EMPET_ACTION_SKILL = 5`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L52) **enumerator** `EMPET_ACTION_REVIVE = 6`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L53) **enumerator** `EMPET_ACTION_PETSKINPACK = 7`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L55) **enumerator** `EMPET_ACTION_PET_DUAL_SKILL = 20`
- [L58–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L58-L93) **struct_specifier** `SITEMLMT`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L60) **enumerator** `VERSION = 0x001`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L62) **field_declaration** `LONGLONG lnDEFAULT;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L63) **field_declaration** `LONGLONG lnINIT;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L64) **field_declaration** `LONGLONG lnSHOP;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L65) **field_declaration** `LONGLONG lnNPC;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L66) **field_declaration** `LONGLONG lnQUEST;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L67) **field_declaration** `LONGLONG lnGM;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L68) **field_declaration** `LONGLONG lnMOB;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L69) **field_declaration** `LONGLONG lnOLD;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L70) **field_declaration** `LONGLONG lnBILLING;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L71) **field_declaration** `LONGLONG lnGather;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L72) **field_declaration** `LONGLONG lnSystem;`
- [L95–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L95-L152) **class_specifier** `GLITEMLMT`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L98) **enumerator** `VERSION = 0x0001`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L99) **type_definition** `typedef std::map<DWORD,SITEMLMT> GLGENITEM;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L100) **type_definition** `typedef GLGENITEM::iterator GLGENITEM_ITER;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L103) **field_declaration** `std::string m_strPATH;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L104) **field_declaration** `GLDBMan* m_pDBMan;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L105) **field_declaration** `DxMsgServer* m_pMsgServer;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L107) **field_declaration** `int m_nSGNum;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L108) **field_declaration** `int m_nSvrNum;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L109) **field_declaration** `DWORD m_dwFieldID;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L116) **field_declaration** `void ReadMaxKey ();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L119) **field_declaration** `GLGENITEM m_mapGENITEM;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L122) **field_declaration** `void SetItemGenNum ( const SNATIVEID &sNID, EMITEMGEN emTYPE, LONGLONG lnMax );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L123) **field_declaration** `LONGLONG GetItemGenNum ( const SNATIVEID &sNID, EMITEMGEN emTYPE );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L127) **field_declaration** `bool DoCheckItemGen ( const SNATIVEID &sNID, EMITEMGEN emTYPE=EMGEN_DEFAULT );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L130) **field_declaration** `LONGLONG RegItemGen ( const SNATIVEID &sNID, EMITEMGEN emTYPE=EMGEN_DEFAULT );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L132) **field_declaration** `void RegPickUpInfo ( DWORD dwGaeaID, const SNATIVEID &sNID );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L135) **field_declaration** `void ReqItemRoute ( const SITEMCUSTOM &sITEM, EMIDTYPE emFROME, DWORD dwFROMID, EMIDTYPE emTO, DWORD dwTOID, EMITEM_ROUTE emROUTE, int nNum );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L136) **field_declaration** `void ReqMoneyExc ( EMIDTYPE emFROM, DWORD dwFrom, EMIDTYPE emTO, DWORD dwTo, LONGLONG lnPrice, DWORD nFlag );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L137) **field_declaration** `void ReqItemConversion ( const SITEMCUSTOM &sITEM, EMIDTYPE emFROM, DWORD dwFrom );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L138) **field_declaration** `void ReqRandomItem ( const SITEMCUSTOM &sITEM );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L140) **field_declaration** `void ReqAction ( DWORD dwCI, EMLOGACTION emACT, EMIDTYPE emTAR, DWORD dwTAR, __int64 nEXP, int nBRIGHT, int nLIFE, int nMONEY );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L141) **field_declaration** `void ReqPetAction ( int nPetNum, SNATIVEID nItemID, EMPET_ACTION emAction, int nPetFull);`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L142) **field_declaration** `void ReqVehicleAction ( int nVehicleNum, SNATIVEID nItemID, EMVEHICLE_ACTION emAction, int nVehicleFull);`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L145) **declaration** `GLITEMLMT(void);`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L148) **declaration** `~GLITEMLMT(void);`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L151) **field_declaration** `static GLITEMLMT& GetInstance();`

## Function list
- [L74–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L74-L87) `SITEMLMT () : lnDEFAULT(0), lnINIT(0), lnSHOP(0), lnNPC(0), lnQUEST(0), lnMOB(0), lnGM(0), lnOLD(0), lnBILLING(0), lnGather(0), lnSystem(0)` → [`SITEMLMT`](../../../symbols/2c.md#sym-2cb4df25a7fbf78cc88c5606a3e0b36eb262c587)
- [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L89-L92) `LONGLONG GETTOTAL () const` → [`GETTOTAL`](../../../symbols/dd.md#sym-dde7f6d15abe638fa8684a8d51760c2d17994cd8)
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L112) `void SetPath ( std::string strPATH )` → [`SetPath`](../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L113) `void SetDBMan ( GLDBMan* pDBMan )` → [`SetDBMan`](../../../symbols/ab.md#sym-ab768fb6308e2897c60769bce8c040713e0fe555)
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L114) `void SetServer ( DxMsgServer* pMsgServer, DWORD dwFieldID=UINT_MAX )` → [`SetServer`](../../../symbols/ad.md#sym-ad4bb5c69f515aa444f353960a644a1af0b27b2b)

### SITEMLMT — [L74–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L74-L87)

`SITEMLMT () : lnDEFAULT(0), lnINIT(0), lnSHOP(0), lnNPC(0), lnQUEST(0), lnMOB(0), lnGM(0), lnOLD(0), lnBILLING(0), lnGather(0), lnSystem(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GETTOTAL — [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L89-L92)

`LONGLONG GETTOTAL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM+lnMOB`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM+lnMOB+lnOLD`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM+lnMOB+lnOLD+lnBILLING`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM+lnMOB+lnOLD+lnBILLING+lnGather`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **binary_expression** `lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM+lnMOB+lnOLD+lnBILLING+lnGather+lnSystem`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L91) **return_statement** `return lnDEFAULT+lnINIT+lnSHOP+lnNPC+lnQUEST+lnGM+lnMOB+lnOLD+lnBILLING+lnGather+lnSystem;`

### SetPath — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L112)

`void SetPath ( std::string strPATH )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L112) **assignment_expression** `m_strPATH = strPATH`

### SetDBMan — [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L113)

`void SetDBMan ( GLDBMan* pDBMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L113) **assignment_expression** `m_pDBMan = pDBMan`

### SetServer — [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L114)

`void SetServer ( DxMsgServer* pMsgServer, DWORD dwFieldID=UINT_MAX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L114) **assignment_expression** `m_dwFieldID = dwFieldID`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L114) **assignment_expression** `m_pMsgServer = pMsgServer`

## Lexical fallback (review macro or parser coverage)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L10) `EMMONEY_LOG = 10000,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L11) `EMCLUBINCOMEMONEY_LOG = 100000000,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L17) `EMITEM_ROUTE_CHAR = 0,`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L18) `EMITEM_ROUTE_GROUND = 1,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L19) `EMITEM_ROUTE_SHOP = 2,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L20) `EMITEM_ROUTE_USERINVEN = 3,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L21) `EMITEM_ROUTE_DELETE = 4,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L22) `EMITEM_ROUTE_CLUB = 5,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L23) `EMITEM_ROUTE_CLUBINCOME = 6,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L24) `EMITEM_ROUTE_NPCREMAKE = 7,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L25) `EMITEM_ROUTE_PETCARD = 8,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L26) `EMITEM_ROUTE_ODDEVEN = 9,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L27) `EMITEM_ROUTE_VEHICLE = 10,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L28) `EMITEM_ROUTE_VNINVEN = 11,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L29) `EMITEM_ROUTE_GARBAGE = 12,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L30) `EMITEM_ROUTE_NPCCOME = 13,`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L31) `EMITEM_ROUTE_ITEMMIX = 14,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L32) `EMITEM_ROUTE_GATHERING = 15,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L33) `EMITEM_ROUTE_SYSTEM = 16,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L38) `EMVEHICLE_ACTION_BATTERY_BEFORE = 0,`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L39) `EMVEHICLE_ACTION_BATTERY_AFTER = 1,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L40) `EMVEHICLE_ACTION_BOOSTER_ENABLE = 2,`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L46) `EMPET_ACTION_FOOD_BEFORE = 0,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L47) `EMPET_ACTION_FOOD_AFTER = 1,`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L48) `EMPET_ACTION_RENAME = 2,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L49) `EMPET_ACTION_COLOR = 3,`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L50) `EMPET_ACTION_STYLE = 4,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L51) `EMPET_ACTION_SKILL = 5,`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L52) `EMPET_ACTION_REVIVE = 6,`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L53) `EMPET_ACTION_PETSKINPACK = 7,`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L55) `EMPET_ACTION_PET_DUAL_SKILL = 20,`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L60) `enum { VERSION = 0x001, };`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L98) `enum { VERSION = 0x0001, };`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L104) `GLDBMan* m_pDBMan;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLITEMLMT.h#L105) `DxMsgServer* m_pMsgServer;`
