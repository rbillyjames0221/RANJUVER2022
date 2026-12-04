# RanSource/Lib_Client/G-Logic/GLogixExPC.cpp — part 5

[Back to file index](GLogixExPC.cpp.md)

- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2970) **return_statement** `return FALSE;`
- [L2970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2970) **unary_expression** `!(sItem.sBasicOp.dwReqCharClass&m_emClass)`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2971) **binary_expression** `sItem.sBasicOp.dwReqSchool&index2school(m_wSchool)`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2971) **call_expression** `index2school(m_wSchool)`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2971) **if_statement** `if ( !(sItem.sBasicOp.dwReqSchool&index2school(m_wSchool)) )`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2971) **return_statement** `return FALSE;`
- [L2971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2971) **unary_expression** `!(sItem.sBasicOp.dwReqSchool&index2school(m_wSchool))`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2973) **binary_expression** `m_wLevel+wAPT`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2973) **binary_expression** `m_wLevel+wAPT < sItem.sBasicOp.wReqLevelDW`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2973) **if_statement** `if ( m_wLevel+wAPT < sItem.sBasicOp.wReqLevelDW )`
- [L2973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2973) **return_statement** `return FALSE;`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2974) **binary_expression** `m_wLevel > sItem.sBasicOp.wReqLevelUP`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2974) **binary_expression** `sItem.sBasicOp.wReqLevelUP && m_wLevel > sItem.sBasicOp.wReqLevelUP`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2974) **if_statement** `if ( sItem.sBasicOp.wReqLevelUP && m_wLevel > sItem.sBasicOp.wReqLevelUP )`
- [L2974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2974) **return_statement** `return FALSE;`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2976) **return_statement** `return TRUE;`


### GLCHARLOGIC::SIMPLE_CHECK_ITEM — [L2979–3005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2979-L3005)

