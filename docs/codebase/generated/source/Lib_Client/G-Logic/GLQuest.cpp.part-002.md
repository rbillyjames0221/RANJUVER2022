# RanSource/Lib_Client/G-Logic/GLQuest.cpp — part 2

[Back to file index](GLQuest.cpp.md)

- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1085) **binary_expression** `SFile >> dwData`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1085) **cast_expression** `(EMQUEST_AREA) dwData`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1087) **call_expression** `m_sSTARTOPT.LOAD ( SFile )`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1089) **binary_expression** `SFile >> m_dwBeginPartyMemNum`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1090) **binary_expression** `SFile >> m_dwBeginMoney`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1091) **binary_expression** `SFile >> m_dwLimitTime`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1092) **binary_expression** `SFile >> m_bNonDie`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1093) **binary_expression** `SFile >> m_dwLimitPartyMemNum`
- [L1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1095) **binary_expression** `SFile >> dwSize`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1096) **binary_expression** `i<dwSize`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1096) **for_statement** `for ( DWORD i=0; i<dwSize; ++i )`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1096) **init_declarator** `i=0`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1096) **update_expression** `++i`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1099) **call_expression** `sSTEP.LOAD ( SFile )`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1100) **call_expression** `m_vecProgStep.push_back ( sSTEP )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1103) **binary_expression** `SFile >> m_dwGiftMONEY`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1104) **call_expression** `SFile.ReadBuffer( &m_llGiftEXP, sizeof( m_llGiftEXP ))`
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1104) **sizeof_expression** `sizeof( m_llGiftEXP )`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1105) **binary_expression** `SFile >> m_dwGiftSKILLPOINT`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1106) **binary_expression** `SFile >> m_dwGiftSTATSPOINT`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1107) **binary_expression** `SFile >> m_dwGiftLIFEPOINT`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1108) **binary_expression** `SFile >> m_dwGiftDisPK`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1109) **binary_expression** `SFile >> m_dwGiftELEMENT`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1110) **binary_expression** `SFile >> m_dwGiftQUEST`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1113) **binary_expression** `SFile >> vecGiftITEM`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1114) **call_expression** `m_vecGiftITEM.clear()`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1115) **call_expression** `m_vecGiftITEM.reserve ( vecGiftITEM.size() )`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1115) **call_expression** `vecGiftITEM.size()`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1116) **call_expression** `vecGiftITEM.begin()`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1116) **init_declarator** `iter = vecGiftITEM.begin()`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1117) **call_expression** `vecGiftITEM.end()`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1117) **init_declarator** `iter_end = vecGiftITEM.end()`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1118) **binary_expression** `iter!=iter_end`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1118) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1118) **update_expression** `++iter`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1121) **call_expression** `sCUSTOM.Assign ( (*iter) )`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1122) **call_expression** `m_vecGiftITEM.push_back ( sCUSTOM )`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1127) **binary_expression** `SFile >> m_vecGiftSKILL`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1129) **binary_expression** `SFile >> m_ProgressEvent.bUseProgressEvent`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1131) **if_statement** `if( m_ProgressEvent.bUseProgressEvent )`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1133) **binary_expression** `SFile >> m_ProgressEvent.dwStartProgress`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1134) **binary_expression** `SFile >> m_ProgressEvent.dwEndProgress`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1135) **binary_expression** `SFile >> m_ProgressEvent.dwFailProgress`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1136) **binary_expression** `SFile >> m_ProgressEvent.dwfailType`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1137) **binary_expression** `SFile >> m_ProgressEvent.startMap.nidMAP.dwID`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1138) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosX`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1139) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosY`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1140) **binary_expression** `SFile >> m_ProgressEvent.startMap.dwGateID`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1141) **binary_expression** `SFile >> m_ProgressEvent.endMap.nidMAP.dwID`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1142) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosX`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1143) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosY`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1144) **binary_expression** `SFile >> m_ProgressEvent.endMap.dwGateID`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1145) **binary_expression** `SFile >> m_ProgressEvent.failMap.nidMAP.dwID`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1146) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosX`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1147) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosY`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1148) **binary_expression** `SFile >> m_ProgressEvent.failMap.dwGateID`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1151) **return_statement** `return true;`


### GLQUEST::LOAD_0200 — [L1154–1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1154-L1232)

`bool GLQUEST::LOAD_0200 ( basestream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1159) **init_declarator** `dwSize(0)`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1161) **binary_expression** `SFile >> m_dwEDITVER`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1162) **binary_expression** `SFile >> m_strTITLE`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1163) **binary_expression** `SFile >> m_strCOMMENT`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1164) **binary_expression** `SFile >> m_dwFlags`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1166) **call_expression** `m_sSTARTOPT.LOAD ( SFile )`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1168) **binary_expression** `SFile >> m_dwBeginPartyMemNum`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1169) **binary_expression** `SFile >> m_dwBeginMoney`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1170) **binary_expression** `SFile >> m_dwLimitTime`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1171) **binary_expression** `SFile >> m_bNonDie`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1172) **binary_expression** `SFile >> m_dwLimitPartyMemNum`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1174) **binary_expression** `SFile >> dwSize`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1175) **binary_expression** `i<dwSize`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1175) **for_statement** `for ( DWORD i=0; i<dwSize; ++i )`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1175) **init_declarator** `i=0`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1175) **update_expression** `++i`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1178) **call_expression** `sSTEP.LOAD ( SFile )`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1179) **call_expression** `m_vecProgStep.push_back ( sSTEP )`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1182) **binary_expression** `SFile >> m_dwGiftMONEY`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1183) **call_expression** `SFile.ReadBuffer( &m_llGiftEXP, sizeof( m_llGiftEXP ))`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1183) **sizeof_expression** `sizeof( m_llGiftEXP )`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1184) **binary_expression** `SFile >> m_dwGiftSKILLPOINT`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1185) **binary_expression** `SFile >> m_dwGiftSTATSPOINT`
- [L1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1186) **binary_expression** `SFile >> m_dwGiftLIFEPOINT`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1187) **binary_expression** `SFile >> m_dwGiftDisPK`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1188) **binary_expression** `SFile >> m_dwGiftELEMENT`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1189) **binary_expression** `SFile >> m_dwGiftQUEST`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1192) **binary_expression** `SFile >> vecGiftITEM`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1193) **call_expression** `m_vecGiftITEM.clear()`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1194) **call_expression** `m_vecGiftITEM.reserve ( vecGiftITEM.size() )`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1194) **call_expression** `vecGiftITEM.size()`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1196) **call_expression** `vecGiftITEM.begin()`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1196) **init_declarator** `iter = vecGiftITEM.begin()`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1197) **call_expression** `vecGiftITEM.end()`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1197) **init_declarator** `iter_end = vecGiftITEM.end()`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1198) **binary_expression** `iter!=iter_end`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1198) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1198) **update_expression** `++iter`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1201) **call_expression** `sCUSTOM.Assign ( (*iter) )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1202) **call_expression** `m_vecGiftITEM.push_back ( sCUSTOM )`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1207) **binary_expression** `SFile >> m_vecGiftSKILL`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1209) **binary_expression** `SFile >> m_ProgressEvent.bUseProgressEvent`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1211) **if_statement** `if( m_ProgressEvent.bUseProgressEvent )`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1213) **binary_expression** `SFile >> m_ProgressEvent.dwStartProgress`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1214) **binary_expression** `SFile >> m_ProgressEvent.dwEndProgress`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1215) **binary_expression** `SFile >> m_ProgressEvent.dwFailProgress`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1216) **binary_expression** `SFile >> m_ProgressEvent.dwfailType`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1217) **binary_expression** `SFile >> m_ProgressEvent.startMap.nidMAP.dwID`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1218) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosX`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1219) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosY`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1220) **binary_expression** `SFile >> m_ProgressEvent.startMap.dwGateID`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1221) **binary_expression** `SFile >> m_ProgressEvent.endMap.nidMAP.dwID`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1222) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosX`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1223) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosY`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1224) **binary_expression** `SFile >> m_ProgressEvent.endMap.dwGateID`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1225) **binary_expression** `SFile >> m_ProgressEvent.failMap.nidMAP.dwID`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1226) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosX`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1227) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosY`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1228) **binary_expression** `SFile >> m_ProgressEvent.failMap.dwGateID`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1231) **return_statement** `return true;`


### GLQUEST::LOAD_0201 — [L1234–1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1234-L1314)

`bool GLQUEST::LOAD_0201 ( basestream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1239) **init_declarator** `dwSize(0)`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1240) **init_declarator** `dwData(0)`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1242) **binary_expression** `SFile >> m_dwEDITVER`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1243) **binary_expression** `SFile >> m_strTITLE`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1244) **binary_expression** `SFile >> m_strCOMMENT`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1245) **binary_expression** `SFile >> m_dwFlags`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1246) **assignment_expression** `m_emQuestArea = (EMQUEST_AREA) dwData`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1246) **binary_expression** `SFile >> dwData`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1246) **cast_expression** `(EMQUEST_AREA) dwData`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1248) **call_expression** `m_sSTARTOPT.LOAD ( SFile )`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1250) **binary_expression** `SFile >> m_dwBeginPartyMemNum`
- [L1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1251) **binary_expression** `SFile >> m_dwBeginMoney`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1252) **binary_expression** `SFile >> m_dwLimitTime`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1253) **binary_expression** `SFile >> m_bNonDie`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1254) **binary_expression** `SFile >> m_dwLimitPartyMemNum`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1256) **binary_expression** `SFile >> dwSize`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1257) **binary_expression** `i<dwSize`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1257) **for_statement** `for ( DWORD i=0; i<dwSize; ++i )`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1257) **init_declarator** `i=0`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1257) **update_expression** `++i`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1260) **call_expression** `sSTEP.LOAD ( SFile )`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1261) **call_expression** `m_vecProgStep.push_back ( sSTEP )`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1264) **binary_expression** `SFile >> m_dwGiftMONEY`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1265) **call_expression** `SFile.ReadBuffer( &m_llGiftEXP, sizeof( m_llGiftEXP ))`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1265) **sizeof_expression** `sizeof( m_llGiftEXP )`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1266) **binary_expression** `SFile >> m_dwGiftSKILLPOINT`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1267) **binary_expression** `SFile >> m_dwGiftSTATSPOINT`
- [L1268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1268) **binary_expression** `SFile >> m_dwGiftLIFEPOINT`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1269) **binary_expression** `SFile >> m_dwGiftDisPK`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1270) **binary_expression** `SFile >> m_dwGiftELEMENT`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1271) **binary_expression** `SFile >> m_dwGiftQUEST`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1274) **binary_expression** `SFile >> vecGiftITEM`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1275) **call_expression** `m_vecGiftITEM.clear()`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1276) **call_expression** `m_vecGiftITEM.reserve ( vecGiftITEM.size() )`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1276) **call_expression** `vecGiftITEM.size()`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1278) **call_expression** `vecGiftITEM.begin()`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1278) **init_declarator** `iter = vecGiftITEM.begin()`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1279) **call_expression** `vecGiftITEM.end()`
- [L1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1279) **init_declarator** `iter_end = vecGiftITEM.end()`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1280) **binary_expression** `iter!=iter_end`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1280) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1280) **update_expression** `++iter`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1283) **call_expression** `sCUSTOM.Assign ( (*iter) )`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1284) **call_expression** `m_vecGiftITEM.push_back ( sCUSTOM )`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1289) **binary_expression** `SFile >> m_vecGiftSKILL`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1291) **binary_expression** `SFile >> m_ProgressEvent.bUseProgressEvent`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1293) **if_statement** `if( m_ProgressEvent.bUseProgressEvent )`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1295) **binary_expression** `SFile >> m_ProgressEvent.dwStartProgress`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1296) **binary_expression** `SFile >> m_ProgressEvent.dwEndProgress`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1297) **binary_expression** `SFile >> m_ProgressEvent.dwFailProgress`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1298) **binary_expression** `SFile >> m_ProgressEvent.dwfailType`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1299) **binary_expression** `SFile >> m_ProgressEvent.startMap.nidMAP.dwID`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1300) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosX`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1301) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosY`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1302) **binary_expression** `SFile >> m_ProgressEvent.startMap.dwGateID`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1303) **binary_expression** `SFile >> m_ProgressEvent.endMap.nidMAP.dwID`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1304) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosX`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1305) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosY`
- [L1306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1306) **binary_expression** `SFile >> m_ProgressEvent.endMap.dwGateID`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1307) **binary_expression** `SFile >> m_ProgressEvent.failMap.nidMAP.dwID`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1308) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosX`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1309) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosY`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1310) **binary_expression** `SFile >> m_ProgressEvent.failMap.dwGateID`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1313) **return_statement** `return true;`


