# RanSource/Lib_Client/G-Logic/GLItem.cpp — part 2

[Back to file index](GLItem.cpp.md)

- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L786) **return_statement** `return cGRADE;`


### SITEMCUSTOM::SITEMCUSTOM — [L790–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L790-L829)

`SITEMCUSTOM::SITEMCUSTOM () : sNativeID(false) , nidDISGUISE(false) , tBORNTIME(0) , tDISGUISE(0) , lnGenNum(0) , wTurnNum(1) , cGenType(EMGEN_DEFAULT) , cChnID(0) , cFieldID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , cOptTYPE1(0) , cOptTYPE2(0) , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) , nOptVALUE2(0) , nOptVALUE3(0) , nOptVALUE4(0) , dwPetID(0) , dwVehicleID( 0 ) , bVietnamGainItem( false ) /*item color, Juver, 2018/01/04 */ , wColor1(ITEMCOLOR_WHITE) , wColor2(ITEMCOLOR_WHITE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SITEMCUSTOM::SITEMCUSTOM — [L831–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L831-L871)

`SITEMCUSTOM::SITEMCUSTOM ( SNATIVEID sNID ) : sNativeID(sNID) , nidDISGUISE(false) , tBORNTIME(0) , tDISGUISE(0) , lnGenNum(0) , wTurnNum(1) , cGenType(EMGEN_DEFAULT) , cChnID(0) , cFieldID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESIST_FIRE(0) , cRESIST_ICE(0) , cRESIST_ELEC(0) , cRESIST_POISON(0) , cRESIST_SPIRIT(0) , cOptTYPE1(0) , cOptTYPE2(0) , cOptTYPE3(0) , cOptTYPE4(0) , nOptVALUE1(0) , nOptVALUE2(0) , nOptVALUE3(0) , nOptVALUE4(0) , dwPetID(0) , dwVehicleID( 0 ) , bVietnamGainItem ( 0 ) /*item color, Juver, 2018/01/04 */ , wColor1(ITEMCOLOR_WHITE) , wColor2(ITEMCOLOR_WHITE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SITEMCUSTOM::ResetGrind — [L873–911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L873-L911)

`void SITEMCUSTOM::ResetGrind ( EMGRINDING_TYPE emTYPE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L875) **switch_statement** `switch ( emTYPE )`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L877) **case_statement** `case EMGRINDING_NONE`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L878) **assignment_expression** `cDAMAGE = (0)`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L879) **assignment_expression** `cDEFENSE = (0)`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L881) **assignment_expression** `cRESIST_FIRE = (0)`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L882) **assignment_expression** `cRESIST_ICE = (0)`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L883) **assignment_expression** `cRESIST_ELEC = (0)`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L884) **assignment_expression** `cRESIST_POISON = (0)`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L885) **assignment_expression** `cRESIST_SPIRIT = (0)`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L886) **break_statement** `break;`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L888) **case_statement** `case EMGRINDING_DAMAGE`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L889) **assignment_expression** `cDAMAGE = (0)`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L890) **break_statement** `break;`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L891) **case_statement** `case EMGRINDING_DEFENSE`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L892) **assignment_expression** `cDEFENSE = (0)`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L893) **break_statement** `break;`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L895) **case_statement** `case EMGRINDING_RESIST_FIRE`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L896) **assignment_expression** `cRESIST_FIRE = (0)`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L897) **break_statement** `break;`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L898) **case_statement** `case EMGRINDING_RESIST_ICE`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L899) **assignment_expression** `cRESIST_ICE = (0)`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L900) **break_statement** `break;`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L901) **case_statement** `case EMGRINDING_RESIST_ELEC`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L902) **assignment_expression** `cRESIST_ELEC = (0)`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L903) **break_statement** `break;`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L904) **case_statement** `case EMGRINDING_RESIST_POISON`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L905) **assignment_expression** `cRESIST_POISON = (0)`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L906) **break_statement** `break;`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L907) **case_statement** `case EMGRINDING_RESIST_SPIRIT`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L908) **assignment_expression** `cRESIST_SPIRIT = (0)`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L909) **break_statement** `break;`


### SITEMCUSTOM::operator == — [L913–916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L913-L916)

`bool SITEMCUSTOM::operator == ( const SITEMCUSTOM &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L915) **call_expression** `memcmp(this,&value,sizeof(SITEMCUSTOM))`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L915) **return_statement** `return !memcmp(this,&value,sizeof(SITEMCUSTOM));`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L915) **sizeof_expression** `sizeof(SITEMCUSTOM)`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L915) **unary_expression** `!memcmp(this,&value,sizeof(SITEMCUSTOM))`


### SITEMCUSTOM::operator != — [L918–921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L918-L921)