`BOOL GLCHARLOGIC::SIMPLE_CHECK_ITEM ( SNATIVEID sNativeID, SNATIVEID sDisguiseID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2981) **binary_expression** `sNativeID==NATIVEID_NULL()`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2981) **call_expression** `NATIVEID_NULL()`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2981) **if_statement** `if ( sNativeID==NATIVEID_NULL() )`
- [L2981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2981) **return_statement** `return FALSE;`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2982) **binary_expression** `sDisguiseID==NATIVEID_NULL()`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2982) **call_expression** `NATIVEID_NULL()`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2982) **if_statement** `if ( sDisguiseID==NATIVEID_NULL() )`
- [L2982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2982) **return_statement** `return FALSE;`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2984) **call_expression** `GLItemMan::GetInstance()`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2984) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L2984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2984) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2985) **binary_expression** `pItem==NULL`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2985) **if_statement** `if ( pItem==NULL )`
- [L2985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2985) **return_statement** `return FALSE;`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2987) **call_expression** `GLItemMan::GetInstance()`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2987) **call_expression** `GLItemMan::GetInstance().GetItem ( sDisguiseID )`
- [L2987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2987) **init_declarator** `* pItemDisguise = GLItemMan::GetInstance().GetItem ( sDisguiseID )`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2988) **binary_expression** `pItem==NULL`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2988) **if_statement** `if ( pItem==NULL )`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2988) **return_statement** `return FALSE;`
- [L2990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2990) **init_declarator** `&sItem = *pItem`
- [L2991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2991) **init_declarator** `&sItemDisguise = *pItemDisguise`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2992) **binary_expression** `( sItem.sSuitOp.emSuit==SUIT_HANDHELD )&&sItem.sBasicOp.emItemType==ITEM_SUIT`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2992) **binary_expression** `sItem.sBasicOp.emItemType==ITEM_SUIT`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2992) **binary_expression** `sItem.sSuitOp.emSuit==SUIT_HANDHELD`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2992) **init_declarator** `bArmor = (( sItem.sSuitOp.emSuit==SUIT_HANDHELD )&&sItem.sBasicOp.emItemType==ITEM_SUIT)`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2993) **cast_expression** `(WORD) GLCONST_CHAR::dwACCEPT_LOWERSTATS`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2993) **conditional_expression** `bArmor ? (WORD) GLCONST_CHAR::dwACCEPT_LOWERSTATS : 0`
- [L2993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2993) **init_declarator** `wAPT = bArmor ? (WORD) GLCONST_CHAR::dwACCEPT_LOWERSTATS : 0`
- [L2997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2997) **binary_expression** `sItem.sBasicOp.dwReqCharClass&m_emClass`
- [L2997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2997) **if_statement** `if( !(sItem.sBasicOp.dwReqCharClass&m_emClass) \|\| !(sItemDisguise.sBasicOp.dwReqCharClass&m_emClass) )`
- [L2997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2997) **unary_expression** `!(sItem.sBasicOp.dwReqCharClass&m_emClass)`
- [L2997–2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2997-L2998) **binary_expression** `!(sItem.sBasicOp.dwReqCharClass&m_emClass) \|\| !(sItemDisguise.sBasicOp.dwReqCharClass&m_emClass)`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2998) **binary_expression** `sItemDisguise.sBasicOp.dwReqCharClass&m_emClass`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2998) **return_statement** `return FALSE;`
- [L2998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2998) **unary_expression** `!(sItemDisguise.sBasicOp.dwReqCharClass&m_emClass)`
- [L2999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2999) **binary_expression** `sItem.sBasicOp.dwReqSchool&index2school(m_wSchool)`
- [L2999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2999) **call_expression** `index2school(m_wSchool)`
- [L2999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2999) **if_statement** `if ( !(sItem.sBasicOp.dwReqSchool&index2school(m_wSchool)) )`
- [L2999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2999) **return_statement** `return FALSE;`
- [L2999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L2999) **unary_expression** `!(sItem.sBasicOp.dwReqSchool&index2school(m_wSchool))`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3001) **binary_expression** `m_wLevel+wAPT`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3001) **binary_expression** `m_wLevel+wAPT < sItem.sBasicOp.wReqLevelDW`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3001) **if_statement** `if ( m_wLevel+wAPT < sItem.sBasicOp.wReqLevelDW )`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3001) **return_statement** `return FALSE;`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3002) **binary_expression** `m_wLevel > sItem.sBasicOp.wReqLevelUP`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3002) **binary_expression** `sItem.sBasicOp.wReqLevelUP && m_wLevel > sItem.sBasicOp.wReqLevelUP`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3002) **if_statement** `if ( sItem.sBasicOp.wReqLevelUP && m_wLevel > sItem.sBasicOp.wReqLevelUP )`
- [L3002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3002) **return_statement** `return FALSE;`
- [L3004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3004) **return_statement** `return TRUE;`


### GLCHARLOGIC::ACCEPT_ITEM — [L3007–3068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3007-L3068)

`BOOL GLCHARLOGIC::ACCEPT_ITEM ( SNATIVEID sNativeID, SNATIVEID sDisguiseID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3009) **binary_expression** `sNativeID==NATIVEID_NULL()`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3009) **call_expression** `NATIVEID_NULL()`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3009) **if_statement** `if ( sNativeID==NATIVEID_NULL() )`
- [L3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3009) **return_statement** `return FALSE;`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3010) **binary_expression** `sDisguiseID==NATIVEID_NULL()`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3010) **call_expression** `NATIVEID_NULL()`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3010) **if_statement** `if ( sDisguiseID==NATIVEID_NULL() )`
- [L3010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3010) **return_statement** `return FALSE;`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3012) **call_expression** `GLItemMan::GetInstance()`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3012) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3012) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3013) **binary_expression** `pItem==NULL`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3013) **if_statement** `if ( pItem==NULL )`
- [L3013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3013) **return_statement** `return FALSE;`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3015) **call_expression** `GLItemMan::GetInstance()`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3015) **call_expression** `GLItemMan::GetInstance().GetItem ( sDisguiseID )`
- [L3015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3015) **init_declarator** `* pItemDisguise = GLItemMan::GetInstance().GetItem ( sDisguiseID )`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3016) **binary_expression** `pItem==NULL`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3016) **if_statement** `if ( pItem==NULL )`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3016) **return_statement** `return FALSE;`
- [L3018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3018) **init_declarator** `&sItem = *pItem`
- [L3019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3019) **init_declarator** `&sItemDisguise = *pItemDisguise`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3020) **binary_expression** `( sItem.sSuitOp.emSuit==SUIT_HANDHELD )&&sItem.sBasicOp.emItemType==ITEM_SUIT`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3020) **binary_expression** `sItem.sBasicOp.emItemType==ITEM_SUIT`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3020) **binary_expression** `sItem.sSuitOp.emSuit==SUIT_HANDHELD`
- [L3020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3020) **init_declarator** `bArmor = (( sItem.sSuitOp.emSuit==SUIT_HANDHELD )&&sItem.sBasicOp.emItemType==ITEM_SUIT)`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3021) **cast_expression** `(WORD) GLCONST_CHAR::dwACCEPT_LOWERSTATS`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3021) **conditional_expression** `bArmor ? (WORD) GLCONST_CHAR::dwACCEPT_LOWERSTATS : 0`
- [L3021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3021) **init_declarator** `wAPT = bArmor ? (WORD) GLCONST_CHAR::dwACCEPT_LOWERSTATS : 0`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3025) **binary_expression** `sItem.sBasicOp.dwReqCharClass&m_emClass`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3025) **if_statement** `if( !(sItem.sBasicOp.dwReqCharClass&m_emClass) \|\| !(sItemDisguise.sBasicOp.dwReqCharClass&m_emClass) )`
- [L3025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3025) **unary_expression** `!(sItem.sBasicOp.dwReqCharClass&m_emClass)`
- [L3025–3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3025-L3026) **binary_expression** `!(sItem.sBasicOp.dwReqCharClass&m_emClass) \|\| !(sItemDisguise.sBasicOp.dwReqCharClass&m_emClass)`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3026) **binary_expression** `sItemDisguise.sBasicOp.dwReqCharClass&m_emClass`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3026) **return_statement** `return FALSE;`
- [L3026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3026) **unary_expression** `!(sItemDisguise.sBasicOp.dwReqCharClass&m_emClass)`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3027) **binary_expression** `sItem.sBasicOp.dwReqSchool&index2school(m_wSchool)`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3027) **call_expression** `index2school(m_wSchool)`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3027) **if_statement** `if ( !(sItem.sBasicOp.dwReqSchool&index2school(m_wSchool)) )`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3027) **return_statement** `return FALSE;`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3027) **unary_expression** `!(sItem.sBasicOp.dwReqSchool&index2school(m_wSchool))`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3029) **binary_expression** `sItem.sBasicOp.emReqBright!=BRIGHT_BOTH`
- [L3029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3029) **if_statement** `if ( sItem.sBasicOp.emReqBright!=BRIGHT_BOTH )`
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3031) **binary_expression** `GETBRIGHT()!=sItem.sBasicOp.emReqBright`
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3031) **call_expression** `GETBRIGHT()`
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3031) **if_statement** `if ( GETBRIGHT()!=sItem.sBasicOp.emReqBright )`
- [L3031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3031) **return_statement** `return FALSE;`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3034) **binary_expression** `m_wSUM_PA < sItem.sBasicOp.wReqPA`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3034) **if_statement** `if ( m_wSUM_PA < sItem.sBasicOp.wReqPA )`
- [L3034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3034) **return_statement** `return FALSE;`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3035) **binary_expression** `m_wSUM_SA < sItem.sBasicOp.wReqSA`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3035) **if_statement** `if ( m_wSUM_SA < sItem.sBasicOp.wReqSA )`
- [L3035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3035) **return_statement** `return FALSE;`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3038) **binary_expression** `sItem.sBasicOp.dwReqUserNum != 0`
- [L3038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3038) **if_statement** `if ( sItem.sBasicOp.dwReqUserNum != 0 )`
- [L3040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3040) **binary_expression** `GetUserID() != sItem.sBasicOp.dwReqUserNum`
- [L3040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3040) **call_expression** `GetUserID()`
- [L3040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3040) **if_statement** `if ( GetUserID() != sItem.sBasicOp.dwReqUserNum )`
- [L3040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3040) **return_statement** `return FALSE;`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3044) **binary_expression** `sItem.sBasicOp.dwReqContributionPoint != 0`
- [L3044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3044) **if_statement** `if ( sItem.sBasicOp.dwReqContributionPoint != 0 )`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3046) **binary_expression** `m_llContributionPoint < sItem.sBasicOp.dwReqContributionPoint`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3046) **if_statement** `if ( m_llContributionPoint < sItem.sBasicOp.dwReqContributionPoint )`
- [L3046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3046) **return_statement** `return FALSE;`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3050) **binary_expression** `sItem.sBasicOp.dwReqActivityPoint != 0`
- [L3050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3050) **if_statement** `if( sItem.sBasicOp.dwReqActivityPoint != 0 )`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3052) **binary_expression** `m_dwActivityPoint < sItem.sBasicOp.dwReqActivityPoint`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3052) **if_statement** `if( m_dwActivityPoint < sItem.sBasicOp.dwReqActivityPoint )`
- [L3052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3052) **return_statement** `return FALSE;`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3055) **binary_expression** `m_wLevel+wAPT`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3055) **binary_expression** `m_wLevel+wAPT < sItem.sBasicOp.wReqLevelDW`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3055) **if_statement** `if ( m_wLevel+wAPT < sItem.sBasicOp.wReqLevelDW )`
- [L3055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3055) **return_statement** `return FALSE;`
- [L3056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3056) **binary_expression** `m_wLevel > sItem.sBasicOp.wReqLevelUP`
- [L3056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3056) **binary_expression** `sItem.sBasicOp.wReqLevelUP && m_wLevel > sItem.sBasicOp.wReqLevelUP`
- [L3056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3056) **if_statement** `if ( sItem.sBasicOp.wReqLevelUP && m_wLevel > sItem.sBasicOp.wReqLevelUP )`
- [L3056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3056) **return_statement** `return FALSE;`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3057) **call_expression** `m_sSUMSTATS.CHECK_REQ ( sItem.sBasicOp.sReqStats, wAPT )`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3057) **if_statement** `if ( !m_sSUMSTATS.CHECK_REQ ( sItem.sBasicOp.sReqStats, wAPT ) )`
- [L3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3057) **unary_expression** `!m_sSUMSTATS.CHECK_REQ ( sItem.sBasicOp.sReqStats, wAPT )`
- [L3058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3058) **return_statement** `return FALSE;`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3060) **binary_expression** `pItem->sSkillBookOp.sSkill_ID!=NATIVEID_NULL()`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3060) **call_expression** `NATIVEID_NULL()`
- [L3060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3060) **if_statement** `if ( pItem->sSkillBookOp.sSkill_ID!=NATIVEID_NULL() && pItem->sBasicOp.emItemType != ITEM_FOOD ) /*itemfood system, Juver, 2017/05/25 */`
- [L3060–3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3060-L3061) **binary_expression** `pItem->sSkillBookOp.sSkill_ID!=NATIVEID_NULL() && pItem->sBasicOp.emItemType != ITEM_FOOD`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3061) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_FOOD`
- [L3063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3063) **binary_expression** `CHECKLEARNABLE_SKILL ( pItem->sSkillBookOp.sSkill_ID )!=EMSKILL_LEARN_OK`
- [L3063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3063) **call_expression** `CHECKLEARNABLE_SKILL ( pItem->sSkillBookOp.sSkill_ID )`
- [L3063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3063) **if_statement** `if ( CHECKLEARNABLE_SKILL ( pItem->sSkillBookOp.sSkill_ID )!=EMSKILL_LEARN_OK )`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3064) **return_statement** `return FALSE;`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3067) **return_statement** `return TRUE;`


### GLCHARLOGIC::CALC_ACCEPTP — [L3070–3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3070-L3087)

`WORD GLCHARLOGIC::CALC_ACCEPTP ( SNATIVEID sNativeID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3072) **init_declarator** `wATP = 0`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3073) **binary_expression** `sNativeID==NATIVEID_NULL()`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3073) **call_expression** `NATIVEID_NULL()`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3073) **if_statement** `if ( sNativeID==NATIVEID_NULL() )`
- [L3073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3073) **return_statement** `return wATP;`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3074) **call_expression** `GLItemMan::GetInstance()`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3074) **call_expression** `GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3074) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sNativeID )`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3075) **binary_expression** `pITEM==NULL`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3075) **if_statement** `if ( pITEM==NULL )`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3075) **return_statement** `return wATP;`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3077) **assignment_expression** `wATP += pITEM->sBasicOp.sReqStats.wPow - m_sSUMSTATS.wPow`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3077) **binary_expression** `m_sSUMSTATS.wPow < pITEM->sBasicOp.sReqStats.wPow`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3077) **binary_expression** `pITEM->sBasicOp.sReqStats.wPow - m_sSUMSTATS.wPow`
- [L3077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3077) **if_statement** `if ( m_sSUMSTATS.wPow < pITEM->sBasicOp.sReqStats.wPow )`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3078) **assignment_expression** `wATP += pITEM->sBasicOp.sReqStats.wStr - m_sSUMSTATS.wStr`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3078) **binary_expression** `m_sSUMSTATS.wStr < pITEM->sBasicOp.sReqStats.wStr`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3078) **binary_expression** `pITEM->sBasicOp.sReqStats.wStr - m_sSUMSTATS.wStr`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3078) **if_statement** `if ( m_sSUMSTATS.wStr < pITEM->sBasicOp.sReqStats.wStr )`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3079) **assignment_expression** `wATP += pITEM->sBasicOp.sReqStats.wSpi - m_sSUMSTATS.wSpi`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3079) **binary_expression** `m_sSUMSTATS.wSpi < pITEM->sBasicOp.sReqStats.wSpi`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3079) **binary_expression** `pITEM->sBasicOp.sReqStats.wSpi - m_sSUMSTATS.wSpi`
- [L3079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3079) **if_statement** `if ( m_sSUMSTATS.wSpi < pITEM->sBasicOp.sReqStats.wSpi )`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3080) **assignment_expression** `wATP += pITEM->sBasicOp.sReqStats.wDex - m_sSUMSTATS.wDex`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3080) **binary_expression** `m_sSUMSTATS.wDex < pITEM->sBasicOp.sReqStats.wDex`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3080) **binary_expression** `pITEM->sBasicOp.sReqStats.wDex - m_sSUMSTATS.wDex`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3080) **if_statement** `if ( m_sSUMSTATS.wDex < pITEM->sBasicOp.sReqStats.wDex )`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3081) **assignment_expression** `wATP += pITEM->sBasicOp.sReqStats.wInt - m_sSUMSTATS.wInt`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3081) **binary_expression** `m_sSUMSTATS.wInt < pITEM->sBasicOp.sReqStats.wInt`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3081) **binary_expression** `pITEM->sBasicOp.sReqStats.wInt - m_sSUMSTATS.wInt`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3081) **if_statement** `if ( m_sSUMSTATS.wInt < pITEM->sBasicOp.sReqStats.wInt )`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3082) **assignment_expression** `wATP += pITEM->sBasicOp.sReqStats.wSta - m_sSUMSTATS.wSta`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3082) **binary_expression** `m_sSUMSTATS.wSta < pITEM->sBasicOp.sReqStats.wSta`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3082) **binary_expression** `pITEM->sBasicOp.sReqStats.wSta - m_sSUMSTATS.wSta`
- [L3082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3082) **if_statement** `if ( m_sSUMSTATS.wSta < pITEM->sBasicOp.sReqStats.wSta )`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3084) **assignment_expression** `wATP += pITEM->sBasicOp.wReqLevelDW - m_wLevel`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3084) **binary_expression** `m_wLevel < pITEM->sBasicOp.wReqLevelDW`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3084) **binary_expression** `pITEM->sBasicOp.wReqLevelDW - m_wLevel`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3084) **if_statement** `if ( m_wLevel < pITEM->sBasicOp.wReqLevelDW )`
- [L3086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3086) **return_statement** `return wATP;`