### GLQUEST::LOAD_0202 — [L1317–1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1317-L1378)

`bool GLQUEST::LOAD_0202 ( basestream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1319) **init_declarator** `dwSize(0)`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1320) **init_declarator** `dwData(0)`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1322) **binary_expression** `SFile >> m_dwEDITVER`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1323) **binary_expression** `SFile >> m_strTITLE`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1324) **binary_expression** `SFile >> m_strCOMMENT`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1325) **binary_expression** `SFile >> m_dwFlags`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1326) **assignment_expression** `m_emQuestArea = (EMQUEST_AREA) dwData`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1326) **binary_expression** `SFile >> dwData`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1326) **cast_expression** `(EMQUEST_AREA) dwData`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1328) **call_expression** `m_sSTARTOPT.LOAD ( SFile )`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1330) **binary_expression** `SFile >> m_dwBeginPartyMemNum`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1331) **binary_expression** `SFile >> m_dwBeginMoney`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1332) **binary_expression** `SFile >> m_dwLimitTime`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1333) **binary_expression** `SFile >> m_bNonDie`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1334) **binary_expression** `SFile >> m_dwLimitPartyMemNum`
- [L1336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1336) **binary_expression** `SFile >> dwSize`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1337) **binary_expression** `i<dwSize`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1337) **for_statement** `for ( DWORD i=0; i<dwSize; ++i )`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1337) **init_declarator** `i=0`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1337) **update_expression** `++i`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1340) **call_expression** `sSTEP.LOAD ( SFile )`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1341) **call_expression** `m_vecProgStep.push_back ( sSTEP )`
- [L1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1344) **binary_expression** `SFile >> m_dwGiftMONEY`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1345) **call_expression** `SFile.ReadBuffer( &m_llGiftEXP, sizeof( m_llGiftEXP ))`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1345) **sizeof_expression** `sizeof( m_llGiftEXP )`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1346) **binary_expression** `SFile >> m_dwGiftSKILLPOINT`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1347) **binary_expression** `SFile >> m_dwGiftSTATSPOINT`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1348) **binary_expression** `SFile >> m_dwGiftLIFEPOINT`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1349) **binary_expression** `SFile >> m_dwGiftDisPK`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1350) **binary_expression** `SFile >> m_dwGiftELEMENT`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1351) **binary_expression** `SFile >> m_dwGiftQUEST`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1352) **binary_expression** `SFile >> m_vecGiftITEM`
- [L1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1353) **binary_expression** `SFile >> m_vecGiftSKILL`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1355) **binary_expression** `SFile >> m_ProgressEvent.bUseProgressEvent`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1357) **if_statement** `if( m_ProgressEvent.bUseProgressEvent )`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1359) **binary_expression** `SFile >> m_ProgressEvent.dwStartProgress`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1360) **binary_expression** `SFile >> m_ProgressEvent.dwEndProgress`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1361) **binary_expression** `SFile >> m_ProgressEvent.dwFailProgress`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1362) **binary_expression** `SFile >> m_ProgressEvent.dwfailType`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1363) **binary_expression** `SFile >> m_ProgressEvent.startMap.nidMAP.dwID`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1364) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosX`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1365) **binary_expression** `SFile >> m_ProgressEvent.startMap.wPosY`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1366) **binary_expression** `SFile >> m_ProgressEvent.startMap.dwGateID`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1367) **binary_expression** `SFile >> m_ProgressEvent.endMap.nidMAP.dwID`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1368) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosX`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1369) **binary_expression** `SFile >> m_ProgressEvent.endMap.wPosY`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1370) **binary_expression** `SFile >> m_ProgressEvent.endMap.dwGateID`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1371) **binary_expression** `SFile >> m_ProgressEvent.failMap.nidMAP.dwID`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1372) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosX`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1373) **binary_expression** `SFile >> m_ProgressEvent.failMap.wPosY`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1374) **binary_expression** `SFile >> m_ProgressEvent.failMap.dwGateID`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1377) **return_statement** `return true;`