`bool SITEMCUSTOM::operator != ( const SITEMCUSTOM &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L920) **binary_expression** `0!=memcmp(this,&value,sizeof(SITEMCUSTOM))`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L920) **call_expression** `memcmp(this,&value,sizeof(SITEMCUSTOM))`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L920) **return_statement** `return 0!=memcmp(this,&value,sizeof(SITEMCUSTOM));`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L920) **sizeof_expression** `sizeof(SITEMCUSTOM)`


### SITEMCUSTOM::Assign — [L923–958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L923-L958)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_100 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L925) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L927) **assignment_expression** `cGenType = EMGEN_OLD`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L929) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L931) **assignment_expression** `cDAMAGE = CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L931) **call_expression** `CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L932) **assignment_expression** `cDEFENSE = CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L932) **call_expression** `CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L934) **assignment_expression** `cRESIST_FIRE = CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L934) **call_expression** `CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L935) **assignment_expression** `cRESIST_ICE = CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L935) **call_expression** `CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L936) **assignment_expression** `cRESIST_ELEC = CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L936) **call_expression** `CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L937) **assignment_expression** `cRESIST_POISON = CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L937) **call_expression** `CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_ELEC==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_FIRE==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_ICE==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_POISON==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **binary_expression** `cRESIST_SPIRIT==9`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L939) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L941) **call_expression** `GLItemMan::GetInstance()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L941) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L941) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L943) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L943) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L943) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L944) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L944) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L944) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L944) **call_expression** `GLPADATA(0,0)`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L944) **if_statement** `if ( !bRESET_GRINDING )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L944) **unary_expression** `!bRESET_GRINDING`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L945) **if_statement** `if ( bRESET_GRINDING )`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L947) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L948) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L949) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L950) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L951) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L956) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L957) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L960–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L960-L996)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_101 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L962) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L964) **assignment_expression** `cGenType = EMGEN_OLD`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L966) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L968) **assignment_expression** `cDAMAGE = CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L968) **call_expression** `CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L969) **assignment_expression** `cDEFENSE = CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L969) **call_expression** `CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L971) **assignment_expression** `cRESIST_FIRE = CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L971) **call_expression** `CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L972) **assignment_expression** `cRESIST_ICE = CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L972) **call_expression** `CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L973) **assignment_expression** `cRESIST_ELEC = CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L973) **call_expression** `CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L974) **assignment_expression** `cRESIST_POISON = CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L974) **call_expression** `CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L975) **assignment_expression** `cRESIST_SPIRIT = CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L975) **call_expression** `CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_ELEC==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_FIRE==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_ICE==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_POISON==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **binary_expression** `cRESIST_SPIRIT==9`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L977) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L979) **call_expression** `GLItemMan::GetInstance()`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L979) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L979) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L981) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L981) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L981) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L982) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L982) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L982) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L982) **call_expression** `GLPADATA(0,0)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L982) **if_statement** `if ( !bRESET_GRINDING )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L982) **unary_expression** `!bRESET_GRINDING`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L983) **if_statement** `if ( bRESET_GRINDING )`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L985) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L986) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L987) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L988) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L989) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L994) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L995) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L998–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L998-L1036)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_102 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1000) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1002) **assignment_expression** `cGenType = sOld.cGenType`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1003) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1004) **assignment_expression** `lnGenNum = sOld.dwGenNum`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1006) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1008) **assignment_expression** `cDAMAGE = CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1008) **call_expression** `CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1009) **assignment_expression** `cDEFENSE = CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1009) **call_expression** `CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1011) **assignment_expression** `cRESIST_FIRE = CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1011) **call_expression** `CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1012) **assignment_expression** `cRESIST_ICE = CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1012) **call_expression** `CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1013) **assignment_expression** `cRESIST_ELEC = CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1013) **call_expression** `CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1014) **assignment_expression** `cRESIST_POISON = CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1014) **call_expression** `CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1015) **assignment_expression** `cRESIST_SPIRIT = CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1015) **call_expression** `CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_ELEC==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_FIRE==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_ICE==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_POISON==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **binary_expression** `cRESIST_SPIRIT==9`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1017) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1019) **call_expression** `GLItemMan::GetInstance()`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1019) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1019) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1021) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1021) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1021) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1022) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1022) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1022) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1022) **call_expression** `GLPADATA(0,0)`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1022) **if_statement** `if ( !bRESET_GRINDING )`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1022) **unary_expression** `!bRESET_GRINDING`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1023) **if_statement** `if ( bRESET_GRINDING )`
- [L1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1025) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1026) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1027) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1028) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1029) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1034) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1035) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1038–1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1038-L1076)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_103 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1040) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1042) **assignment_expression** `cGenType = sOld.cGenType`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1043) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1044) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1046) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1048) **assignment_expression** `cDAMAGE = CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1048) **call_expression** `CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1049) **assignment_expression** `cDEFENSE = CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1049) **call_expression** `CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1051) **assignment_expression** `cRESIST_FIRE = CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1051) **call_expression** `CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1052) **assignment_expression** `cRESIST_ICE = CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1052) **call_expression** `CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1053) **assignment_expression** `cRESIST_ELEC = CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1053) **call_expression** `CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1054) **assignment_expression** `cRESIST_POISON = CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1054) **call_expression** `CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1055) **assignment_expression** `cRESIST_SPIRIT = CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1055) **call_expression** `CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_ELEC==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_FIRE==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_ICE==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_POISON==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **binary_expression** `cRESIST_SPIRIT==9`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1057) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1059) **call_expression** `GLItemMan::GetInstance()`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1059) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1059) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1061) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1061) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1061) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1062) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1062) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1062) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1062) **call_expression** `GLPADATA(0,0)`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1062) **if_statement** `if ( !bRESET_GRINDING )`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1062) **unary_expression** `!bRESET_GRINDING`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1063) **if_statement** `if ( bRESET_GRINDING )`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1065) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1066) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1067) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1068) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1069) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1074) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1075) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1078–1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1078-L1118)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_104 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1080) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1081) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1082) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1084) **assignment_expression** `cGenType = sOld.cGenType`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1085) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1086) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1088) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1090) **assignment_expression** `cDAMAGE = CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1090) **call_expression** `CAST2GRADE ( sOld.nDamage, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1091) **assignment_expression** `cDEFENSE = CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1091) **call_expression** `CAST2GRADE ( sOld.nDefense, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1093) **assignment_expression** `cRESIST_FIRE = CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1093) **call_expression** `CAST2GRADE ( sOld.sResist.nFire, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1094) **assignment_expression** `cRESIST_ICE = CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1094) **call_expression** `CAST2GRADE ( sOld.sResist.nIce, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1095) **assignment_expression** `cRESIST_ELEC = CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1095) **call_expression** `CAST2GRADE ( sOld.sResist.nElectric, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1096) **assignment_expression** `cRESIST_POISON = CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1096) **call_expression** `CAST2GRADE ( sOld.sResist.nPoison, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1097) **assignment_expression** `cRESIST_SPIRIT = CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1097) **call_expression** `CAST2GRADE ( sOld.sResist.nSpirit, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_ELEC==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_FIRE==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_ICE==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_POISON==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **binary_expression** `cRESIST_SPIRIT==9`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1099) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1101) **call_expression** `GLItemMan::GetInstance()`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1101) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1101) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1103) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1103) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1103) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1104) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1104) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1104) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1104) **call_expression** `GLPADATA(0,0)`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1104) **if_statement** `if ( !bRESET_GRINDING )`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1104) **unary_expression** `!bRESET_GRINDING`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1105) **if_statement** `if ( bRESET_GRINDING )`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1107) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1108) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1109) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1110) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1111) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1116) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1117) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1120–1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1120-L1160)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_105 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1122) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1123) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1124) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1126) **assignment_expression** `cGenType = sOld.cGenType`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1127) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1128) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1130) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1132) **assignment_expression** `cDAMAGE = CAST2GRADE_EX ( sOld.cDAMAGE, 3, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1132) **call_expression** `CAST2GRADE_EX ( sOld.cDAMAGE, 3, GLCONST_CHAR::wDAMAGE_GRADE )`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1133) **assignment_expression** `cDEFENSE = CAST2GRADE_EX ( sOld.cDEFENSE, 3, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1133) **call_expression** `CAST2GRADE_EX ( sOld.cDEFENSE, 3, GLCONST_CHAR::wDEFENSE_GRADE )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1135) **assignment_expression** `cRESIST_FIRE = CAST2GRADE_EX ( sOld.cRESIST_FIRE, 3, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1135) **call_expression** `CAST2GRADE_EX ( sOld.cRESIST_FIRE, 3, GLCONST_CHAR::wRESIST_FIRE_GRADE )`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1136) **assignment_expression** `cRESIST_ICE = CAST2GRADE_EX ( sOld.cRESIST_ICE, 3, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1136) **call_expression** `CAST2GRADE_EX ( sOld.cRESIST_ICE, 3, GLCONST_CHAR::wRESIST_ICE_GRADE )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1137) **assignment_expression** `cRESIST_ELEC = CAST2GRADE_EX ( sOld.cRESIST_ELEC, 3, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1137) **call_expression** `CAST2GRADE_EX ( sOld.cRESIST_ELEC, 3, GLCONST_CHAR::wRESIST_ELEC_GRADE )`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1138) **assignment_expression** `cRESIST_POISON = CAST2GRADE_EX ( sOld.cRESIST_POISON, 3, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1138) **call_expression** `CAST2GRADE_EX ( sOld.cRESIST_POISON, 3, GLCONST_CHAR::wRESIST_POISON_GRADE )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1139) **assignment_expression** `cRESIST_SPIRIT = CAST2GRADE_EX ( sOld.cRESIST_SPIRIT, 3, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1139) **call_expression** `CAST2GRADE_EX ( sOld.cRESIST_SPIRIT, 3, GLCONST_CHAR::wRESIST_SPIRIT_GRADE )`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_ELEC==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_FIRE==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_ICE==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_POISON==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **binary_expression** `cRESIST_SPIRIT==9`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1141) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1143) **call_expression** `GLItemMan::GetInstance()`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1143) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1143) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1145) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1145) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1145) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1146) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1146) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1146) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1146) **call_expression** `GLPADATA(0,0)`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1146) **if_statement** `if ( !bRESET_GRINDING )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1146) **unary_expression** `!bRESET_GRINDING`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1147) **if_statement** `if ( bRESET_GRINDING )`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1149) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1150) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1151) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1152) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1153) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1158) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1159) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1162–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1162-L1203)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_106 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1164) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1165) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1166) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1167) **assignment_expression** `tDISGUISE = 0`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1169) **assignment_expression** `cGenType = sOld.cGenType`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1170) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1171) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1173) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1175) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1176) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1178) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1179) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1180) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1181) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1182) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_ELEC==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_FIRE==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_ICE==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_POISON==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **binary_expression** `cRESIST_SPIRIT==9`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1184) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1186) **call_expression** `GLItemMan::GetInstance()`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1186) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1186) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1188) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1188) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1188) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1189) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1189) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1189) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1189) **call_expression** `GLPADATA(0,0)`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1189) **if_statement** `if ( !bRESET_GRINDING )`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1189) **unary_expression** `!bRESET_GRINDING`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1190) **if_statement** `if ( bRESET_GRINDING )`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1192) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1193) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1194) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1195) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1196) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1201) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1202) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1205–1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1205-L1247)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_107 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1207) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1208) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1209) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1210) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1212) **assignment_expression** `cGenType = sOld.cGenType`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1213) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1214) **assignment_expression** `cChnID = 0`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1215) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1217) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1219) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1220) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1222) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1223) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1224) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1225) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1226) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_ELEC==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_FIRE==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_ICE==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_POISON==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **binary_expression** `cRESIST_SPIRIT==9`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1228) **if_statement** `if ( cRESIST_FIRE==9 && cRESIST_ICE==9 && cRESIST_ELEC==9 && cRESIST_POISON==9 && cRESIST_SPIRIT==9 )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1230) **call_expression** `GLItemMan::GetInstance()`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1230) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1230) **init_declarator** `*pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1232) **binary_expression** `pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1232) **binary_expression** `pITEM->sSuitOp.wReModelNum==0`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1232) **init_declarator** `bRESET_GRINDING = pITEM && pITEM->sSuitOp.wReModelNum==0`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1233) **assignment_expression** `bRESET_GRINDING = ( pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) ) )`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1233) **binary_expression** `pITEM && ( pITEM->sSuitOp.gdDamage != GLPADATA(0,0) )`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1233) **binary_expression** `pITEM->sSuitOp.gdDamage != GLPADATA(0,0)`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1233) **call_expression** `GLPADATA(0,0)`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1233) **if_statement** `if ( !bRESET_GRINDING )`
- [L1233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1233) **unary_expression** `!bRESET_GRINDING`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1234) **if_statement** `if ( bRESET_GRINDING )`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1236) **call_expression** `ResetGrind(EMGRINDING_RESIST_FIRE)`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1237) **call_expression** `ResetGrind(EMGRINDING_RESIST_ICE)`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1238) **call_expression** `ResetGrind(EMGRINDING_RESIST_ELEC)`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1239) **call_expression** `ResetGrind(EMGRINDING_RESIST_POISON)`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1240) **call_expression** `ResetGrind(EMGRINDING_RESIST_SPIRIT)`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1245) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1246) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1249–1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1249-L1274)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_108 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1251) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1252) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1253) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1254) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1256) **assignment_expression** `cGenType = sOld.cGenType`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1257) **assignment_expression** `cChnID = sOld.cChnID`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1258) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1259) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1260) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1262) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1263) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1265) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1266) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1267) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1268) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1269) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1272) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1273) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1276–1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1276-L1311)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_109 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1278) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1279) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1280) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1281) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1283) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1284) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1285) **assignment_expression** `cGenType = sOld.cGenType`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1286) **assignment_expression** `cChnID = sOld.cChnID`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1288) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1290) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1291) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1292) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1293) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1294) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1295) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1296) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1298) **assignment_expression** `cOptTYPE1 = sOld.cOptTYPE1`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1299) **assignment_expression** `cOptTYPE2 = sOld.cOptTYPE2`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1300) **assignment_expression** `cOptTYPE3 = sOld.cOptTYPE3`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1301) **assignment_expression** `cOptTYPE4 = sOld.cOptTYPE4`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1303) **assignment_expression** `nOptVALUE1 = sOld.nOptVALUE1`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1304) **assignment_expression** `nOptVALUE2 = sOld.nOptVALUE2`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1305) **assignment_expression** `nOptVALUE3 = sOld.nOptVALUE3`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1306) **assignment_expression** `nOptVALUE4 = sOld.nOptVALUE4`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1309) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1310) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1313–1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1313-L1349)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_110 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1315) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1316) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1317) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1318) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1320) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1321) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1322) **assignment_expression** `cGenType = sOld.cGenType`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1323) **assignment_expression** `cChnID = sOld.cChnID`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1325) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1327) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1328) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1329) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1330) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1331) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1332) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1333) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1335) **assignment_expression** `cOptTYPE1 = sOld.cOptTYPE1`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1336) **assignment_expression** `cOptTYPE2 = sOld.cOptTYPE2`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1337) **assignment_expression** `cOptTYPE3 = sOld.cOptTYPE3`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1338) **assignment_expression** `cOptTYPE4 = sOld.cOptTYPE4`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1340) **assignment_expression** `nOptVALUE1 = sOld.nOptVALUE1`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1341) **assignment_expression** `nOptVALUE2 = sOld.nOptVALUE2`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1342) **assignment_expression** `nOptVALUE3 = sOld.nOptVALUE3`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1343) **assignment_expression** `nOptVALUE4 = sOld.nOptVALUE4`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1344) **assignment_expression** `dwPetID = sOld.dwPetID`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1347) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1348) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1351–1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1351-L1388)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_111 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1353) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1354) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1355) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1356) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1358) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1359) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1360) **assignment_expression** `cGenType = sOld.cGenType`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1361) **assignment_expression** `cChnID = sOld.cChnID`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1363) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1365) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1366) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1367) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1368) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1369) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1370) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1371) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1373) **assignment_expression** `cOptTYPE1 = sOld.cOptTYPE1`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1374) **assignment_expression** `cOptTYPE2 = sOld.cOptTYPE2`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1375) **assignment_expression** `cOptTYPE3 = sOld.cOptTYPE3`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1376) **assignment_expression** `cOptTYPE4 = sOld.cOptTYPE4`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1378) **assignment_expression** `nOptVALUE1 = sOld.nOptVALUE1`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1379) **assignment_expression** `nOptVALUE2 = sOld.nOptVALUE2`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1380) **assignment_expression** `nOptVALUE3 = sOld.nOptVALUE3`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1381) **assignment_expression** `nOptVALUE4 = sOld.nOptVALUE4`
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1382) **assignment_expression** `dwPetID = sOld.dwPetID`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1383) **assignment_expression** `dwVehicleID = sOld.dwVehicleID`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1386) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1387) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1390–1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1390-L1429)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_QUEST_115 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1392) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1393) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1394) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1395) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1397) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1398) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1399) **assignment_expression** `cGenType = sOld.cGenType`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1400) **assignment_expression** `cChnID = sOld.cChnID`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1402) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1404) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1405) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1406) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1407) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1408) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1409) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1410) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1412) **assignment_expression** `cOptTYPE1 = sOld.cOptTYPE1`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1413) **assignment_expression** `cOptTYPE2 = sOld.cOptTYPE2`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1414) **assignment_expression** `cOptTYPE3 = sOld.cOptTYPE3`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1415) **assignment_expression** `cOptTYPE4 = sOld.cOptTYPE4`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1417) **assignment_expression** `nOptVALUE1 = sOld.nOptVALUE1`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1418) **assignment_expression** `nOptVALUE2 = sOld.nOptVALUE2`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1419) **assignment_expression** `nOptVALUE3 = sOld.nOptVALUE3`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1420) **assignment_expression** `nOptVALUE4 = sOld.nOptVALUE4`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1421) **assignment_expression** `dwPetID = sOld.dwPetID`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1422) **assignment_expression** `dwVehicleID = sOld.dwVehicleID`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1424) **assignment_expression** `bVietnamGainItem = sOld.bVietnamGainItem`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1427) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1428) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1431–1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1431-L1470)

`void SITEMCUSTOM::Assign ( const SITEMCUSTOM_112 &sOld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1433) **assignment_expression** `sNativeID = sOld.sNativeID`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1434) **assignment_expression** `nidDISGUISE = sOld.nidDISGUISE`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1435) **assignment_expression** `tBORNTIME = sOld.tBORNTIME`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1436) **assignment_expression** `tDISGUISE = sOld.tDISGUISE`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1438) **assignment_expression** `lnGenNum = sOld.lnGenNum`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1439) **assignment_expression** `wTurnNum = sOld.wTurnNum`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1440) **assignment_expression** `cGenType = sOld.cGenType`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1441) **assignment_expression** `cChnID = sOld.cChnID`
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1443) **assignment_expression** `cFieldID = sOld.cFieldID`
- [L1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1445) **assignment_expression** `cDAMAGE = sOld.cDAMAGE`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1446) **assignment_expression** `cDEFENSE = sOld.cDEFENSE`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1447) **assignment_expression** `cRESIST_FIRE = sOld.cRESIST_FIRE`
- [L1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1448) **assignment_expression** `cRESIST_ICE = sOld.cRESIST_ICE`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1449) **assignment_expression** `cRESIST_ELEC = sOld.cRESIST_ELEC`
- [L1450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1450) **assignment_expression** `cRESIST_POISON = sOld.cRESIST_POISON`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1451) **assignment_expression** `cRESIST_SPIRIT = sOld.cRESIST_SPIRIT`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1453) **assignment_expression** `cOptTYPE1 = sOld.cOptTYPE1`
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1454) **assignment_expression** `cOptTYPE2 = sOld.cOptTYPE2`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1455) **assignment_expression** `cOptTYPE3 = sOld.cOptTYPE3`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1456) **assignment_expression** `cOptTYPE4 = sOld.cOptTYPE4`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1458) **assignment_expression** `nOptVALUE1 = sOld.nOptVALUE1`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1459) **assignment_expression** `nOptVALUE2 = sOld.nOptVALUE2`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1460) **assignment_expression** `nOptVALUE3 = sOld.nOptVALUE3`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1461) **assignment_expression** `nOptVALUE4 = sOld.nOptVALUE4`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1462) **assignment_expression** `dwPetID = sOld.dwPetID`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1463) **assignment_expression** `dwVehicleID = sOld.dwVehicleID`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1465) **assignment_expression** `bVietnamGainItem = sOld.bVietnamGainItem`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1468) **assignment_expression** `wColor1 = ITEMCOLOR_WHITE`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1469) **assignment_expression** `wColor2 = ITEMCOLOR_WHITE`