### GLCHARLOGIC::BEGIN_ATTACK — [L3089–3127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3089-L3127)

`EMBEGINATTACK_FB GLCHARLOGIC::BEGIN_ATTACK ( WORD wStrikeNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3091) **call_expression** `GetCurRHand()`
- [L3091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3091) **init_declarator** `emRHand = GetCurRHand()`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3092) **call_expression** `GetCurLHand()`
- [L3092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3092) **init_declarator** `emLHand = GetCurLHand()`
- [L3094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3094) **call_expression** `GET_SLOT_ITEMDATA ( emRHand )`
- [L3094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3094) **init_declarator** `* pRHAND = GET_SLOT_ITEMDATA ( emRHand )`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3095) **call_expression** `GET_SLOT_ITEMDATA ( emLHand )`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3095) **init_declarator** `* pLHAND = GET_SLOT_ITEMDATA ( emLHand )`
- [L3097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3097) **binary_expression** `pRHAND && pRHAND->sSuitOp.emAttack==ITEMATT_BOW`
- [L3097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3097) **binary_expression** `pRHAND->sSuitOp.emAttack==ITEMATT_BOW`
- [L3097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3097) **if_statement** `if ( pRHAND && pRHAND->sSuitOp.emAttack==ITEMATT_BOW )`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3099) **binary_expression** `!pLHAND \|\| pLHAND->sBasicOp.emItemType != ITEM_ARROW`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3099) **binary_expression** `pLHAND->sBasicOp.emItemType != ITEM_ARROW`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3099) **if_statement** `if ( !pLHAND \|\| pLHAND->sBasicOp.emItemType != ITEM_ARROW )`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3099) **return_statement** `return EMBEGINA_ARROW;`
- [L3099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3099) **unary_expression** `!pLHAND`
- [L3102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3102) **init_declarator** `&wTurnNum = m_PutOnItems[emLHand].wTurnNum`
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3103) **assignment_expression** `wTurnNum -= wStrikeNum`
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3103) **binary_expression** `wTurnNum >= wStrikeNum`
- [L3103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3103) **if_statement** `if ( wTurnNum >= wStrikeNum )`
- [L3104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3104) **assignment_expression** `wTurnNum = 0`
- [L3108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3108) **binary_expression** `pRHAND->sSuitOp.emAttack==ITEMATT_GUN`
- [L3108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3108) **if_statement** `if ( pRHAND && ( pRHAND->sSuitOp.emAttack==ITEMATT_GUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_RAILGUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_PORTALGUN ) )`
- [L3108–3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3108-L3109) **binary_expression** `pRHAND->sSuitOp.emAttack==ITEMATT_GUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_RAILGUN`
- [L3108–3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3108-L3110) **binary_expression** `pRHAND && ( pRHAND->sSuitOp.emAttack==ITEMATT_GUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_RAILGUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_PORTALGUN )`
- [L3108–3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3108-L3110) **binary_expression** `pRHAND->sSuitOp.emAttack==ITEMATT_GUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_RAILGUN \|\| pRHAND->sSuitOp.emAttack==ITEMATT_PORTALGUN`
- [L3109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3109) **binary_expression** `pRHAND->sSuitOp.emAttack==ITEMATT_RAILGUN`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3110) **binary_expression** `pRHAND->sSuitOp.emAttack==ITEMATT_PORTALGUN`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3112) **binary_expression** `!pLHAND \|\| pLHAND->sBasicOp.emItemType != ITEM_BULLET`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3112) **binary_expression** `pLHAND->sBasicOp.emItemType != ITEM_BULLET`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3112) **if_statement** `if ( !pLHAND \|\| pLHAND->sBasicOp.emItemType != ITEM_BULLET )`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3112) **return_statement** `return EMBEGINA_BULLET;`
- [L3112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3112) **unary_expression** `!pLHAND`
- [L3114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3114) **init_declarator** `&wTurnNum = m_PutOnItems[emLHand].wTurnNum`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3115) **assignment_expression** `wTurnNum -= wStrikeNum`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3115) **binary_expression** `wTurnNum >= wStrikeNum`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3115) **if_statement** `if ( wTurnNum >= wStrikeNum )`
- [L3116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3116) **assignment_expression** `wTurnNum = 0`
- [L3119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3119) **init_declarator** `wDisSP = GLCONST_CHAR::wBASIC_DIS_SP`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3120) **assignment_expression** `wDisSP += pRHAND->sSuitOp.wReqSP`
- [L3120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3120) **if_statement** `if ( pRHAND )`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3121) **assignment_expression** `wDisSP += pLHAND->sSuitOp.wReqSP`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3121) **if_statement** `if ( pLHAND )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3124) **binary_expression** `m_sSP.wNow < (wDisSP*wStrikeNum)`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3124) **binary_expression** `wDisSP*wStrikeNum`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3124) **if_statement** `if ( m_sSP.wNow < (wDisSP*wStrikeNum) )`
- [L3124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3124) **return_statement** `return EMBEGINA_SP;`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3126) **return_statement** `return EMBEGINA_OK;`


### GLCHARLOGIC::VALID_LEVELUP — [L3129–3139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3129-L3139)

`BOOL GLCHARLOGIC::VALID_LEVELUP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3132) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3132) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3132) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3132) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3134) **binary_expression** `m_wLevel >= GLCONST_CHAR::wMAX_EXTREME_LEVEL`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3134) **if_statement** `if ( m_wLevel >= GLCONST_CHAR::wMAX_EXTREME_LEVEL )`
- [L3134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3134) **return_statement** `return FALSE;`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3136) **binary_expression** `m_wLevel >= GLCONST_CHAR::wMAX_LEVEL`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3136) **if_statement** `if ( m_wLevel >= GLCONST_CHAR::wMAX_LEVEL )`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3136) **return_statement** `return FALSE;`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3138) **binary_expression** `m_sExperience.lnNow >= GET_LEVELUP_EXP()`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3138) **call_expression** `GET_LEVELUP_EXP()`
- [L3138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3138) **return_statement** `return m_sExperience.lnNow >= GET_LEVELUP_EXP();`


### GLCHARLOGIC::GET_LEVELUP_EXP — [L3141–3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3141-L3151)

`LONGLONG GLCHARLOGIC::GET_LEVELUP_EXP () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3143) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3143) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3143) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L3143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3143) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3145) **call_expression** `GETLEVEL()`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3145) **call_expression** `GLOGICEX::GLNEEDEXP2(GETLEVEL())`
- [L3145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3145) **return_statement** `return GLOGICEX::GLNEEDEXP2(GETLEVEL());`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3149) **call_expression** `GETLEVEL()`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3149) **call_expression** `GLOGICEX::GLNEEDEXP(GETLEVEL())`
- [L3149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3149) **return_statement** `return GLOGICEX::GLNEEDEXP(GETLEVEL());`


### GLCHARLOGIC::LEVLEUP — [L3153–3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3153-L3193)