### GLQUEST::LOAD — [L1381–1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1381-L1433)

`bool GLQUEST::LOAD ( const char *szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1383) **binary_expression** `std::string(GLQuestMan::GetInstance().GetPath()) + szFile`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1383) **call_expression** `GLQuestMan::GetInstance()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1383) **call_expression** `GLQuestMan::GetInstance().GetPath()`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1383) **call_expression** `std::string(GLQuestMan::GetInstance().GetPath())`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1383) **init_declarator** `strLIST_FILE = std::string(GLQuestMan::GetInstance().GetPath()) + szFile`
- [L1385–1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1385-L1390) **call_expression** `GLOGIC::openfile_basestream(GLOGIC::bGLOGIC_ZIPFILE, GLOGIC::strQUEST_ZIPFILE.c_str(), strLIST_FILE.c_str(), szFile, EMBYTECRYPT_OLD, GLOGIC::bGLOGIC_PACKFILE )`
- [L1385–1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1385-L1390) **init_declarator** `pBStream( GLOGIC::openfile_basestream(GLOGIC::bGLOGIC_ZIPFILE, GLOGIC::strQUEST_ZIPFILE.c_str(), strLIST_FILE.c_str(), szFile, EMBYTECRYPT_OLD, GLOGIC::bGLOGIC_PACKFILE ) )`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1386) **call_expression** `GLOGIC::strQUEST_ZIPFILE.c_str()`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1387) **call_expression** `strLIST_FILE.c_str()`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1392) **call_expression** `pBStream.get()`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1392) **if_statement** `if ( !pBStream.get() )`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1392) **unary_expression** `!pBStream.get()`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1394) **binary_expression** `strlen( szFile ) > 0`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1394) **call_expression** `strlen( szFile )`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1394) **if_statement** `if ( strlen( szFile ) > 0 )`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1395) **call_expression** `CDebugSet::ErrorFile( "<string>", szFile )`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1397) **return_statement** `return false;`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1400) **init_declarator** `&SFile = *pBStream`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1402) **init_declarator** `dwVer(0)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1403) **binary_expression** `SFile >> dwVer`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1405) **switch_statement** `switch ( dwVer )`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1407) **break_statement** `break;`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1407) **call_expression** `LOAD_0001(SFile)`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1407) **case_statement** `case 0x0001`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1408) **break_statement** `break;`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1408) **call_expression** `LOAD_0002(SFile)`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1408) **case_statement** `case 0x0002`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1409) **break_statement** `break;`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1409) **call_expression** `LOAD_0003(SFile)`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1409) **case_statement** `case 0x0003`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1410) **break_statement** `break;`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1410) **call_expression** `LOAD_0004(SFile)`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1410) **case_statement** `case 0x0004`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1411) **break_statement** `break;`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1411) **call_expression** `LOAD_0005(SFile)`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1411) **case_statement** `case 0x0005`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1412) **break_statement** `break;`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1412) **call_expression** `LOAD_0006(SFile)`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1412) **case_statement** `case 0x0006`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1413) **break_statement** `break;`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1413) **call_expression** `LOAD_0007(SFile)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1413) **case_statement** `case 0x0007`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1414) **break_statement** `break;`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1414) **call_expression** `LOAD_0008(SFile)`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1414) **case_statement** `case 0x0008`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1415) **break_statement** `break;`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1415) **call_expression** `LOAD_0009(SFile)`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1415) **case_statement** `case 0x0009`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1416) **break_statement** `break;`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1416) **call_expression** `LOAD_0010(SFile)`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1416) **case_statement** `case 0x0010`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1417) **break_statement** `break;`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1417) **call_expression** `LOAD_0011(SFile)`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1417) **case_statement** `case 0x0011`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1418) **break_statement** `break;`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1418) **call_expression** `LOAD_0012(SFile)`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1418) **case_statement** `case 0x0012`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1419) **break_statement** `break;`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1419) **call_expression** `LOAD_0013(SFile)`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1419) **case_statement** `case 0x0013`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1420) **break_statement** `break;`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1420) **call_expression** `LOAD_0014(SFile)`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1420) **case_statement** `case 0x0014`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1421) **break_statement** `break;`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1421) **call_expression** `LOAD_0015(SFile)`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1421) **case_statement** `case 0x0015`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1422) **break_statement** `break;`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1422) **call_expression** `LOAD_0016(SFile)`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1422) **case_statement** `case 0x0016`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1423) **break_statement** `break;`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1423) **call_expression** `LOAD_0200(SFile)`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1423) **case_statement** `case 0x0200`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1424) **break_statement** `break;`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1424) **call_expression** `LOAD_0201(SFile)`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1424) **case_statement** `case 0x0201`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1425) **break_statement** `break;`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1425) **call_expression** `LOAD_0202(SFile)`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1425) **case_statement** `case VERSION`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1427) **case_statement** `default`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1428) **call_expression** `CDebugSet::ErrorVersion( "<string>", dwVer )`
- [L1429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1429) **return_statement** `return false;`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1432) **return_statement** `return true;`


### GLQUEST::LoadCsv — [L1435–1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1435-L1440)

`void GLQUEST::LoadCsv( CStringArray &StrArray, CStringArray &StrArrayProgress )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1437) **call_expression** `LoadCsvInfoDate( StrArray )`
- [L1438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1438) **call_expression** `LoadCsvBaseData( StrArray )`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1439) **call_expression** `LoadCsvProgress( StrArrayProgress )`


### GLQUEST::LoadCsvInfoDate — [L1442–1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1442-L1445)

`void GLQUEST::LoadCsvInfoDate( CStringArray &StrArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1444) **return_statement** `return;`


