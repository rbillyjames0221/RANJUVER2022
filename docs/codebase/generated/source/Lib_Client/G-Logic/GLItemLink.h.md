# RanSource/Lib_Client/G-Logic/GLItemLink.h

Source: [RanSource/Lib_Client/G-Logic/GLItemLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h)

- Encoding: `utf-8-sig`; lines: 236
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L16) `../Lib_Engine/G-Logic/GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L11-L12) **preproc_def** `#define GLITEMLINK_H_`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L22-L23) **preproc_def** `#define ITEMCOLOR_WHITE_ITEM_LINK 32767`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L26) **enumerator** `MAX_ITEMLINK_NAME_SIZE = 100`
- [L29–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L29-L176) **struct_specifier** `SITEMLINK`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L32) **field_declaration** `bool bUSE;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L33) **field_declaration** `SNATIVEID sNativeID;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L34) **field_declaration** `SNATIVEID nidDISGUISE;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L35) **field_declaration** `__time64_t tBORNTIME;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L36) **field_declaration** `__time64_t tDISGUISE;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L38) **field_declaration** `LONGLONG lnGenNum;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L39) **field_declaration** `WORD wTurnNum;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L40) **field_declaration** `BYTE cGenType;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L41) **field_declaration** `BYTE cChnID;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L43) **field_declaration** `BYTE cFieldID;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L46) **field_declaration** `BYTE cDAMAGE;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L47) **field_declaration** `BYTE cDEFENSE;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L48) **field_declaration** `BYTE cRESIST_FIRE;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L49) **field_declaration** `BYTE cRESIST_ICE;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L50) **field_declaration** `BYTE cRESIST_ELEC;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L51) **field_declaration** `BYTE cRESIST_POISON;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L52) **field_declaration** `BYTE cRESIST_SPIRIT;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L55) **field_declaration** `BYTE cOptTYPE1;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L56) **field_declaration** `BYTE cOptTYPE2;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L57) **field_declaration** `BYTE cOptTYPE3;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L58) **field_declaration** `BYTE cOptTYPE4;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L60) **field_declaration** `short nOptVALUE1;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L61) **field_declaration** `short nOptVALUE2;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L62) **field_declaration** `short nOptVALUE3;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L63) **field_declaration** `short nOptVALUE4;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L66) **field_declaration** `DWORD dwPetID;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L67) **field_declaration** `DWORD dwVehicleID;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L69) **field_declaration** `bool bVietnamGainItem;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L72) **field_declaration** `WORD wColor1;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L73) **field_declaration** `WORD wColor2;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L75) **field_declaration** `char szName[MAX_ITEMLINK_NAME_SIZE];`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L168) **field_declaration** `void BuildFilter( CString strItemName, BYTE uGrade, BOOL bWrap, CString strWrapItem );`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L10) `#ifndef GLITEMLINK_H_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L11) `#define GLITEMLINK_H_`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L13) `#if _MSC_VER > 1000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L15) `#endif`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L22) `#define ITEMCOLOR_WHITE_ITEM_LINK 32767`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L179) `#endif`