`void GLCHARLOGIC::LEVLEUP ( bool bInitNowExp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3155) **init_declarator** `bMaxLevel = FALSE`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3156) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3156) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3156) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L3156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3156) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3158) **assignment_expression** `bMaxLevel = TRUE`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3158) **binary_expression** `m_wLevel < GLCONST_CHAR::wMAX_EXTREME_LEVEL`
- [L3158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3158) **if_statement** `if( m_wLevel < GLCONST_CHAR::wMAX_EXTREME_LEVEL )`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3160) **assignment_expression** `bMaxLevel = TRUE`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3160) **binary_expression** `m_wLevel < GLCONST_CHAR::wMAX_LEVEL`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3160) **if_statement** `if( m_wLevel < GLCONST_CHAR::wMAX_LEVEL )`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3164) **if_statement** `if ( /*m_wLevel < GLCONST_CHAR::wMAX_LEVEL*/bMaxLevel )`
- [L3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3168) **assignment_expression** `m_sExperience.lnNow -= GET_LEVELUP_EXP()`
- [L3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3168) **call_expression** `GET_LEVELUP_EXP()`
- [L3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3171) **update_expression** `++m_wLevel`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3174) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3174) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3174) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3174) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L3176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3176) **assignment_expression** `m_wStatsPoint += GLCONST_CHAR::wLVL_2ndSTATS_P`
- [L3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3177) **assignment_expression** `m_dwSkillPoint += GLCONST_CHAR::wLVL_2ndSKILL_P`
- [L3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3181) **assignment_expression** `m_wStatsPoint += GLCONST_CHAR::wLVL_STATS_P`
- [L3182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3182) **assignment_expression** `m_dwSkillPoint += GLCONST_CHAR::wLVL_SKILL_P`
- [L3186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3186) **call_expression** `INIT_DATA(FALSE,FALSE,1.0f,bInitNowExp)`
- [L3189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3189) **call_expression** `m_sHP.TO_FULL ()`
- [L3190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3190) **call_expression** `m_sMP.TO_FULL ()`
- [L3191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3191) **call_expression** `m_sSP.TO_FULL ()`


### GLCHARLOGIC::STATSUP — [L3195–3256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3195-L3256)

`void GLCHARLOGIC::STATSUP ( EMSTATS emStats )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3197) **switch_statement** `switch ( emStats )`
- [L3199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3199) **case_statement** `case EMPOW`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3201) **binary_expression** `m_sStats.wPow >= GLCONST_CHAR::dwPowMax`
- [L3201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3201) **if_statement** `if ( m_sStats.wPow >= GLCONST_CHAR::dwPowMax )`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3203) **update_expression** `++m_sStats.wPow`
- [L3204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3204) **update_expression** `--m_wStatsPoint`
- [L3206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3206) **break_statement** `break;`
- [L3208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3208) **case_statement** `case EMSTR`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3210) **binary_expression** `m_sStats.wStr >= GLCONST_CHAR::dwStrMax`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3210) **if_statement** `if ( m_sStats.wStr >= GLCONST_CHAR::dwStrMax )`
- [L3212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3212) **update_expression** `++m_sStats.wStr`
- [L3213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3213) **update_expression** `--m_wStatsPoint`
- [L3215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3215) **break_statement** `break;`
- [L3217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3217) **case_statement** `case EMSPI`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3219) **binary_expression** `m_sStats.wSpi >= GLCONST_CHAR::dwSpiMax`
- [L3219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3219) **if_statement** `if ( m_sStats.wSpi >= GLCONST_CHAR::dwSpiMax )`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3221) **update_expression** `++m_sStats.wSpi`
- [L3222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3222) **update_expression** `--m_wStatsPoint`
- [L3224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3224) **break_statement** `break;`
- [L3226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3226) **case_statement** `case EMDEX`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3228) **binary_expression** `m_sStats.wDex >= GLCONST_CHAR::dwDexMax`
- [L3228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3228) **if_statement** `if ( m_sStats.wDex >= GLCONST_CHAR::dwDexMax )`
- [L3230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3230) **update_expression** `++m_sStats.wDex`
- [L3231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3231) **update_expression** `--m_wStatsPoint`
- [L3233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3233) **break_statement** `break;`
- [L3235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3235) **case_statement** `case EMINT`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3237) **binary_expression** `m_sStats.wInt >= GLCONST_CHAR::dwIntMax`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3237) **if_statement** `if ( m_sStats.wInt >= GLCONST_CHAR::dwIntMax )`
- [L3239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3239) **update_expression** `++m_sStats.wInt`
- [L3240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3240) **update_expression** `--m_wStatsPoint`
- [L3242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3242) **break_statement** `break;`
- [L3244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3244) **case_statement** `case EMSTA`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3246) **binary_expression** `m_sStats.wSta >= GLCONST_CHAR::dwStaMax`
- [L3246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3246) **if_statement** `if ( m_sStats.wSta >= GLCONST_CHAR::dwStaMax )`
- [L3248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3248) **update_expression** `++m_sStats.wSta`
- [L3249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3249) **update_expression** `--m_wStatsPoint`
- [L3252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3252) **break_statement** `break;`
- [L3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3255) **call_expression** `INIT_DATA(FALSE,FALSE)`


### GLCHARLOGIC::STATSUP — [L3259–3271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3259-L3271)

`void GLCHARLOGIC::STATSUP ( SCHARSTATS sStats )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3261) **assignment_expression** `m_sStats.wPow += sStats.wPow`
- [L3262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3262) **assignment_expression** `m_sStats.wStr += sStats.wStr`
- [L3263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3263) **assignment_expression** `m_sStats.wSpi += sStats.wSpi`
- [L3264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3264) **assignment_expression** `m_sStats.wDex += sStats.wDex`
- [L3265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3265) **assignment_expression** `m_sStats.wInt += sStats.wInt`
- [L3266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3266) **assignment_expression** `m_sStats.wSta += sStats.wSta`
- [L3268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3268) **assignment_expression** `m_wStatsPoint -= sStats.GetTotal()`
- [L3268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3268) **call_expression** `sStats.GetTotal()`
- [L3270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3270) **call_expression** `INIT_DATA(FALSE,FALSE)`


### GLCHARLOGIC::RESET_SKILL — [L3275–3327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3275-L3327)

`bool GLCHARLOGIC::RESET_SKILL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3277) **call_expression** `CharClassToIndex(m_emClass)`
- [L3277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3277) **init_declarator** `emINDEX = CharClassToIndex(m_emClass)`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3278) **call_expression** `GLCONST_CHAR::GET_CHAR_DATA2(m_wSchool,emINDEX)`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3278) **init_declarator** `& sCHARDATA = GLCONST_CHAR::GET_CHAR_DATA2(m_wSchool,emINDEX)`
- [L3282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3282) **init_declarator** `dwGiftSkill(0)`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3284) **call_expression** `m_cQuestPlay.GetQuestEnd()`
- [L3284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3284) **init_declarator** `& sQuestEnd = m_cQuestPlay.GetQuestEnd()`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3285) **call_expression** `sQuestEnd.begin()`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3285) **init_declarator** `pos = sQuestEnd.begin()`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3286) **call_expression** `sQuestEnd.end()`
- [L3286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3286) **init_declarator** `end = sQuestEnd.end()`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3287) **binary_expression** `pos!=end`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3287) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3287) **update_expression** `++pos`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3289) **init_declarator** `*pPROG = (*pos).second`
- [L3290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3290) **call_expression** `GLQuestMan::GetInstance()`
- [L3290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3290) **call_expression** `GLQuestMan::GetInstance().Find ( pPROG->m_sNID.dwID )`
- [L3290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3290) **init_declarator** `*pQUEST = GLQuestMan::GetInstance().Find ( pPROG->m_sNID.dwID )`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3291) **continue_statement** `continue;`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3291) **if_statement** `if ( !pQUEST )`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3291) **unary_expression** `!pQUEST`
- [L3293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3293) **assignment_expression** `dwGiftSkill += pQUEST->m_dwGiftSKILLPOINT`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3298) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3298) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3298) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L3298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3298) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3300) **assignment_expression** `m_dwSkillPoint = sCHARDATA.m_dwSkillPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSKILL_P + dwGiftSkill`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3300) **binary_expression** `(m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSKILL_P`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3300) **binary_expression** `m_wLevel-1`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3300) **binary_expression** `sCHARDATA.m_dwSkillPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSKILL_P`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3300) **binary_expression** `sCHARDATA.m_dwSkillPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSKILL_P + dwGiftSkill`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3304) **assignment_expression** `m_dwSkillPoint = sCHARDATA.m_dwSkillPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_SKILL_P + dwGiftSkill`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3304) **binary_expression** `(m_wLevel-1)*GLCONST_CHAR::wLVL_SKILL_P`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3304) **binary_expression** `m_wLevel-1`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3304) **binary_expression** `sCHARDATA.m_dwSkillPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_SKILL_P`
- [L3304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3304) **binary_expression** `sCHARDATA.m_dwSkillPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_SKILL_P + dwGiftSkill`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3309) **assignment_expression** `m_wSKILLQUICK_ACT = 0`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3310) **binary_expression** `i<EMSKILLQUICK_SIZE`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3310) **for_statement** `for ( int i=0; i<EMSKILLQUICK_SIZE; ++i )`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3310) **init_declarator** `i=0`
- [L3310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3310) **update_expression** `++i`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3312) **assignment_expression** `m_sSKILLQUICK[i] = SNATIVEID(false)`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3312) **call_expression** `SNATIVEID(false)`
- [L3319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3319) **call_expression** `m_ExpSkills.clear()`
- [L3324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3324) **call_expression** `INIT_DATA(FALSE,FALSE)`
- [L3326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3326) **return_statement** `return true;`