### GLQUEST::LoadCsvBaseData — [L1447–1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1447-L1544)

`void GLQUEST::LoadCsvBaseData( CStringArray &StrArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1449) **assignment_expression** `m_dwBeginMoney = (DWORD) atoi( StrArray[2] )`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1449) **call_expression** `atoi( StrArray[2] )`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1449) **cast_expression** `(DWORD) atoi( StrArray[2] )`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1451) **call_expression** `atoi( StrArray[3] )`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1451) **init_declarator** `nActionCondition = atoi( StrArray[3] )`
- [L1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1453) **switch_statement** `switch ( nActionCondition )`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1455) **case_statement** `case 1`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1456) **assignment_expression** `m_dwFlags = EMQF_GIVEUP`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1457) **break_statement** `break;`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1458) **case_statement** `case 2`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1459) **assignment_expression** `m_dwFlags = EMQF_GIVEUP`
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1460) **break_statement** `break;`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1461) **case_statement** `case 3`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1462) **assignment_expression** `m_dwFlags = EMQF_GIVEUP`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1463) **break_statement** `break;`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1464) **case_statement** `case 4`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1465) **assignment_expression** `m_dwFlags = EMQF_REPEAT + EMQF_AGAIN`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1465) **binary_expression** `EMQF_REPEAT + EMQF_AGAIN`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1466) **break_statement** `break;`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1467) **case_statement** `case 5`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1468) **assignment_expression** `m_dwFlags = EMQF_REPEAT + EMQF_GIVEUP`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1468) **binary_expression** `EMQF_REPEAT + EMQF_GIVEUP`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1469) **break_statement** `break;`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1470) **case_statement** `case 6`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1471) **assignment_expression** `m_dwFlags = EMQF_AGAIN + EMQF_GIVEUP`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1471) **binary_expression** `EMQF_AGAIN + EMQF_GIVEUP`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1472) **break_statement** `break;`
- [L1473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1473) **case_statement** `case 7`
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1474) **assignment_expression** `m_dwFlags = EMQF_REPEAT + EMQF_AGAIN + EMQF_GIVEUP`
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1474) **binary_expression** `EMQF_REPEAT + EMQF_AGAIN`
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1474) **binary_expression** `EMQF_REPEAT + EMQF_AGAIN + EMQF_GIVEUP`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1475) **break_statement** `break;`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1476) **case_statement** `default`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1477) **break_statement** `break;`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1480) **assignment_expression** `m_dwLimitTime = (DWORD) atoi( StrArray[4] )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1480) **call_expression** `atoi( StrArray[4] )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1480) **cast_expression** `(DWORD) atoi( StrArray[4] )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1481) **assignment_expression** `m_sSTARTOPT.dwCLASS = (DWORD) atoi( StrArray[5] )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1481) **call_expression** `atoi( StrArray[5] )`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1481) **cast_expression** `(DWORD) atoi( StrArray[5] )`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1483) **call_expression** `atoi( StrArray[6] )`
- [L1483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1483) **init_declarator** `nSchool = atoi( StrArray[6] )`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1485) **assignment_expression** `m_sSTARTOPT.wSCHOOL = 10`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1485) **binary_expression** `nSchool == 0`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1485) **if_statement** `if ( nSchool == 0 )`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1486) **assignment_expression** `m_sSTARTOPT.wSCHOOL = 0`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1486) **binary_expression** `nSchool == 1`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1486) **if_statement** `if ( nSchool == 1 )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1487) **assignment_expression** `m_sSTARTOPT.wSCHOOL = 1`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1487) **binary_expression** `nSchool == 2`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1487) **if_statement** `if ( nSchool == 2 )`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1488) **assignment_expression** `m_sSTARTOPT.wSCHOOL = 2`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1488) **binary_expression** `nSchool == 3`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1488) **if_statement** `if ( nSchool == 3 )`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1491) **assignment_expression** `m_sSTARTOPT.nidITEM.wMainID = (WORD)atoi( StrArray[7] )`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1491) **call_expression** `atoi( StrArray[7] )`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1491) **cast_expression** `(WORD)atoi( StrArray[7] )`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1492) **assignment_expression** `m_sSTARTOPT.nidITEM.wSubID = (WORD)atoi( StrArray[8] )`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1492) **call_expression** `atoi( StrArray[8] )`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1492) **cast_expression** `(WORD)atoi( StrArray[8] )`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1493) **assignment_expression** `m_sSTARTOPT.nidSKILL.wMainID = (WORD)atoi( StrArray[9] )`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1493) **call_expression** `atoi( StrArray[9] )`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1493) **cast_expression** `(WORD)atoi( StrArray[9] )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1494) **assignment_expression** `m_sSTARTOPT.nidSKILL.wSubID = (WORD)atoi( StrArray[10] )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1494) **call_expression** `atoi( StrArray[10] )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1494) **cast_expression** `(WORD)atoi( StrArray[10] )`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1495) **assignment_expression** `m_sSTARTOPT.wLEVEL = (WORD)atoi( StrArray[11] )`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1495) **call_expression** `atoi( StrArray[11] )`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1495) **cast_expression** `(WORD)atoi( StrArray[11] )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1497) **assignment_expression** `m_llGiftEXP = (LONGLONG)_atoi64( StrArray[12] )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1497) **call_expression** `_atoi64( StrArray[12] )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1497) **cast_expression** `(LONGLONG)_atoi64( StrArray[12] )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1498) **assignment_expression** `m_dwGiftDisPK = (DWORD)atoi( StrArray[13] )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1498) **call_expression** `atoi( StrArray[13] )`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1498) **cast_expression** `(DWORD)atoi( StrArray[13] )`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1499) **assignment_expression** `m_dwGiftMONEY = (DWORD)atoi( StrArray[14] )`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1499) **call_expression** `atoi( StrArray[14] )`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1499) **cast_expression** `(DWORD)atoi( StrArray[14] )`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1500) **assignment_expression** `m_dwGiftSKILLPOINT = (DWORD)atoi( StrArray[15] )`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1500) **call_expression** `atoi( StrArray[15] )`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1500) **cast_expression** `(DWORD)atoi( StrArray[15] )`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1501) **assignment_expression** `m_dwGiftELEMENT = (DWORD)atoi( StrArray[16] )`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1501) **call_expression** `atoi( StrArray[16] )`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1501) **cast_expression** `(DWORD)atoi( StrArray[16] )`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1502) **assignment_expression** `m_dwGiftSTATSPOINT = (DWORD)atoi( StrArray[17] )`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1502) **call_expression** `atoi( StrArray[17] )`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1502) **cast_expression** `(DWORD)atoi( StrArray[17] )`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1503) **assignment_expression** `m_dwGiftLIFEPOINT = (DWORD)atoi( StrArray[18] )`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1503) **call_expression** `atoi( StrArray[18] )`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1503) **cast_expression** `(DWORD)atoi( StrArray[18] )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1504) **assignment_expression** `m_dwGiftQUEST = (DWORD)atoi( StrArray[19] )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1504) **call_expression** `atoi( StrArray[19] )`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1504) **cast_expression** `(DWORD)atoi( StrArray[19] )`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1507) **init_declarator** `nItemMAX = 10`
- [L1508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1508) **init_declarator** `nSkillMAX = 6`
- [L1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1512) **call_expression** `m_vecGiftITEM.clear()`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1514) **binary_expression** `i<nItemMAX`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1514) **for_statement** `for( int i=0; i<nItemMAX; ++i )`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1514) **init_declarator** `i=0`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1514) **update_expression** `++i`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1516) **binary_expression** `20+(i*10)`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1516) **binary_expression** `StrArray[20+(i*10)] == "<string>"`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1516) **binary_expression** `i*10`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1516) **break_statement** `break;`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1516) **if_statement** `if( StrArray[20+(i*10)] == "<string>" )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1518) **assignment_expression** `sItemCustom.sNativeID.wMainID = (WORD)atoi( StrArray[20+(i*10) ] )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1518) **binary_expression** `20+(i*10)`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1518) **binary_expression** `i*10`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1518) **call_expression** `atoi( StrArray[20+(i*10) ] )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1518) **cast_expression** `(WORD)atoi( StrArray[20+(i*10) ] )`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1519) **assignment_expression** `sItemCustom.sNativeID.wSubID = (WORD)atoi( StrArray[21+(i*10) ] )`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1519) **binary_expression** `21+(i*10)`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1519) **binary_expression** `i*10`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1519) **call_expression** `atoi( StrArray[21+(i*10) ] )`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1519) **cast_expression** `(WORD)atoi( StrArray[21+(i*10) ] )`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1520) **assignment_expression** `sItemCustom.cDAMAGE = (BYTE) atoi( StrArray[22+(i*10) ] )`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1520) **binary_expression** `22+(i*10)`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1520) **binary_expression** `i*10`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1520) **call_expression** `atoi( StrArray[22+(i*10) ] )`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1520) **cast_expression** `(BYTE) atoi( StrArray[22+(i*10) ] )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1521) **assignment_expression** `sItemCustom.cDEFENSE = (BYTE)atoi( StrArray[23+(i*10) ] )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1521) **binary_expression** `23+(i*10)`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1521) **binary_expression** `i*10`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1521) **call_expression** `atoi( StrArray[23+(i*10) ] )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1521) **cast_expression** `(BYTE)atoi( StrArray[23+(i*10) ] )`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1522) **assignment_expression** `sItemCustom.wTurnNum = (WORD)atoi( StrArray[24+(i*10) ] )`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1522) **binary_expression** `24+(i*10)`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1522) **binary_expression** `i*10`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1522) **call_expression** `atoi( StrArray[24+(i*10) ] )`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1522) **cast_expression** `(WORD)atoi( StrArray[24+(i*10) ] )`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1523) **assignment_expression** `sItemCustom.cRESIST_ELEC = (BYTE)atoi( StrArray[25+(i*10) ] )`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1523) **binary_expression** `25+(i*10)`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1523) **binary_expression** `i*10`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1523) **call_expression** `atoi( StrArray[25+(i*10) ] )`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1523) **cast_expression** `(BYTE)atoi( StrArray[25+(i*10) ] )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1524) **assignment_expression** `sItemCustom.cRESIST_FIRE = (BYTE)atoi( StrArray[26+(i*10) ] )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1524) **binary_expression** `26+(i*10)`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1524) **binary_expression** `i*10`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1524) **call_expression** `atoi( StrArray[26+(i*10) ] )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1524) **cast_expression** `(BYTE)atoi( StrArray[26+(i*10) ] )`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1525) **assignment_expression** `sItemCustom.cRESIST_ICE = (BYTE)atoi( StrArray[27+(i*10) ] )`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1525) **binary_expression** `27+(i*10)`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1525) **binary_expression** `i*10`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1525) **call_expression** `atoi( StrArray[27+(i*10) ] )`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1525) **cast_expression** `(BYTE)atoi( StrArray[27+(i*10) ] )`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1526) **assignment_expression** `sItemCustom.cRESIST_POISON = (BYTE)atoi( StrArray[28+(i*10) ] )`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1526) **binary_expression** `28+(i*10)`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1526) **binary_expression** `i*10`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1526) **call_expression** `atoi( StrArray[28+(i*10) ] )`
- [L1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1526) **cast_expression** `(BYTE)atoi( StrArray[28+(i*10) ] )`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1527) **assignment_expression** `sItemCustom.cRESIST_SPIRIT = (BYTE)atoi( StrArray[29+(i*10) ] )`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1527) **binary_expression** `29+(i*10)`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1527) **binary_expression** `i*10`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1527) **call_expression** `atoi( StrArray[29+(i*10) ] )`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1527) **cast_expression** `(BYTE)atoi( StrArray[29+(i*10) ] )`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1529) **call_expression** `m_vecGiftITEM.push_back(sItemCustom)`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1534) **call_expression** `m_vecGiftSKILL.clear()`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1536) **binary_expression** `i<nSkillMAX`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1536) **for_statement** `for( int i=0; i<nSkillMAX; ++i )`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1536) **init_declarator** `i=0`
- [L1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1536) **update_expression** `++i`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1538) **binary_expression** `120+(i*10)`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1538) **binary_expression** `StrArray[120+(i*10)] == "<string>"`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1538) **binary_expression** `i*10`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1538) **break_statement** `break;`
- [L1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1538) **if_statement** `if (StrArray[120+(i*10)] == "<string>" )`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1540) **assignment_expression** `sNativeID.wMainID = (WORD)atoi( StrArray[120+(i*10) ] )`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1540) **binary_expression** `120+(i*10)`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1540) **binary_expression** `i*10`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1540) **call_expression** `atoi( StrArray[120+(i*10) ] )`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1540) **cast_expression** `(WORD)atoi( StrArray[120+(i*10) ] )`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1541) **assignment_expression** `sNativeID.wSubID = (WORD)atoi( StrArray[121+(i*10) ] )`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1541) **binary_expression** `121+(i*10)`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1541) **binary_expression** `i*10`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1541) **call_expression** `atoi( StrArray[121+(i*10) ] )`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1541) **cast_expression** `(WORD)atoi( StrArray[121+(i*10) ] )`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1542) **call_expression** `m_vecGiftSKILL.push_back( sNativeID.dwID )`


### GLQUEST::LoadCsvProgress — [L1546–1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1546-L1550)

`void GLQUEST::LoadCsvProgress( CStringArray &StrArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1548) **call_expression** `LoadCsvProgressBaseHead( StrArray )`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1549) **call_expression** `LoadCsvProgressBaseData( StrArray )`