### SITEMCUSTOM::Assign — [L1472–1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1472-L1506)

`void SITEMCUSTOM::Assign ( const SITEM_LOBY &sOldLoby )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1474) **assignment_expression** `sNativeID = sOldLoby.sNativeID`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1475) **assignment_expression** `nidDISGUISE = sOldLoby.nidDISGUISE`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1477) **assignment_expression** `lnGenNum = sOldLoby.lnGenNum`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1478) **assignment_expression** `wTurnNum = sOldLoby.wTurnNum`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1479) **assignment_expression** `cGenType = sOldLoby.cGenType`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1480) **assignment_expression** `cChnID = sOldLoby.cChnID`
- [L1482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1482) **assignment_expression** `cFieldID = sOldLoby.cFieldID`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1484) **assignment_expression** `cDAMAGE = sOldLoby.cDAMAGE`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1485) **assignment_expression** `cDEFENSE = sOldLoby.cDEFENSE`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1486) **assignment_expression** `cRESIST_FIRE = sOldLoby.cRESIST_FIRE`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1487) **assignment_expression** `cRESIST_ICE = sOldLoby.cRESIST_ICE`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1488) **assignment_expression** `cRESIST_ELEC = sOldLoby.cRESIST_ELEC`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1489) **assignment_expression** `cRESIST_POISON = sOldLoby.cRESIST_POISON`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1490) **assignment_expression** `cRESIST_SPIRIT = sOldLoby.cRESIST_SPIRIT`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1493) **assignment_expression** `cOptTYPE1 = sOldLoby.cOptTYPE1`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1494) **assignment_expression** `cOptTYPE2 = sOldLoby.cOptTYPE2`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1495) **assignment_expression** `cOptTYPE3 = sOldLoby.cOptTYPE3`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1496) **assignment_expression** `cOptTYPE4 = sOldLoby.cOptTYPE4`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1498) **assignment_expression** `nOptVALUE1 = sOldLoby.nOptVALUE1`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1499) **assignment_expression** `nOptVALUE2 = sOldLoby.nOptVALUE2`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1500) **assignment_expression** `nOptVALUE3 = sOldLoby.nOptVALUE3`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1501) **assignment_expression** `nOptVALUE4 = sOldLoby.nOptVALUE4`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1504) **assignment_expression** `wColor1 = sOldLoby.wColor1`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1505) **assignment_expression** `wColor2 = sOldLoby.wColor2`


### SITEMCUSTOM::Assign — [L1508–1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1508-L1523)

`void SITEMCUSTOM::Assign ( const SITEMCLIENT &sClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1510) **assignment_expression** `nidDISGUISE = sClient.nidDISGUISE`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1511) **assignment_expression** `sNativeID = sClient.sNativeID`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1512) **assignment_expression** `wTurnNum = sClient.wTurnNum`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1514) **binary_expression** `sClient.GETOptTYPE1() == EMR_OPT_MOVE_SPEED`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1514) **call_expression** `sClient.GETOptTYPE1()`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1514) **if_statement** `if ( sClient.GETOptTYPE1() == EMR_OPT_MOVE_SPEED )`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1516) **assignment_expression** `cOptTYPE1 = sClient.cOptTYPE1`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1517) **assignment_expression** `nOptVALUE1 = sClient.nOptVALUE1`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1521) **assignment_expression** `wColor1 = sClient.wColor1`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1522) **assignment_expression** `wColor2 = sClient.wColor2`