## Function list
- [L77–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L77-L118) `SITEMLINK() : bUSE( false ) , sNativeID(false) , nidDISGUISE(false) , tBORNTIME(0) , tDISGUISE(0) , lnGenNum(0) , wTurnNum(1) , cGenType(0) , cChnID(0) , cFieldID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , cOptTYPE1(0) , cOptTYPE2(0) , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) , nOptVALUE2(0) , nOptVALUE3(0) , nOptVALUE4(0) , dwPetID(0) , dwVehicleID( 0 ) , bVietnamGainItem( false ) /*item color, Juver, 2018/01/04 */ , wColor1(ITEMCOLOR_WHITE_ITEM_LINK) , wColor2(ITEMCOLOR_WHITE_ITEM_LINK)` → [`SITEMLINK`](../../../symbols/b3.md#sym-b3df63e6c1f6b890f85426ec86b6f6b05cb0a4a3)
- [L120–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L120-L165) `SITEMLINK& operator= ( const SITEMLINK &value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L170–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L170-L174) `CString GetFilter()` → [`GetFilter`](../../../symbols/24.md#sym-24b13fed6145e421482ed6f7a43155379a13aa0b)

### SITEMLINK — [L77–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L77-L118)

`SITEMLINK() : bUSE( false ) , sNativeID(false) , nidDISGUISE(false) , tBORNTIME(0) , tDISGUISE(0) , lnGenNum(0) , wTurnNum(1) , cGenType(0) , cChnID(0) , cFieldID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , cOptTYPE1(0) , cOptTYPE2(0) , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) , nOptVALUE2(0) , nOptVALUE3(0) , nOptVALUE4(0) , dwPetID(0) , dwVehicleID( 0 ) , bVietnamGainItem( false ) /*item color, Juver, 2018/01/04 */ , wColor1(ITEMCOLOR_WHITE_ITEM_LINK) , wColor2(ITEMCOLOR_WHITE_ITEM_LINK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L117) **call_expression** `StringCchCopy( szName, MAX_ITEMLINK_NAME_SIZE, "<string>" )`

### operator= — [L120–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L120-L165)

`SITEMLINK& operator= ( const SITEMLINK &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L122) **assignment_expression** `bUSE = value.bUSE`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L123) **assignment_expression** `sNativeID = value.sNativeID`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L124) **assignment_expression** `nidDISGUISE = value.nidDISGUISE`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L125) **assignment_expression** `tBORNTIME = value.tBORNTIME`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L126) **assignment_expression** `tDISGUISE = value.tDISGUISE`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L128) **assignment_expression** `lnGenNum = value.lnGenNum`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L129) **assignment_expression** `wTurnNum = value.wTurnNum`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L130) **assignment_expression** `cGenType = value.cGenType`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L131) **assignment_expression** `cChnID = value.cChnID`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L133) **assignment_expression** `cFieldID = value.cFieldID`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L135) **assignment_expression** `cDAMAGE = value.cDAMAGE`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L136) **assignment_expression** `cDEFENSE = value.cDEFENSE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L137) **assignment_expression** `cRESIST_FIRE = value.cRESIST_FIRE`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L138) **assignment_expression** `cRESIST_ICE = value.cRESIST_ICE`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L139) **assignment_expression** `cRESIST_ELEC = value.cRESIST_ELEC`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L140) **assignment_expression** `cRESIST_POISON = value.cRESIST_POISON`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L141) **assignment_expression** `cRESIST_SPIRIT = value.cRESIST_SPIRIT`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L143) **assignment_expression** `cOptTYPE1 = value.cOptTYPE1`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L144) **assignment_expression** `cOptTYPE2 = value.cOptTYPE2`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L145) **assignment_expression** `cOptTYPE3 = value.cOptTYPE3`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L146) **assignment_expression** `cOptTYPE4 = value.cOptTYPE4`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L148) **assignment_expression** `nOptVALUE1 = value.nOptVALUE1`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L149) **assignment_expression** `nOptVALUE2 = value.nOptVALUE2`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L150) **assignment_expression** `nOptVALUE3 = value.nOptVALUE3`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L151) **assignment_expression** `nOptVALUE4 = value.nOptVALUE4`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L153) **assignment_expression** `dwPetID = value.dwPetID`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L154) **assignment_expression** `dwVehicleID = value.dwVehicleID`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L156) **assignment_expression** `bVietnamGainItem = value.bVietnamGainItem`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L159) **assignment_expression** `wColor1 = value.wColor1`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L160) **assignment_expression** `wColor2 = value.wColor2`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L162) **call_expression** `StringCchCopy( szName, MAX_ITEMLINK_NAME_SIZE, value.szName )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L164) **return_statement** `return *this;`

### GetFilter — [L170–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L170-L174)

`CString GetFilter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L172) **init_declarator** `str = szName`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L173) **return_statement** `return str;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L13) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L117), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L162)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemLink.h#L26) `MAX_ITEMLINK_NAME_SIZE = 100,`