### GLQUEST::LoadCsvProgressBaseHead — [L1552–1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1552-L1555)

`void GLQUEST::LoadCsvProgressBaseHead( CStringArray &StrArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1554) **return_statement** `return;`


### GLQUEST::LoadCsvProgressBaseData — [L1557–1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1557-L1560)

`void GLQUEST::LoadCsvProgressBaseData( CStringArray &StrArray )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1559) **return_statement** `return;`


### GLQUEST::SAVE — [L1562–1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1562-L1627)

`bool GLQUEST::SAVE ( const char *szFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1564) **binary_expression** `std::string(GLQuestMan::GetInstance().GetPath()) + szFile`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1564) **call_expression** `GLQuestMan::GetInstance()`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1564) **call_expression** `GLQuestMan::GetInstance().GetPath()`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1564) **call_expression** `std::string(GLQuestMan::GetInstance().GetPath())`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1564) **init_declarator** `strLIST_FILE = std::string(GLQuestMan::GetInstance().GetPath()) + szFile`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1567) **call_expression** `SFile.OpenFile ( FOT_WRITE, strLIST_FILE.c_str(), EMBYTECRYPT_OLD )`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1567) **call_expression** `strLIST_FILE.c_str()`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1567) **init_declarator** `bOPEN = SFile.OpenFile ( FOT_WRITE, strLIST_FILE.c_str(), EMBYTECRYPT_OLD )`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1568) **if_statement** `if ( !bOPEN )`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1568) **unary_expression** `!bOPEN`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1569) **return_statement** `return false;`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1571) **binary_expression** `SFile << (DWORD) VERSION`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1571) **cast_expression** `(DWORD) VERSION`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1572) **binary_expression** `SFile << m_dwEDITVER`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1573) **binary_expression** `SFile << m_strTITLE`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1574) **binary_expression** `SFile << m_strCOMMENT`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1575) **binary_expression** `SFile << m_dwFlags`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1576) **binary_expression** `SFile << (DWORD)m_emQuestArea`
- [L1576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1576) **cast_expression** `(DWORD)m_emQuestArea`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1578) **call_expression** `m_sSTARTOPT.SAVE ( SFile )`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1580) **binary_expression** `SFile << m_dwBeginPartyMemNum`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1581) **binary_expression** `SFile << m_dwBeginMoney`
- [L1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1582) **binary_expression** `SFile << m_dwLimitTime`
- [L1583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1583) **binary_expression** `SFile << m_bNonDie`
- [L1584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1584) **binary_expression** `SFile << m_dwLimitPartyMemNum`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1586) **binary_expression** `SFile << (DWORD) m_vecProgStep.size()`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1586) **call_expression** `m_vecProgStep.size()`
- [L1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1586) **cast_expression** `(DWORD) m_vecProgStep.size()`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1587) **call_expression** `m_vecProgStep.begin()`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1587) **init_declarator** `iter = m_vecProgStep.begin()`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1588) **call_expression** `m_vecProgStep.end()`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1588) **init_declarator** `iter_end = m_vecProgStep.end()`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1589) **binary_expression** `iter!=iter_end`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1589) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1589) **update_expression** `++iter`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1591) **call_expression** `(*iter).SAVE ( SFile )`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1594) **binary_expression** `SFile << m_dwGiftMONEY`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1595) **call_expression** `SFile.WriteBuffer( &m_llGiftEXP, sizeof( m_llGiftEXP ) )`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1595) **sizeof_expression** `sizeof( m_llGiftEXP )`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1596) **binary_expression** `SFile << m_dwGiftSKILLPOINT`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1597) **binary_expression** `SFile << m_dwGiftSTATSPOINT`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1598) **binary_expression** `SFile << m_dwGiftLIFEPOINT`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1599) **binary_expression** `SFile << m_dwGiftDisPK`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1600) **binary_expression** `SFile << m_dwGiftELEMENT`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1601) **binary_expression** `SFile << m_dwGiftQUEST`
- [L1602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1602) **binary_expression** `SFile << m_vecGiftITEM`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1603) **binary_expression** `SFile << m_vecGiftSKILL`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1605) **binary_expression** `SFile << m_ProgressEvent.bUseProgressEvent`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1606) **if_statement** `if( m_ProgressEvent.bUseProgressEvent )`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1608) **binary_expression** `SFile << m_ProgressEvent.dwStartProgress`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1609) **binary_expression** `SFile << m_ProgressEvent.dwEndProgress`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1610) **binary_expression** `SFile << m_ProgressEvent.dwFailProgress`
- [L1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1611) **binary_expression** `SFile << m_ProgressEvent.dwfailType`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1612) **binary_expression** `SFile << m_ProgressEvent.startMap.nidMAP.dwID`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1613) **binary_expression** `SFile << m_ProgressEvent.startMap.wPosX`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1614) **binary_expression** `SFile << m_ProgressEvent.startMap.wPosY`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1615) **binary_expression** `SFile << m_ProgressEvent.startMap.dwGateID`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1616) **binary_expression** `SFile << m_ProgressEvent.endMap.nidMAP.dwID`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1617) **binary_expression** `SFile << m_ProgressEvent.endMap.wPosX`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1618) **binary_expression** `SFile << m_ProgressEvent.endMap.wPosY`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1619) **binary_expression** `SFile << m_ProgressEvent.endMap.dwGateID`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1620) **binary_expression** `SFile << m_ProgressEvent.failMap.nidMAP.dwID`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1621) **binary_expression** `SFile << m_ProgressEvent.failMap.wPosX`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1622) **binary_expression** `SFile << m_ProgressEvent.failMap.wPosY`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1623) **binary_expression** `SFile << m_ProgressEvent.failMap.dwGateID`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1626) **return_statement** `return true;`


### GLQUEST::SaveCsv — [L1629–1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1629-L1637)

`void GLQUEST::SaveCsv( std::fstream &SFile, CString strFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1631) **call_expression** `SaveCsvInfoHead( SFile, strFileName )`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1632) **call_expression** `SaveCsvBaseHead( SFile )`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1633) **call_expression** `SaveCsvInfoData( SFile )`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1634) **call_expression** `SaveCsvBaseData( SFile )`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1636) **call_expression** `SaveCsvProgress( SFile )`