### GLCHARLOGIC::RESET_STATS — [L3332–3399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3332-L3399)

`bool GLCHARLOGIC::RESET_STATS ( const WORD wDIS )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3334) **call_expression** `CharClassToIndex(m_emClass)`
- [L3334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3334) **init_declarator** `emINDEX = CharClassToIndex(m_emClass)`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3335) **call_expression** `GLCONST_CHAR::GET_CHAR_DATA2(m_wSchool,emINDEX)`
- [L3335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3335) **init_declarator** `& sCHARDATA = GLCONST_CHAR::GET_CHAR_DATA2(m_wSchool,emINDEX)`
- [L3338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3338) **binary_expression** `wDIS==USHRT_MAX`
- [L3338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3338) **if_statement** `if ( wDIS==USHRT_MAX )`
- [L3342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3342) **init_declarator** `wGiftStats(0)`
- [L3344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3344) **call_expression** `m_cQuestPlay.GetQuestEnd()`
- [L3344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3344) **init_declarator** `& sQuestEnd = m_cQuestPlay.GetQuestEnd()`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3345) **call_expression** `sQuestEnd.begin()`
- [L3345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3345) **init_declarator** `pos = sQuestEnd.begin()`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3346) **call_expression** `sQuestEnd.end()`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3346) **init_declarator** `end = sQuestEnd.end()`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3347) **binary_expression** `pos!=end`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3347) **for_statement** `for ( ; pos!=end; ++pos )`
- [L3347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3347) **update_expression** `++pos`
- [L3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3349) **init_declarator** `*pPROG = (*pos).second`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3350) **call_expression** `GLQuestMan::GetInstance()`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3350) **call_expression** `GLQuestMan::GetInstance().Find ( pPROG->m_sNID.dwID )`
- [L3350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3350) **init_declarator** `*pQUEST = GLQuestMan::GetInstance().Find ( pPROG->m_sNID.dwID )`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3351) **continue_statement** `continue;`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3351) **if_statement** `if ( !pQUEST )`
- [L3351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3351) **unary_expression** `!pQUEST`
- [L3353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3353) **assignment_expression** `wGiftStats += (WORD) pQUEST->m_dwGiftSTATSPOINT`
- [L3353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3353) **cast_expression** `(WORD) pQUEST->m_dwGiftSTATSPOINT`
- [L3356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3356) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M`
- [L3356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3356) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W`
- [L3356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3356) **binary_expression** `m_CHARINDEX == GLCI_EXTREME_W`
- [L3356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3356) **if_statement** `if( m_CHARINDEX == GLCI_EXTREME_M \|\| m_CHARINDEX == GLCI_EXTREME_W )`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3358) **assignment_expression** `m_wStatsPoint = sCHARDATA.m_wStatsPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSTATS_P + wGiftStats`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3358) **binary_expression** `(m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSTATS_P`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3358) **binary_expression** `m_wLevel-1`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3358) **binary_expression** `sCHARDATA.m_wStatsPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSTATS_P`
- [L3358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3358) **binary_expression** `sCHARDATA.m_wStatsPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_2ndSTATS_P + wGiftStats`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3362) **assignment_expression** `m_wStatsPoint = sCHARDATA.m_wStatsPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_STATS_P + wGiftStats`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3362) **binary_expression** `(m_wLevel-1)*GLCONST_CHAR::wLVL_STATS_P`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3362) **binary_expression** `m_wLevel-1`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3362) **binary_expression** `sCHARDATA.m_wStatsPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_STATS_P`
- [L3362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3362) **binary_expression** `sCHARDATA.m_wStatsPoint + (m_wLevel-1)*GLCONST_CHAR::wLVL_STATS_P + wGiftStats`
- [L3365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3365) **call_expression** `m_sStats.RESET()`
- [L3367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3367) **return_statement** `return true;`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3371) **init_declarator** `wNOW_DIS(0)`
- [L3372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3372) **while_statement** `while(1)`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3374) **binary_expression** `wNOW_DIS>=wDIS`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3374) **break_statement** `break;`
- [L3374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3374) **if_statement** `if ( wNOW_DIS>=wDIS )`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3375) **break_statement** `break;`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3375) **call_expression** `m_sStats.IsZERO()`
- [L3375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3375) **if_statement** `if ( m_sStats.IsZERO() )`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3378) **binary_expression** `i<EMSIZE`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3378) **for_statement** `for ( int i=0; i<EMSIZE; ++i )`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3378) **init_declarator** `i=0`
- [L3378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3378) **update_expression** `++i`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3380) **binary_expression** `wNOW_DIS>=wDIS`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3380) **break_statement** `break;`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3380) **if_statement** `if ( wNOW_DIS>=wDIS )`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3381) **break_statement** `break;`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3381) **call_expression** `m_sStats.IsZERO()`
- [L3381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3381) **if_statement** `if ( m_sStats.IsZERO() )`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3383) **call_expression** `m_sStats.GET((EMSTATS)i)`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3383) **cast_expression** `(EMSTATS)i`
- [L3383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3383) **init_declarator** `&wSTAT = m_sStats.GET((EMSTATS)i)`
- [L3384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3384) **binary_expression** `wSTAT == 0`
- [L3384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3384) **continue_statement** `continue;`
- [L3384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3384) **if_statement** `if ( wSTAT == 0 )`
- [L3386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3386) **update_expression** `--wSTAT`
- [L3387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3387) **update_expression** `++wNOW_DIS`
- [L3392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3392) **assignment_expression** `m_wStatsPoint += wNOW_DIS`
- [L3396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3396) **call_expression** `INIT_DATA(FALSE,FALSE)`
- [L3398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3398) **return_statement** `return true;`


### GLCHARLOGIC::RESET_STATS_SKILL — [L3401–3408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3401-L3408)

`bool GLCHARLOGIC::RESET_STATS_SKILL ( const WORD wDIS_STAT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3404) **call_expression** `RESET_STATS ( wDIS_STAT )`
- [L3405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3405) **call_expression** `RESET_SKILL()`
- [L3407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3407) **return_statement** `return true;`


### GLCHARLOGIC::UPDATESKILLDELAY — [L3410–3425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3410-L3425)

`void GLCHARLOGIC::UPDATESKILLDELAY ( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3414) **call_expression** `m_SKILLDELAY.begin ()`
- [L3414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3414) **init_declarator** `iter = m_SKILLDELAY.begin ()`
- [L3415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3415) **call_expression** `m_SKILLDELAY.end ()`
- [L3415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3415) **init_declarator** `iter_end = m_SKILLDELAY.end ()`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3417) **binary_expression** `iter!=iter_end`
- [L3417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3417) **for_statement** `for ( ; iter!=iter_end; )`
- [L3419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3419) **init_declarator** `&fDelay = (*iter).second`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3420) **assignment_expression** `iter_del = iter++`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3420) **update_expression** `iter++`
- [L3422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3422) **assignment_expression** `fDelay -= fElapsedTime`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3423) **binary_expression** `fDelay <= 0.0f`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3423) **call_expression** `m_SKILLDELAY.erase ( iter_del )`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3423) **if_statement** `if ( fDelay <= 0.0f )`


### GLCHARLOGIC::LEARN_SKILL — [L3427–3452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3427-L3452)

`void GLCHARLOGIC::LEARN_SKILL ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3430) **call_expression** `GLSkillMan::GetInstance()`
- [L3430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3430) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3430) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3431) **if_statement** `if ( !pSkill )`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3431) **return_statement** `return;`
- [L3431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3431) **unary_expression** `!pSkill`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3435) **init_declarator** `&sSKILL_LEARN_LVL = pSkill->m_sLEARN.sLVL_STEP[0]`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3436) **binary_expression** `m_dwSkillPoint < sSKILL_LEARN_LVL.dwSKP`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3436) **if_statement** `if ( m_dwSkillPoint < sSKILL_LEARN_LVL.dwSKP )`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3436) **return_statement** `return;`
- [L3439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3439) **assignment_expression** `m_dwSkillPoint -= sSKILL_LEARN_LVL.dwSKP`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3444) **call_expression** `SCHARSKILL(skill_id,0)`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3444) **call_expression** `m_ExpSkills.insert ( std::make_pair(skill_id.dwID,SCHARSKILL(skill_id,0)) )`
- [L3444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3444) **call_expression** `std::make_pair(skill_id.dwID,SCHARSKILL(skill_id,0))`
- [L3448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3448) **binary_expression** `pSkill->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE`
- [L3448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3448) **if_statement** `if ( pSkill->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE )`
- [L3450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3450) **call_expression** `INIT_DATA ( FALSE, FALSE )`


### GLCHARLOGIC::LEARN_SKILL_QUEST — [L3454–3471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3454-L3471)