### SITEMCUSTOM::Assign — [L1526–1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1526-L1564)

`void SITEMCUSTOM::Assign ( const SITEMLINK &sItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1528) **assignment_expression** `sNativeID = sItemLink.sNativeID`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1529) **assignment_expression** `nidDISGUISE = sItemLink.nidDISGUISE`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1530) **assignment_expression** `tBORNTIME = sItemLink.tBORNTIME`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1531) **assignment_expression** `tDISGUISE = sItemLink.tDISGUISE`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1533) **assignment_expression** `lnGenNum = sItemLink.lnGenNum`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1534) **assignment_expression** `wTurnNum = sItemLink.wTurnNum`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1535) **assignment_expression** `cGenType = sItemLink.cGenType`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1536) **assignment_expression** `cChnID = sItemLink.cChnID`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1538) **assignment_expression** `cFieldID = sItemLink.cFieldID`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1540) **assignment_expression** `cDAMAGE = sItemLink.cDAMAGE`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1541) **assignment_expression** `cDEFENSE = sItemLink.cDEFENSE`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1542) **assignment_expression** `cRESIST_FIRE = sItemLink.cRESIST_FIRE`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1543) **assignment_expression** `cRESIST_ICE = sItemLink.cRESIST_ICE`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1544) **assignment_expression** `cRESIST_ELEC = sItemLink.cRESIST_ELEC`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1545) **assignment_expression** `cRESIST_POISON = sItemLink.cRESIST_POISON`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1546) **assignment_expression** `cRESIST_SPIRIT = sItemLink.cRESIST_SPIRIT`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1548) **assignment_expression** `cOptTYPE1 = sItemLink.cOptTYPE1`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1549) **assignment_expression** `cOptTYPE2 = sItemLink.cOptTYPE2`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1550) **assignment_expression** `cOptTYPE3 = sItemLink.cOptTYPE3`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1551) **assignment_expression** `cOptTYPE4 = sItemLink.cOptTYPE4`
- [L1553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1553) **assignment_expression** `nOptVALUE1 = sItemLink.nOptVALUE1`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1554) **assignment_expression** `nOptVALUE2 = sItemLink.nOptVALUE2`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1555) **assignment_expression** `nOptVALUE3 = sItemLink.nOptVALUE3`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1556) **assignment_expression** `nOptVALUE4 = sItemLink.nOptVALUE4`
- [L1557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1557) **assignment_expression** `dwPetID = sItemLink.dwPetID`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1558) **assignment_expression** `dwVehicleID = sItemLink.dwVehicleID`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1559) **assignment_expression** `bVietnamGainItem = sItemLink.bVietnamGainItem`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1562) **assignment_expression** `wColor1 = sItemLink.wColor1`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1563) **assignment_expression** `wColor2 = sItemLink.wColor2`


### SITEMCUSTOM::Convert — [L1567–1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1567-L1605)

`void SITEMCUSTOM::Convert ( SITEMLINK &sItemLink )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1569) **assignment_expression** `sItemLink.sNativeID = sNativeID`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1570) **assignment_expression** `sItemLink.nidDISGUISE = nidDISGUISE`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1571) **assignment_expression** `sItemLink.tBORNTIME = tBORNTIME`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1572) **assignment_expression** `sItemLink.tDISGUISE = tDISGUISE`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1574) **assignment_expression** `sItemLink.lnGenNum = lnGenNum`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1575) **assignment_expression** `sItemLink.wTurnNum = wTurnNum`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1576) **assignment_expression** `sItemLink.cGenType = cGenType`
- [L1577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1577) **assignment_expression** `sItemLink.cChnID = cChnID`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1579) **assignment_expression** `sItemLink.cFieldID = cFieldID`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1581) **assignment_expression** `sItemLink.cDAMAGE = cDAMAGE`
- [L1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1582) **assignment_expression** `sItemLink.cDEFENSE = cDEFENSE`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1583) **assignment_expression** `sItemLink.cRESIST_FIRE = cRESIST_FIRE`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1584) **assignment_expression** `sItemLink.cRESIST_ICE = cRESIST_ICE`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1585) **assignment_expression** `sItemLink.cRESIST_ELEC = cRESIST_ELEC`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1586) **assignment_expression** `sItemLink.cRESIST_POISON = cRESIST_POISON`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1587) **assignment_expression** `sItemLink.cRESIST_SPIRIT = cRESIST_SPIRIT`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1589) **assignment_expression** `sItemLink.cOptTYPE1 = cOptTYPE1`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1590) **assignment_expression** `sItemLink.cOptTYPE2 = cOptTYPE2`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1591) **assignment_expression** `sItemLink.cOptTYPE3 = cOptTYPE3`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1592) **assignment_expression** `sItemLink.cOptTYPE4 = cOptTYPE4`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1594) **assignment_expression** `sItemLink.nOptVALUE1 = nOptVALUE1`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1595) **assignment_expression** `sItemLink.nOptVALUE2 = nOptVALUE2`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1596) **assignment_expression** `sItemLink.nOptVALUE3 = nOptVALUE3`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1597) **assignment_expression** `sItemLink.nOptVALUE4 = nOptVALUE4`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1598) **assignment_expression** `sItemLink.dwPetID = dwPetID`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1599) **assignment_expression** `sItemLink.dwVehicleID = dwVehicleID`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1600) **assignment_expression** `sItemLink.bVietnamGainItem = bVietnamGainItem`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1603) **assignment_expression** `sItemLink.wColor1 = wColor1`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1604) **assignment_expression** `sItemLink.wColor2 = wColor2`