### GLQUEST::SaveCsvInfoHead — [L1639–1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1639-L1647)

`void GLQUEST::SaveCsvInfoHead( std::fstream &SFile, CString strFileName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1643) **assignment_expression** `strTemp = strFileName.GetString()`
- [L1643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1643) **call_expression** `strFileName.GetString()`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1644) **call_expression** `STRUTIL::OutputStrCsv( SFile, strTemp )`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1646) **binary_expression** `SFile << "<string>"`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1646) **binary_expression** `SFile << "<string>" << "<string>"`


### GLQUEST::SaveCsvBaseHead — [L1649–1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1649-L1701)

`void GLQUEST::SaveCsvBaseHead( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1651) **binary_expression** `SFile << "<string>"`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1651) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1652) **binary_expression** `SFile << "<string>"`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1652) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1653) **binary_expression** `SFile << "<string>"`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1653) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1654) **binary_expression** `SFile << "<string>"`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1654) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1655) **binary_expression** `SFile << "<string>"`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1655) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1657) **binary_expression** `SFile << "<string>"`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1657) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1658) **binary_expression** `SFile << "<string>"`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1658) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1659) **binary_expression** `SFile << "<string>"`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1659) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1660) **binary_expression** `SFile << "<string>"`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1660) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1661) **binary_expression** `SFile << "<string>"`
- [L1661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1661) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1663) **binary_expression** `SFile << "<string>"`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1663) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1664) **binary_expression** `SFile << "<string>"`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1664) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1665) **binary_expression** `SFile << "<string>"`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1665) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1666) **binary_expression** `SFile << "<string>"`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1666) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1667) **binary_expression** `SFile << "<string>"`
- [L1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1667) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1668) **binary_expression** `SFile << "<string>"`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1668) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1669) **binary_expression** `SFile << "<string>"`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1669) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1670) **binary_expression** `SFile << "<string>"`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1673) **init_declarator** `nItemMAX = 10`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1674) **init_declarator** `nSkillMAX = 6`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1676) **binary_expression** `i < nItemMAX`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1676) **for_statement** `for ( int i = 0 ; i < nItemMAX; ++i )`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1676) **init_declarator** `i = 0`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1676) **update_expression** `++i`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1678) **binary_expression** `SFile << "<string>"`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1679) **call_expression** `strTemp.Format( "<string>" , i )`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1680) **binary_expression** `SFile << "<string>"`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1680) **binary_expression** `SFile << "<string>" << strTemp`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1680) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1681) **binary_expression** `SFile << "<string>"`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1681) **binary_expression** `SFile << "<string>" << strTemp`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1681) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1682) **binary_expression** `SFile << "<string>"`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1682) **binary_expression** `SFile << "<string>" << strTemp`
- [L1682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1682) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1683) **binary_expression** `SFile << "<string>"`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1683) **binary_expression** `SFile << "<string>" << strTemp`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1683) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1684) **binary_expression** `SFile << "<string>"`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1684) **binary_expression** `SFile << "<string>" << strTemp`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1684) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1685) **binary_expression** `SFile << "<string>"`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1685) **binary_expression** `SFile << "<string>" << strTemp`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1685) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1686) **binary_expression** `SFile << "<string>"`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1686) **binary_expression** `SFile << "<string>" << strTemp`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1686) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1687) **binary_expression** `SFile << "<string>"`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1687) **binary_expression** `SFile << "<string>" << strTemp`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1687) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1688) **binary_expression** `SFile << "<string>"`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1688) **binary_expression** `SFile << "<string>" << strTemp`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1688) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1689) **binary_expression** `SFile << "<string>"`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1689) **binary_expression** `SFile << "<string>" << strTemp`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1692) **binary_expression** `i < nSkillMAX`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1692) **for_statement** `for ( int i = 0; i < nSkillMAX; ++ i )`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1692) **init_declarator** `i = 0`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1692) **update_expression** `++ i`
- [L1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1694) **binary_expression** `SFile << "<string>"`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1695) **call_expression** `strTemp.Format( "<string>", i )`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1696) **binary_expression** `SFile << "<string>"`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1696) **binary_expression** `SFile << "<string>" << strTemp`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1696) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1697) **binary_expression** `SFile << "<string>"`
- [L1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1697) **binary_expression** `SFile << "<string>" << strTemp`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1700) **binary_expression** `SFile << std::endl`