`bool GLCHARLOGIC::LEARN_SKILL_QUEST ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3457) **call_expression** `GLSkillMan::GetInstance()`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3457) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3457) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3458) **if_statement** `if ( !pSkill )`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3458) **return_statement** `return false;`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3458) **unary_expression** `!pSkill`
- [L3463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3463) **call_expression** `SCHARSKILL(skill_id,0)`
- [L3463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3463) **call_expression** `m_ExpSkills.insert ( std::make_pair(skill_id.dwID,SCHARSKILL(skill_id,0)) )`
- [L3463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3463) **call_expression** `std::make_pair(skill_id.dwID,SCHARSKILL(skill_id,0))`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3466) **binary_expression** `pSkill->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE`
- [L3466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3466) **if_statement** `if ( pSkill->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE )`
- [L3468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3468) **call_expression** `INIT_DATA ( FALSE, FALSE )`
- [L3470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3470) **return_statement** `return true;`


### GLCHARLOGIC::LVLUP_SKILL — [L3473–3503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3473-L3503)

`VOID GLCHARLOGIC::LVLUP_SKILL ( SNATIVEID skill_id, WORD wToLevel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3476) **call_expression** `GLSkillMan::GetInstance()`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3476) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3476) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3477) **if_statement** `if ( !pSkill )`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3477) **return_statement** `return;`
- [L3477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3477) **unary_expression** `!pSkill`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3479) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3479) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3480) **binary_expression** `learniter==m_ExpSkills.end()`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3480) **call_expression** `m_ExpSkills.end()`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3480) **if_statement** `if ( learniter==m_ExpSkills.end() )`
- [L3480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3480) **return_statement** `return;`
- [L3482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3482) **init_declarator** `&sSkill = (*learniter).second`
- [L3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3486) **init_declarator** `&sSKILL_LEARN_LVL = pSkill->m_sLEARN.sLVL_STEP[wToLevel]`
- [L3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3487) **binary_expression** `m_dwSkillPoint < sSKILL_LEARN_LVL.dwSKP`
- [L3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3487) **if_statement** `if ( m_dwSkillPoint < sSKILL_LEARN_LVL.dwSKP )`
- [L3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3487) **return_statement** `return;`
- [L3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3490) **assignment_expression** `m_dwSkillPoint -= sSKILL_LEARN_LVL.dwSKP`
- [L3495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3495) **update_expression** `++sSkill.wLevel`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3499) **binary_expression** `pSkill->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3499) **if_statement** `if ( pSkill->m_sBASIC.emROLE == SKILL::EMROLE_PASSIVE )`
- [L3501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3501) **call_expression** `INIT_DATA ( FALSE, FALSE )`


### GLCHARLOGIC::ISLEARNED_SKILL — [L3505–3520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3505-L3520)

`BOOL GLCHARLOGIC::ISLEARNED_SKILL ( SNATIVEID skill_id, WORD wLEVEL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3508) **call_expression** `GLSkillMan::GetInstance()`
- [L3508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3508) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3508) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3509) **if_statement** `if ( !pSkill )`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3509) **return_statement** `return FALSE;`
- [L3509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3509) **unary_expression** `!pSkill`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3513) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3513) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3514) **binary_expression** `learniter==m_ExpSkills.end()`
- [L3514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3514) **call_expression** `m_ExpSkills.end()`
- [L3514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3514) **if_statement** `if ( learniter==m_ExpSkills.end() )`
- [L3514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3514) **return_statement** `return FALSE;`
- [L3516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3516) **init_declarator** `&sSkill = (*learniter).second`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3517) **binary_expression** `sSkill.wLevel < wLEVEL`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3517) **if_statement** `if ( sSkill.wLevel < wLEVEL )`
- [L3517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3517) **return_statement** `return FALSE;`
- [L3519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3519) **return_statement** `return TRUE;`


### GLCHARLOGIC::ISMASTER_SKILL — [L3522–3539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3522-L3539)

`BOOL GLCHARLOGIC::ISMASTER_SKILL ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3525) **call_expression** `GLSkillMan::GetInstance()`
- [L3525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3525) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3525) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3526) **if_statement** `if ( !pSkill )`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3526) **return_statement** `return FALSE;`
- [L3526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3526) **unary_expression** `!pSkill`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3530) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3530) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3531) **binary_expression** `learniter==m_ExpSkills.end()`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3531) **call_expression** `m_ExpSkills.end()`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3531) **if_statement** `if ( learniter==m_ExpSkills.end() )`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3531) **return_statement** `return FALSE;`
- [L3533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3533) **init_declarator** `&sSkill = (*learniter).second`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3535) **binary_expression** `DWORD(sSkill.wLevel+1)>=SKILL::MAX_LEVEL`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3535) **binary_expression** `sSkill.wLevel+1`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3535) **call_expression** `DWORD(sSkill.wLevel+1)`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3535) **if_statement** `if ( DWORD(sSkill.wLevel+1)>=SKILL::MAX_LEVEL )`
- [L3535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3535) **return_statement** `return TRUE;`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3536) **binary_expression** `DWORD(sSkill.wLevel+1)>=pSkill->m_sBASIC.dwMAXLEVEL`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3536) **binary_expression** `sSkill.wLevel+1`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3536) **call_expression** `DWORD(sSkill.wLevel+1)`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3536) **if_statement** `if ( DWORD(sSkill.wLevel+1)>=pSkill->m_sBASIC.dwMAXLEVEL )`
- [L3536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3536) **return_statement** `return TRUE;`
- [L3538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3538) **return_statement** `return FALSE;`


### GLCHARLOGIC::GETLEARNED_SKILL — [L3541–3549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3541-L3549)

`SCHARSKILL* GLCHARLOGIC::GETLEARNED_SKILL ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3545) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3545) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3546) **binary_expression** `learniter==m_ExpSkills.end()`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3546) **call_expression** `m_ExpSkills.end()`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3546) **if_statement** `if ( learniter==m_ExpSkills.end() )`
- [L3546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3546) **return_statement** `return NULL;`
- [L3548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3548) **return_statement** `return &((*learniter).second);`


### GLCHARLOGIC::CHECKLEARNABLE_SKILL — [L3551–3595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3551-L3595)

`EMSKILL_LEARNCHECK GLCHARLOGIC::CHECKLEARNABLE_SKILL ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3553) **init_declarator** `wSKILL_LEVEL = 0`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3556) **call_expression** `GLSkillMan::GetInstance()`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3556) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3556) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3557) **if_statement** `if ( !pSkill )`
- [L3557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3557) **return_statement** `return EMSKILL_LEARN_UNKNOWN;`
- [L3557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3557) **unary_expression** `!pSkill`
- [L3561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3561) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3561) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3562) **binary_expression** `learniter!=m_ExpSkills.end()`
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3562) **call_expression** `m_ExpSkills.end()`
- [L3562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3562) **if_statement** `if ( learniter!=m_ExpSkills.end() )`
- [L3564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3564) **init_declarator** `&sSkill = (*learniter).second`
- [L3565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3565) **assignment_expression** `wSKILL_LEVEL = sSkill.wLevel + 1`
- [L3565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3565) **binary_expression** `sSkill.wLevel + 1`
- [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3567) **binary_expression** `wSKILL_LEVEL == SKILL::MAX_LEVEL`
- [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3567) **if_statement** `if ( wSKILL_LEVEL == SKILL::MAX_LEVEL )`
- [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3567) **return_statement** `return EMSKILL_LEARN_MAX;`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3568) **binary_expression** `wSKILL_LEVEL == pSkill->m_sBASIC.dwMAXLEVEL`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3568) **if_statement** `if ( wSKILL_LEVEL == pSkill->m_sBASIC.dwMAXLEVEL )`
- [L3568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3568) **return_statement** `return EMSKILL_LEARN_MAX;`
- [L3571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3571) **init_declarator** `&sSKILL_LEARN = pSkill->m_sLEARN`
- [L3572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3572) **init_declarator** `&sSKILL_LEARN_LVL = pSkill->m_sLEARN.sLVL_STEP[wSKILL_LEVEL]`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3576) **binary_expression** `m_emClass&sSKILL_LEARN.dwCLASS`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3576) **if_statement** `if ( !(m_emClass&sSKILL_LEARN.dwCLASS) )`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3576) **return_statement** `return EMSKILL_LEARN_NOTCLASS;`
- [L3576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3576) **unary_expression** `!(m_emClass&sSKILL_LEARN.dwCLASS)`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3578) **binary_expression** `sSKILL_LEARN.emBRIGHT!=BRIGHT_BOTH`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3578) **if_statement** `if ( sSKILL_LEARN.emBRIGHT!=BRIGHT_BOTH )`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3580) **binary_expression** `GETBRIGHT()!=sSKILL_LEARN.emBRIGHT`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3580) **call_expression** `GETBRIGHT()`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3580) **if_statement** `if ( GETBRIGHT()!=sSKILL_LEARN.emBRIGHT )`
- [L3580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3580) **return_statement** `return EMSKILL_LEARN_NOTBRIGHT;`
- [L3583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3583) **binary_expression** `m_dwSkillPoint < sSKILL_LEARN_LVL.dwSKP`
- [L3583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3583) **if_statement** `if ( m_dwSkillPoint < sSKILL_LEARN_LVL.dwSKP )`
- [L3583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3583) **return_statement** `return EMSKILL_LEARN_NOTTERM;`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3584) **binary_expression** `WORD(GETLEVEL()) < sSKILL_LEARN_LVL.dwLEVEL`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3584) **call_expression** `GETLEVEL()`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3584) **call_expression** `WORD(GETLEVEL())`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3584) **if_statement** `if ( WORD(GETLEVEL()) < sSKILL_LEARN_LVL.dwLEVEL )`
- [L3584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3584) **return_statement** `return EMSKILL_LEARN_NOTTERM;`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3585) **call_expression** `m_sSUMSTATS.CHECK_REQ ( sSKILL_LEARN_LVL.sSTATS )`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3585) **if_statement** `if ( !m_sSUMSTATS.CHECK_REQ ( sSKILL_LEARN_LVL.sSTATS ) )`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3585) **return_statement** `return EMSKILL_LEARN_NOTTERM;`
- [L3585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3585) **unary_expression** `!m_sSUMSTATS.CHECK_REQ ( sSKILL_LEARN_LVL.sSTATS )`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3589) **binary_expression** `NATIVEID_NULL()!=sSKILL_LEARN.sSKILL`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3589) **call_expression** `NATIVEID_NULL()`
- [L3589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3589) **if_statement** `if ( NATIVEID_NULL()!=sSKILL_LEARN.sSKILL )`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3591) **call_expression** `ISLEARNED_SKILL(sSKILL_LEARN.sSKILL,WORD(sSKILL_LEARN_LVL.dwSKILL_LVL))`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3591) **call_expression** `WORD(sSKILL_LEARN_LVL.dwSKILL_LVL)`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3591) **if_statement** `if ( !ISLEARNED_SKILL(sSKILL_LEARN.sSKILL,WORD(sSKILL_LEARN_LVL.dwSKILL_LVL)) )`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3591) **return_statement** `return EMSKILL_LEARN_NOTTERM;`
- [L3591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3591) **unary_expression** `!ISLEARNED_SKILL(sSKILL_LEARN.sSKILL,WORD(sSKILL_LEARN_LVL.dwSKILL_LVL))`
- [L3594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3594) **return_statement** `return EMSKILL_LEARN_OK;`


### GLCHARLOGIC::SETACTIVESKILL — [L3597–3600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3597-L3600)

`void GLCHARLOGIC::SETACTIVESKILL ( SNATIVEID skill_id )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3599) **assignment_expression** `m_idACTIVESKILL = skill_id`