### SITEMCUSTOM::GETGRADE_DAMAGE — [L1611–1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1611-L1668)

`WORD SITEMCUSTOM::GETGRADE_DAMAGE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1613) **call_expression** `grade_damage()`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1613) **init_declarator** `cGRADE = grade_damage()`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1614) **assignment_expression** `cGRADE = GLCONST_CHAR::wGRADE_MAX`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1614) **binary_expression** `cGRADE > GLCONST_CHAR::wGRADE_MAX`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1614) **if_statement** `if ( cGRADE > GLCONST_CHAR::wGRADE_MAX )`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1616) **binary_expression** `cGRADE > GRADE_HIGH`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1616) **if_statement** `if ( cGRADE > GRADE_HIGH )`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1618) **call_expression** `getdamage()`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1618) **init_declarator** `wDAMAGE = getdamage().wHigh`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1619) **call_expression** `getmadamage()`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1619) **init_declarator** `wMaDAMAGE = getmadamage()`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1620) **call_expression** `max (wDAMAGE,wMaDAMAGE)`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1620) **init_declarator** `wDAMAGE_RATE = max (wDAMAGE,wMaDAMAGE)`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1622) **binary_expression** `cGRADE - GRADE_HIGH`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1622) **binary_expression** `cGRADE - GRADE_HIGH - 1`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1622) **init_declarator** `cOVER = cGRADE - GRADE_HIGH - 1`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1623) **binary_expression** `GRADE_HIGH - GRADE_NORMAL`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1623) **init_declarator** `cOVER_N = GRADE_HIGH - GRADE_NORMAL`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1627) **assignment_expression** `wDAMAGE_RATE = (WORD) ( wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER_N * 0.01f )`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1627) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1627) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER_N`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1627) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER_N * 0.01f`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1627) **call_expression** `(WORD) ( wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER_N * 0.01f )`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1629) **assignment_expression** `wDAMAGE_RATE += GLCONST_CHAR::wDAMAGE_GRADE * GRADE_NORMAL`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1629) **binary_expression** `GLCONST_CHAR::wDAMAGE_GRADE * GRADE_NORMAL`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1631) **assignment_expression** `wDAMAGE_RATE = (WORD)( wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE_TOP[cOVER] )`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1631) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE_TOP[cOVER]`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1631) **call_expression** `(WORD)( wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE_TOP[cOVER] )`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1634) **binary_expression** `GLCONST_CHAR::wDAMAGE_GRADE * GRADE_HIGH`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1634) **init_declarator** `wDAMAGE_VALUE = GLCONST_CHAR::wDAMAGE_GRADE * GRADE_HIGH`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1636) **assignment_expression** `wDAMAGE_VALUE = wDAMAGE_VALUE * GLCONST_CHAR::fDAMAGE_GRADE_TOP[cOVER]`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1636) **binary_expression** `wDAMAGE_VALUE * GLCONST_CHAR::fDAMAGE_GRADE_TOP[cOVER]`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1639) **call_expression** `max ( wDAMAGE_RATE, wDAMAGE_VALUE )`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1639) **return_statement** `return max ( wDAMAGE_RATE, wDAMAGE_VALUE );`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1643) **binary_expression** `cGRADE > GRADE_NORMAL`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1643) **if_statement** `if ( cGRADE > GRADE_NORMAL )`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1646) **call_expression** `getdamage()`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1646) **init_declarator** `wDAMAGE = getdamage().wHigh`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1647) **call_expression** `getmadamage()`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1647) **init_declarator** `wMaDAMAGE = getmadamage()`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1648) **call_expression** `max (wDAMAGE,wMaDAMAGE)`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1648) **init_declarator** `wDAMAGE_RATE = max (wDAMAGE,wMaDAMAGE)`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1650) **binary_expression** `cGRADE-GRADE_NORMAL`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1650) **init_declarator** `cOVER = cGRADE-GRADE_NORMAL`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1654) **assignment_expression** `wDAMAGE_RATE = (WORD) ( wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER * 0.01f )`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1654) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1654) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1654) **binary_expression** `wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER * 0.01f`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1654) **call_expression** `(WORD) ( wDAMAGE_RATE * GLCONST_CHAR::fDAMAGE_GRADE * cOVER * 0.01f )`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1656) **assignment_expression** `wDAMAGE_RATE += GLCONST_CHAR::wDAMAGE_GRADE * GRADE_NORMAL`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1656) **binary_expression** `GLCONST_CHAR::wDAMAGE_GRADE * GRADE_NORMAL`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1659) **binary_expression** `GLCONST_CHAR::wDAMAGE_GRADE * cGRADE`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1659) **init_declarator** `wDAMAGE_VALUE = GLCONST_CHAR::wDAMAGE_GRADE * cGRADE`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1662) **call_expression** `max ( wDAMAGE_RATE, wDAMAGE_VALUE )`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1662) **return_statement** `return max ( wDAMAGE_RATE, wDAMAGE_VALUE );`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1666) **binary_expression** `GLCONST_CHAR::wDAMAGE_GRADE * cGRADE`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1666) **init_declarator** `wDAMAGE_VALUE = GLCONST_CHAR::wDAMAGE_GRADE * cGRADE`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1667) **return_statement** `return wDAMAGE_VALUE;`