### GLQUEST::SaveCsvInfoData — [L1703–1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1703-L1707)

`void GLQUEST::SaveCsvInfoData( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1705) **binary_expression** `SFile << "<string>"`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1705) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1706) **binary_expression** `SFile << m_sNID.dwID`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1706) **binary_expression** `SFile << m_sNID.dwID << "<string>"`


### GLQUEST::SaveCsvBaseData — [L1709–1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1709-L1813)

`void GLQUEST::SaveCsvBaseData( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1711) **binary_expression** `SFile << m_dwBeginMoney`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1711) **binary_expression** `SFile << m_dwBeginMoney << "<string>"`
- [L1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1714) **init_declarator** `nActionCondition=0`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **assignment_expression** `nActionCondition = 7`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **binary_expression** `IsREPEAT () && IsAGAIN ()`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **binary_expression** `IsREPEAT () && IsAGAIN () && IsGIVEUP ()`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **call_expression** `IsAGAIN ()`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **call_expression** `IsGIVEUP ()`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **call_expression** `IsREPEAT ()`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1715) **if_statement** `if ( IsREPEAT () && IsAGAIN () && IsGIVEUP () )`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1716) **assignment_expression** `nActionCondition = 6`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1716) **binary_expression** `IsAGAIN() && IsGIVEUP()`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1716) **call_expression** `IsAGAIN()`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1716) **call_expression** `IsGIVEUP()`
- [L1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1716) **if_statement** `if ( IsAGAIN() && IsGIVEUP() )`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1717) **assignment_expression** `nActionCondition = 5`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1717) **binary_expression** `IsREPEAT() && IsGIVEUP()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1717) **call_expression** `IsGIVEUP()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1717) **call_expression** `IsREPEAT()`
- [L1717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1717) **if_statement** `if ( IsREPEAT() && IsGIVEUP() )`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1718) **assignment_expression** `nActionCondition = 4`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1718) **binary_expression** `IsREPEAT() && IsAGAIN()`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1718) **call_expression** `IsAGAIN()`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1718) **call_expression** `IsREPEAT()`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1718) **if_statement** `if ( IsREPEAT() && IsAGAIN() )`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1719) **assignment_expression** `nActionCondition = 3`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1719) **call_expression** `IsGIVEUP()`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1719) **if_statement** `if ( IsGIVEUP() )`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1720) **assignment_expression** `nActionCondition = 2`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1720) **call_expression** `IsAGAIN()`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1720) **if_statement** `if ( IsAGAIN() )`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1721) **assignment_expression** `nActionCondition = 1`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1721) **call_expression** `IsREPEAT()`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1721) **if_statement** `if ( IsREPEAT() )`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1723) **binary_expression** `SFile << nActionCondition`
- [L1723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1723) **binary_expression** `SFile << nActionCondition << "<string>"`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1724) **binary_expression** `SFile << m_dwLimitTime`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1724) **binary_expression** `SFile << m_dwLimitTime << "<string>"`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1725) **binary_expression** `SFile << m_sSTARTOPT.dwCLASS`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1725) **binary_expression** `SFile << m_sSTARTOPT.dwCLASS << "<string>"`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1728) **init_declarator** `nSchool = 0`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1729) **assignment_expression** `nSchool = 0`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1729) **binary_expression** `m_sSTARTOPT.wSCHOOL == 10`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1729) **if_statement** `if ( m_sSTARTOPT.wSCHOOL == 10 )`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1730) **assignment_expression** `nSchool = 1`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1730) **binary_expression** `m_sSTARTOPT.wSCHOOL == 0`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1730) **if_statement** `if ( m_sSTARTOPT.wSCHOOL == 0 )`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1731) **assignment_expression** `nSchool = 2`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1731) **binary_expression** `m_sSTARTOPT.wSCHOOL == 1`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1731) **if_statement** `if ( m_sSTARTOPT.wSCHOOL == 1 )`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1732) **assignment_expression** `nSchool = 3`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1732) **binary_expression** `m_sSTARTOPT.wSCHOOL == 2`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1732) **if_statement** `if ( m_sSTARTOPT.wSCHOOL == 2 )`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1735) **binary_expression** `SFile << nSchool`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1735) **binary_expression** `SFile << nSchool << "<string>"`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1736) **binary_expression** `SFile << m_sSTARTOPT.nidITEM.wMainID`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1736) **binary_expression** `SFile << m_sSTARTOPT.nidITEM.wMainID << "<string>"`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1737) **binary_expression** `SFile << m_sSTARTOPT.nidITEM.wSubID`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1737) **binary_expression** `SFile << m_sSTARTOPT.nidITEM.wSubID << "<string>"`
- [L1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1738) **binary_expression** `SFile << m_sSTARTOPT.nidSKILL.wMainID`
- [L1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1738) **binary_expression** `SFile << m_sSTARTOPT.nidSKILL.wMainID << "<string>"`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1739) **binary_expression** `SFile << m_sSTARTOPT.nidSKILL.wSubID`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1739) **binary_expression** `SFile << m_sSTARTOPT.nidSKILL.wSubID << "<string>"`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1740) **binary_expression** `SFile << m_sSTARTOPT.wLEVEL`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1740) **binary_expression** `SFile << m_sSTARTOPT.wLEVEL << "<string>"`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1743) **binary_expression** `SFile << m_llGiftEXP`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1743) **binary_expression** `SFile << m_llGiftEXP << "<string>"`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1744) **binary_expression** `SFile << m_dwGiftDisPK`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1744) **binary_expression** `SFile << m_dwGiftDisPK << "<string>"`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1745) **binary_expression** `SFile << m_dwGiftMONEY`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1745) **binary_expression** `SFile << m_dwGiftMONEY << "<string>"`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1746) **binary_expression** `SFile << m_dwGiftSKILLPOINT`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1746) **binary_expression** `SFile << m_dwGiftSKILLPOINT << "<string>"`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1747) **binary_expression** `SFile << m_dwGiftELEMENT`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1747) **binary_expression** `SFile << m_dwGiftELEMENT << "<string>"`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1748) **binary_expression** `SFile << m_dwGiftSTATSPOINT`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1748) **binary_expression** `SFile << m_dwGiftSTATSPOINT << "<string>"`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1749) **binary_expression** `SFile << m_dwGiftLIFEPOINT`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1749) **binary_expression** `SFile << m_dwGiftLIFEPOINT << "<string>"`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1750) **cast_expression** `(int) m_dwGiftQUEST`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1750) **init_declarator** `nTemp = (int) m_dwGiftQUEST`
- [L1751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1751) **binary_expression** `SFile << nTemp`
- [L1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1755) **call_expression** `m_vecGiftITEM.size()`
- [L1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1755) **cast_expression** `(int)m_vecGiftITEM.size()`
- [L1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1755) **init_declarator** `iGiftItem = (int)m_vecGiftITEM.size()`
- [L1756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1756) **init_declarator** `nItemMAX = 10`
- [L1757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1757) **init_declarator** `nSkillMAX = 6`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1759) **binary_expression** `i<nItemMAX`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1759) **for_statement** `for( int i=0; i<nItemMAX; ++i )`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1759) **init_declarator** `i=0`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1759) **update_expression** `++i`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1761) **binary_expression** `SFile << "<string>"`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1762) **binary_expression** `i < iGiftItem`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1762) **if_statement** `if ( i < iGiftItem )`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1764) **binary_expression** `SFile << m_vecGiftITEM[i].sNativeID.wMainID`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1764) **binary_expression** `SFile << m_vecGiftITEM[i].sNativeID.wMainID << "<string>"`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1765) **binary_expression** `SFile << m_vecGiftITEM[i].sNativeID.wSubID`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1765) **binary_expression** `SFile << m_vecGiftITEM[i].sNativeID.wSubID << "<string>"`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1767) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cDAMAGE`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1767) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cDAMAGE << "<string>"`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1767) **cast_expression** `(int)m_vecGiftITEM[i].cDAMAGE`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1768) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cDEFENSE`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1768) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cDEFENSE << "<string>"`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1768) **cast_expression** `(int)m_vecGiftITEM[i].cDEFENSE`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1769) **binary_expression** `SFile << m_vecGiftITEM[i].wTurnNum`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1769) **binary_expression** `SFile << m_vecGiftITEM[i].wTurnNum << "<string>"`
- [L1771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1771) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_ELEC`
- [L1771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1771) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_ELEC << "<string>"`
- [L1771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1771) **cast_expression** `(int)m_vecGiftITEM[i].cRESIST_ELEC`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1772) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_FIRE`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1772) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_FIRE << "<string>"`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1772) **cast_expression** `(int)m_vecGiftITEM[i].cRESIST_FIRE`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1773) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_ICE`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1773) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_ICE << "<string>"`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1773) **cast_expression** `(int)m_vecGiftITEM[i].cRESIST_ICE`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1774) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_POISON`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1774) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_POISON << "<string>"`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1774) **cast_expression** `(int)m_vecGiftITEM[i].cRESIST_POISON`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1775) **binary_expression** `SFile << (int)m_vecGiftITEM[i].cRESIST_SPIRIT`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1775) **cast_expression** `(int)m_vecGiftITEM[i].cRESIST_SPIRIT`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1779) **binary_expression** `SFile << "<string>"`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1779) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1780) **binary_expression** `SFile << "<string>"`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1780) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1781) **binary_expression** `SFile << "<string>"`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1781) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1782) **binary_expression** `SFile << "<string>"`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1782) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1783) **binary_expression** `SFile << "<string>"`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1783) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1784) **binary_expression** `SFile << "<string>"`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1784) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1785) **binary_expression** `SFile << "<string>"`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1785) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1786) **binary_expression** `SFile << "<string>"`
- [L1786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1786) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1787) **binary_expression** `SFile << "<string>"`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1787) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1788) **binary_expression** `SFile << "<string>"`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1793) **call_expression** `m_vecGiftSKILL.size()`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1793) **cast_expression** `(int)m_vecGiftSKILL.size()`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1793) **init_declarator** `iGiftSkill = (int)m_vecGiftSKILL.size()`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1796) **binary_expression** `i<nSkillMAX`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1796) **for_statement** `for( int i=0; i<nSkillMAX; ++i )`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1796) **init_declarator** `i=0`
- [L1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1796) **update_expression** `++i`
- [L1798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1798) **binary_expression** `SFile << "<string>"`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1799) **binary_expression** `i < iGiftSkill`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1799) **if_statement** `if ( i < iGiftSkill )`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1801) **assignment_expression** `sNativeID = m_vecGiftSKILL[i]`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1802) **binary_expression** `SFile << sNativeID.wMainID`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1802) **binary_expression** `SFile << sNativeID.wMainID << "<string>"`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1803) **binary_expression** `SFile << sNativeID.wSubID`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1807) **binary_expression** `SFile << "<string>"`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1807) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1808) **binary_expression** `SFile << "<string>"`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1812) **binary_expression** `SFile << std::endl`