### GLCHARLOGIC::CHECHSKILL — [L3602–3725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3602-L3725)

`EMSKILLCHECK GLCHARLOGIC::CHECHSKILL ( SNATIVEID skill_id, WORD wStrikeNum, bool bNotLearn )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3606) **binary_expression** `m_bProhibitSkill \|\| m_bCaptureTheFlagHoldFlag`
- [L3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3606) **if_statement** `if ( m_bProhibitSkill \|\| m_bCaptureTheFlagHoldFlag )`
- [L3606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3606) **return_statement** `return EMSKILL_PROHIBIT;`
- [L3611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3611) **if_statement** `if ( bNotLearn )`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3613) **binary_expression** `skill_id != m_sDefenseSkill.m_dwSkillID`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3613) **if_statement** `if ( skill_id != m_sDefenseSkill.m_dwSkillID )`
- [L3613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3613) **return_statement** `return EMSKILL_NOTLEARN;`
- [L3614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3614) **assignment_expression** `sSkill.sNativeID = skill_id`
- [L3615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3615) **assignment_expression** `sSkill.wLevel = m_sDefenseSkill.m_wLevel`
- [L3619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3619) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3619) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3620) **binary_expression** `learniter==m_ExpSkills.end()`
- [L3620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3620) **call_expression** `m_ExpSkills.end()`
- [L3620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3620) **if_statement** `if ( learniter==m_ExpSkills.end() )`
- [L3620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3620) **return_statement** `return EMSKILL_NOTLEARN;`
- [L3621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3621) **assignment_expression** `sSkill = (*learniter).second`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3625) **call_expression** `m_SKILLDELAY.find ( skill_id.dwID )`
- [L3625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3625) **init_declarator** `delayiter = m_SKILLDELAY.find ( skill_id.dwID )`
- [L3626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3626) **binary_expression** `delayiter!=m_SKILLDELAY.end()`
- [L3626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3626) **call_expression** `m_SKILLDELAY.end()`
- [L3626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3626) **if_statement** `if ( delayiter!=m_SKILLDELAY.end() )`
- [L3626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3626) **return_statement** `return EMSKILL_DELAYTIME;`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3630) **call_expression** `GLSkillMan::GetInstance()`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3630) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id )`
- [L3630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3630) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id )`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3631) **if_statement** `if ( !pSkill )`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3631) **return_statement** `return EMSKILL_UNKNOWN;`
- [L3631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3631) **unary_expression** `!pSkill`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3632) **init_declarator** `&sSKILL_DATA = pSkill->m_sAPPLY.sDATA_LVL[sSkill.wLevel]`
- [L3636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3636) **binary_expression** `pSkill->m_sBASIC.emROLE!=SKILL::EMROLE_NORMAL`
- [L3636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3636) **if_statement** `if ( pSkill->m_sBASIC.emROLE!=SKILL::EMROLE_NORMAL )`
- [L3636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3636) **return_statement** `return EMSKILL_UNKNOWN;`
- [L3638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3638) **call_expression** `GetCurRHand()`
- [L3638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3638) **init_declarator** `emRHand = GetCurRHand()`
- [L3639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3639) **call_expression** `GetCurLHand()`
- [L3639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3639) **init_declarator** `emLHand = GetCurLHand()`
- [L3643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3643) **init_declarator** `emSKILL_LITEM = pSkill->m_sBASIC.emUSE_LITEM`
- [L3644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3644) **init_declarator** `emSKILL_RITEM = pSkill->m_sBASIC.emUSE_RITEM`
- [L3645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3645) **binary_expression** `emSKILL_LITEM!=SKILLATT_NOCARE`
- [L3645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3645) **if_statement** `if ( emSKILL_LITEM!=SKILLATT_NOCARE )`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3647) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3647) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3648) **if_statement** `if ( !pItem )`
- [L3648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3648) **return_statement** `return EMSKILL_NOTITEM;`
- [L3648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3648) **unary_expression** `!pItem`
- [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3650) **call_expression** `CHECHSKILL_ITEM(emSKILL_LITEM,pItem->sSuitOp.emAttack)`
- [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3650) **if_statement** `if ( !CHECHSKILL_ITEM(emSKILL_LITEM,pItem->sSuitOp.emAttack) )`
- [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3650) **return_statement** `return EMSKILL_NOTITEM;`
- [L3650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3650) **unary_expression** `!CHECHSKILL_ITEM(emSKILL_LITEM,pItem->sSuitOp.emAttack)`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3653) **binary_expression** `emSKILL_RITEM!=SKILLATT_NOCARE`
- [L3653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3653) **if_statement** `if ( emSKILL_RITEM!=SKILLATT_NOCARE )`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3655) **call_expression** `GET_SLOT_ITEMDATA(emRHand)`
- [L3655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3655) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emRHand)`
- [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3656) **if_statement** `if ( !pItem )`
- [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3656) **return_statement** `return EMSKILL_NOTITEM;`
- [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3656) **unary_expression** `!pItem`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3658) **call_expression** `CHECHSKILL_ITEM(emSKILL_RITEM,pItem->sSuitOp.emAttack)`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3658) **if_statement** `if ( !CHECHSKILL_ITEM(emSKILL_RITEM,pItem->sSuitOp.emAttack) )`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3658) **return_statement** `return EMSKILL_NOTITEM;`
- [L3658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3658) **unary_expression** `!CHECHSKILL_ITEM(emSKILL_RITEM,pItem->sSuitOp.emAttack)`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3664) **binary_expression** `sSKILL_DATA.wUSE_ARROWNUM!=0`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3664) **if_statement** `if ( sSKILL_DATA.wUSE_ARROWNUM!=0 )`
- [L3666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3666) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3666) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3667) **if_statement** `if ( !pItem )`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3667) **return_statement** `return EMSKILL_NOTARROW;`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3667) **unary_expression** `!pItem`
- [L3669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3669) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_ARROW`
- [L3669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3669) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_ARROW )`
- [L3669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3669) **return_statement** `return EMSKILL_NOTARROW;`
- [L3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3677) **binary_expression** `sSKILL_DATA.wUSE_CHARMNUM!=0`
- [L3677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3677) **if_statement** `if ( sSKILL_DATA.wUSE_CHARMNUM!=0 )`
- [L3679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3679) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3679) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3680) **if_statement** `if ( !pItem )`
- [L3680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3680) **return_statement** `return EMSKILL_NOTCHARM;`
- [L3680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3680) **unary_expression** `!pItem`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3682) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_CHARM`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3682) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_CHARM )`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3682) **return_statement** `return EMSKILL_NOTCHARM;`
- [L3688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3688) **binary_expression** `sSKILL_DATA.wUSE_BULLETNUM!=0`
- [L3688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3688) **if_statement** `if ( sSKILL_DATA.wUSE_BULLETNUM!=0 )`
- [L3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3690) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3690) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3691) **if_statement** `if ( !pItem )`
- [L3691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3691) **return_statement** `return EMSKILL_NOTBULLET;`
- [L3691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3691) **unary_expression** `!pItem`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3693) **binary_expression** `pItem->sBasicOp.emItemType != ITEM_BULLET`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3693) **if_statement** `if ( pItem->sBasicOp.emItemType != ITEM_BULLET )`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3693) **return_statement** `return EMSKILL_NOTBULLET;`
- [L3697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3697) **binary_expression** `m_sHP.wNow <= sSKILL_DATA.wUSE_HP*wStrikeNum`
- [L3697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3697) **binary_expression** `sSKILL_DATA.wUSE_HP*wStrikeNum`
- [L3697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3697) **if_statement** `if ( m_sHP.wNow <= sSKILL_DATA.wUSE_HP*wStrikeNum )`
- [L3697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3697) **return_statement** `return EMSKILL_NOTHP;`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3698) **binary_expression** `m_sMP.wNow < sSKILL_DATA.wUSE_MP*wStrikeNum`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3698) **binary_expression** `sSKILL_DATA.wUSE_MP*wStrikeNum`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3698) **if_statement** `if ( m_sMP.wNow < sSKILL_DATA.wUSE_MP*wStrikeNum )`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3698) **return_statement** `return EMSKILL_NOTMP;`
- [L3708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3708) **call_expression** `GET_SLOT_ITEMDATA ( emRHand )`
- [L3708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3708) **init_declarator** `* pRHAND = GET_SLOT_ITEMDATA ( emRHand )`
- [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3709) **call_expression** `GET_SLOT_ITEMDATA ( emLHand )`
- [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3709) **init_declarator** `* pLHAND = GET_SLOT_ITEMDATA ( emLHand )`
- [L3711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3711) **init_declarator** `wDisSP = sSKILL_DATA.wUSE_SP`
- [L3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3712) **assignment_expression** `wDisSP += pRHAND->sSuitOp.wReqSP`
- [L3712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3712) **if_statement** `if ( pRHAND )`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3713) **assignment_expression** `wDisSP += pLHAND->sSuitOp.wReqSP`
- [L3713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3713) **if_statement** `if ( pLHAND )`
- [L3715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3715) **binary_expression** `m_sSP.wNow < wDisSP*wStrikeNum`
- [L3715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3715) **binary_expression** `wDisSP*wStrikeNum`
- [L3715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3715) **if_statement** `if ( m_sSP.wNow < wDisSP*wStrikeNum )`
- [L3715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3715) **return_statement** `return EMSKILL_NOTSP;`
- [L3718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3718) **binary_expression** `m_sCombatPoint.wNow < sSKILL_DATA.wUSE_CP*wStrikeNum`
- [L3718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3718) **binary_expression** `sSKILL_DATA.wUSE_CP*wStrikeNum`
- [L3718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3718) **if_statement** `if ( m_sCombatPoint.wNow < sSKILL_DATA.wUSE_CP*wStrikeNum )`
- [L3718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3718) **return_statement** `return EMSKILL_NOTCP;`
- [L3724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3724) **return_statement** `return EMSKILL_OK;`