### SITEMCUSTOM::GETGRADE_DEFENSE — [L1670–1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1670-L1728)

`WORD SITEMCUSTOM::GETGRADE_DEFENSE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1672) **call_expression** `grade_defense()`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1672) **init_declarator** `cGRADE = grade_defense()`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1673) **assignment_expression** `cGRADE = GLCONST_CHAR::wGRADE_MAX`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1673) **binary_expression** `cGRADE > GLCONST_CHAR::wGRADE_MAX`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1673) **if_statement** `if ( cGRADE > GLCONST_CHAR::wGRADE_MAX )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1676) **binary_expression** `cGRADE > GRADE_HIGH`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1676) **if_statement** `if ( cGRADE > GRADE_HIGH )`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1679) **call_expression** `getdefense()`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1679) **init_declarator** `wDEFENSE_RATE = getdefense()`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1682) **binary_expression** `cGRADE - GRADE_HIGH`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1682) **binary_expression** `cGRADE - GRADE_HIGH - 1`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1682) **init_declarator** `cOVER = cGRADE - GRADE_HIGH - 1`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1683) **binary_expression** `GRADE_HIGH - GRADE_NORMAL`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1683) **init_declarator** `cOVER_N = GRADE_HIGH - GRADE_NORMAL`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1687) **assignment_expression** `wDEFENSE_RATE = (WORD) ( wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER_N * 0.01f )`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1687) **binary_expression** `wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1687) **binary_expression** `wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER_N`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1687) **binary_expression** `wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER_N * 0.01f`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1687) **call_expression** `(WORD) ( wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER_N * 0.01f )`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1689) **assignment_expression** `wDEFENSE_RATE += GLCONST_CHAR::wDEFENSE_GRADE*GRADE_NORMAL`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1689) **binary_expression** `GLCONST_CHAR::wDEFENSE_GRADE*GRADE_NORMAL`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1691) **assignment_expression** `wDEFENSE_RATE = (WORD) ( wDEFENSE_RATE * GLCONST_CHAR::fDEFENSE_GRADE_TOP[cOVER] )`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1691) **binary_expression** `wDEFENSE_RATE * GLCONST_CHAR::fDEFENSE_GRADE_TOP[cOVER]`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1691) **call_expression** `(WORD) ( wDEFENSE_RATE * GLCONST_CHAR::fDEFENSE_GRADE_TOP[cOVER] )`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1694) **binary_expression** `GLCONST_CHAR::wDEFENSE_GRADE * GRADE_HIGH`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1694) **init_declarator** `wDEFENSE_VALUE = GLCONST_CHAR::wDEFENSE_GRADE * GRADE_HIGH`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1697) **assignment_expression** `wDEFENSE_VALUE = wDEFENSE_VALUE * GLCONST_CHAR::fDEFENSE_GRADE_TOP[cOVER]`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1697) **binary_expression** `wDEFENSE_VALUE * GLCONST_CHAR::fDEFENSE_GRADE_TOP[cOVER]`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1700) **call_expression** `max ( wDEFENSE_RATE, wDEFENSE_VALUE )`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1700) **return_statement** `return max ( wDEFENSE_RATE, wDEFENSE_VALUE );`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1704) **binary_expression** `cGRADE > GRADE_NORMAL`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1704) **if_statement** `if ( cGRADE > GRADE_NORMAL )`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1707) **call_expression** `getdefense()`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1707) **init_declarator** `wDEFENSE_RATE = getdefense()`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1710) **binary_expression** `cGRADE-GRADE_NORMAL`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1710) **init_declarator** `cOVER = cGRADE-GRADE_NORMAL`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1714) **assignment_expression** `wDEFENSE_RATE = (WORD) ( wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER * 0.01f )`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1714) **binary_expression** `wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1714) **binary_expression** `wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1714) **binary_expression** `wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER * 0.01f`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1714) **call_expression** `(WORD) ( wDEFENSE_RATE*GLCONST_CHAR::fDEFENSE_GRADE * cOVER * 0.01f )`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1716) **assignment_expression** `wDEFENSE_RATE += GLCONST_CHAR::wDEFENSE_GRADE*GRADE_NORMAL`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1716) **binary_expression** `GLCONST_CHAR::wDEFENSE_GRADE*GRADE_NORMAL`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1719) **binary_expression** `GLCONST_CHAR::wDEFENSE_GRADE * cGRADE`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1719) **init_declarator** `wDEFENSE_VALUE = GLCONST_CHAR::wDEFENSE_GRADE * cGRADE`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1722) **call_expression** `max ( wDEFENSE_RATE, wDEFENSE_VALUE )`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1722) **return_statement** `return max ( wDEFENSE_RATE, wDEFENSE_VALUE );`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1726) **binary_expression** `GLCONST_CHAR::wDEFENSE_GRADE * cGRADE`
- [L1726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1726) **init_declarator** `wDEFENSE_VALUE = GLCONST_CHAR::wDEFENSE_GRADE * cGRADE`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1727) **return_statement** `return wDEFENSE_VALUE;`


### SITEMCUSTOM::GETGRADE_RESIST_FIRE — [L1730–1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1730-L1736)

`WORD SITEMCUSTOM::GETGRADE_RESIST_FIRE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1732) **call_expression** `grade_fire()`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1732) **init_declarator** `cGRADE = grade_fire()`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1733) **assignment_expression** `cGRADE = GLCONST_CHAR::wGRADE_MAX_REGI`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1733) **binary_expression** `cGRADE > GLCONST_CHAR::wGRADE_MAX`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1733) **if_statement** `if ( cGRADE > GLCONST_CHAR::wGRADE_MAX )`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1735) **binary_expression** `GLCONST_CHAR::wRESIST_FIRE_GRADE * cGRADE`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1735) **return_statement** `return GLCONST_CHAR::wRESIST_FIRE_GRADE * cGRADE;`


### SITEMCUSTOM::GETGRADE_RESIST_ICE — [L1738–1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1738-L1744)

`WORD SITEMCUSTOM::GETGRADE_RESIST_ICE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.cpp#L1740) **call_expression** `grade_ice()`