### GLQUEST::SaveCsvProgress — [L1815–1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1815-L1819)

`void GLQUEST::SaveCsvProgress( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1817) **call_expression** `SaveCsvProgressBaseHead( SFile )`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1818) **call_expression** `SaveCsvProgressBaseData( SFile )`


### GLQUEST::SaveCsvProgressBaseHead — [L1821–1852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1821-L1852)

`void GLQUEST::SaveCsvProgressBaseHead( std::fstream &SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1823) **call_expression** `m_vecProgStep.size()`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1823) **cast_expression** `(int)m_vecProgStep.size()`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1823) **init_declarator** `iProgStep = (int)m_vecProgStep.size()`
- [L1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1824) **init_declarator** `nStepMAX = 30`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1826) **binary_expression** `SFile << "<string>"`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1830) **binary_expression** `i < nStepMAX`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1830) **for_statement** `for ( int i = 0; i < nStepMAX; ++i )`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1830) **init_declarator** `i = 0`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1830) **update_expression** `++i`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1832) **binary_expression** `i < iProgStep`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1832) **if_statement** `if ( i < iProgStep )`
- [L1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1834) **call_expression** `strTemp.Format("<string>",i)`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1835) **binary_expression** `SFile << "<string>"`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1836) **binary_expression** `SFile << "<string>"`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1836) **binary_expression** `SFile << "<string>" << strTemp`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1836) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1837) **binary_expression** `SFile << "<string>"`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1837) **binary_expression** `SFile << "<string>" << strTemp`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1837) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1838) **binary_expression** `SFile << "<string>"`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1838) **binary_expression** `SFile << "<string>" << strTemp`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1838) **binary_expression** `SFile << "<string>" << strTemp << "<string>"`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1839) **binary_expression** `SFile << "<string>"`
- [L1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1839) **binary_expression** `SFile << "<string>" << strTemp`
- [L1843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1843) **binary_expression** `SFile << "<string>"`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1844) **binary_expression** `SFile << "<string>"`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1844) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1845) **binary_expression** `SFile << "<string>"`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1845) **binary_expression** `SFile << "<string>" << "<string>"`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1846) **binary_expression** `SFile << "<string>"`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.cpp#L1846) **binary_expression** `SFile << "<string>" << "<string>"`