### GLCHARLOGIC::ACCOUNTSKILL — [L3727–3813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3727-L3813)

`void GLCHARLOGIC::ACCOUNTSKILL ( SNATIVEID skill_id, WORD wStrikeNum, bool bServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3733) **call_expression** `IsDefenseSkill()`
- [L3733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3733) **if_statement** `if ( IsDefenseSkill() )`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3735) **binary_expression** `skill_id != m_sDefenseSkill.m_dwSkillID`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3735) **if_statement** `if ( skill_id != m_sDefenseSkill.m_dwSkillID )`
- [L3735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3735) **return_statement** `return;`
- [L3736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3736) **assignment_expression** `sSkill.sNativeID = skill_id`
- [L3737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3737) **assignment_expression** `sSkill.wLevel = m_sDefenseSkill.m_wLevel`
- [L3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3741) **call_expression** `m_ExpSkills.find ( skill_id.dwID )`
- [L3741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3741) **init_declarator** `learniter = m_ExpSkills.find ( skill_id.dwID )`
- [L3742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3742) **binary_expression** `learniter==m_ExpSkills.end()`
- [L3742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3742) **call_expression** `m_ExpSkills.end()`
- [L3742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3742) **if_statement** `if( learniter==m_ExpSkills.end() )`
- [L3742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3742) **return_statement** `return;`
- [L3743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3743) **assignment_expression** `sSkill = (*learniter).second`
- [L3747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3747) **call_expression** `GLSkillMan::GetInstance()`
- [L3747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3747) **call_expression** `GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3747) **init_declarator** `pSkill = GLSkillMan::GetInstance().GetData ( skill_id.wMainID, skill_id.wSubID )`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3748) **if_statement** `if ( !pSkill )`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3748) **return_statement** `return;`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3748) **unary_expression** `!pSkill`
- [L3749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3749) **init_declarator** `&sSKILL_DATA = pSkill->m_sAPPLY.sDATA_LVL[sSkill.wLevel]`
- [L3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3753) **call_expression** `GETLEVEL()`
- [L3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3753) **call_expression** `GLOGICEX::SKILLDELAY(pSkill->m_sBASIC.dwGRADE,sSkill.wLevel,GETLEVEL(),sSKILL_DATA.fDELAYTIME)`
- [L3753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3753) **init_declarator** `fDelayTime = GLOGICEX::SKILLDELAY(pSkill->m_sBASIC.dwGRADE,sSkill.wLevel,GETLEVEL(),sSKILL_DATA.fDELAYTIME)`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3756) **assignment_expression** `fDelayTime = fDelayTime * m_fSTATE_DELAY`
- [L3756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3756) **binary_expression** `fDelayTime * m_fSTATE_DELAY`
- [L3759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3759) **call_expression** `APPLY_MSGDELAY ( fDelayTime )`
- [L3759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3759) **if_statement** `if ( bServer )`
- [L3761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3761) **call_expression** `m_SKILLDELAY.insert ( std::make_pair(skill_id.dwID,fDelayTime) )`
- [L3761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3761) **call_expression** `std::make_pair(skill_id.dwID,fDelayTime)`
- [L3763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3763) **call_expression** `GetCurLHand()`
- [L3763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3763) **init_declarator** `emLHand = GetCurLHand()`
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3766) **binary_expression** `sSKILL_DATA.wUSE_ARROWNUM!= 0`
- [L3766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3766) **if_statement** `if ( sSKILL_DATA.wUSE_ARROWNUM!= 0 )`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3768) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3768) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3769) **if_statement** `if ( pItem )`
- [L3773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3773) **init_declarator** `&wTurnNum = m_PutOnItems[emLHand].wTurnNum`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3774) **assignment_expression** `wTurnNum -= sSKILL_DATA.wUSE_ARROWNUM`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3774) **binary_expression** `wTurnNum >= sSKILL_DATA.wUSE_ARROWNUM`
- [L3774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3774) **if_statement** `if ( wTurnNum >= sSKILL_DATA.wUSE_ARROWNUM )`
- [L3775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3775) **assignment_expression** `wTurnNum = 0`
- [L3780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3780) **binary_expression** `sSKILL_DATA.wUSE_CHARMNUM!= 0`
- [L3780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3780) **if_statement** `if ( sSKILL_DATA.wUSE_CHARMNUM!= 0 )`
- [L3782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3782) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3782) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3783) **if_statement** `if ( pItem )`
- [L3787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3787) **init_declarator** `&wTurnNum = m_PutOnItems[emLHand].wTurnNum`
- [L3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3788) **assignment_expression** `wTurnNum -= sSKILL_DATA.wUSE_CHARMNUM`
- [L3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3788) **binary_expression** `wTurnNum >= sSKILL_DATA.wUSE_CHARMNUM`
- [L3788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3788) **if_statement** `if ( wTurnNum >= sSKILL_DATA.wUSE_CHARMNUM )`
- [L3789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3789) **assignment_expression** `wTurnNum = 0`
- [L3794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3794) **binary_expression** `sSKILL_DATA.wUSE_BULLETNUM!= 0`
- [L3794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3794) **if_statement** `if ( sSKILL_DATA.wUSE_BULLETNUM!= 0 )`
- [L3796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3796) **call_expression** `GET_SLOT_ITEMDATA(emLHand)`
- [L3796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3796) **init_declarator** `* pItem = GET_SLOT_ITEMDATA(emLHand)`
- [L3797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3797) **if_statement** `if ( pItem )`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3799) **init_declarator** `&wTurnNum = m_PutOnItems[emLHand].wTurnNum`
- [L3800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3800) **assignment_expression** `wTurnNum -= sSKILL_DATA.wUSE_BULLETNUM`
- [L3800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogixExPC.cpp#L3800) **binary_expression** `wTurnNum >= sSKILL_DATA.wUSE_BULLETNUM`
