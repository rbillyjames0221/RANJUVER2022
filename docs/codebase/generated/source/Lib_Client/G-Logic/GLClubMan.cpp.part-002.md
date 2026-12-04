# RanSource/Lib_Client/G-Logic/GLClubMan.cpp — part 2

[Back to file index](GLClubMan.cpp.md)

- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L848) **call_expression** `m_setConftSTART.clear ()`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L849) **call_expression** `m_setConftCURRENT.clear ()`


### GLCLUB::ADDCONFT_MEMBER — [L852–855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L852-L855)

`void GLCLUB::ADDCONFT_MEMBER ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L854) **call_expression** `m_setConftCURRENT.insert ( dwID )`


### GLCLUB::DELCONFT_MEMBER — [L857–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L857-L861)

`void GLCLUB::DELCONFT_MEMBER ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L859) **call_expression** `m_setConftCURRENT.find ( dwID )`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L859) **init_declarator** `pos = m_setConftCURRENT.find ( dwID )`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L860) **binary_expression** `pos!=m_setConftCURRENT.end()`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L860) **call_expression** `m_setConftCURRENT.end()`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L860) **call_expression** `m_setConftCURRENT.erase(pos)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L860) **if_statement** `if ( pos!=m_setConftCURRENT.end() )`


### GLCLUB::GETCONFT_NUM — [L863–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L863-L866)

`DWORD GLCLUB::GETCONFT_NUM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L865) **call_expression** `m_setConftCURRENT.size()`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L865) **cast_expression** `(DWORD) m_setConftCURRENT.size()`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L865) **return_statement** `return (DWORD) m_setConftCURRENT.size();`


### GLCLUB::SETCONFT_MEMBER — [L868–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L868-L871)

`void GLCLUB::SETCONFT_MEMBER ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L870) **assignment_expression** `m_setConftSTART = m_setConftCURRENT`


### GLCLUB::ISCONFT_MEMBER — [L873–877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L873-L877)

`bool GLCLUB::ISCONFT_MEMBER ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L875) **call_expression** `m_setConftCURRENT.find ( dwID )`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L875) **init_declarator** `pos = m_setConftCURRENT.find ( dwID )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L876) **binary_expression** `pos!=m_setConftCURRENT.end()`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L876) **call_expression** `m_setConftCURRENT.end()`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L876) **return_statement** `return ( pos!=m_setConftCURRENT.end() );`


### GLCLUB::ISCONFTING — [L879–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L879-L882)

`bool GLCLUB::ISCONFTING ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L881) **binary_expression** `m_dwconftCLUB!=CLUB_NULL`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L881) **return_statement** `return m_dwconftCLUB!=CLUB_NULL;`


### GLCLUB::ISCONFT_LOSS — [L884–887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L884-L887)

`bool GLCLUB::ISCONFT_LOSS ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L886) **binary_expression** `m_setConftCURRENT.empty()==true`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L886) **call_expression** `m_setConftCURRENT.empty()`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L886) **return_statement** `return m_setConftCURRENT.empty()==true;`


### GLCLUB::SAVESTORAGE2DB — [L889–912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L889-L912)

`void GLCLUB::SAVESTORAGE2DB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L891) **call_expression** `GLGaeaServer::GetInstance()`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L891) **call_expression** `GLGaeaServer::GetInstance().GetDBMan()`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L891) **init_declarator** `*pDBMan = GLGaeaServer::GetInstance().GetDBMan()`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L892) **if_statement** `if ( !pDBMan )`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L892) **return_statement** `return;`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L892) **unary_expression** `!pDBMan`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L894) **if_statement** `if ( !m_bVALID_STORAGE )`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L894) **return_statement** `return;`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L894) **unary_expression** `!m_bVALID_STORAGE`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L898) **call_expression** `GETSTORAGE_BYBUF ( cStream )`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L898) **init_declarator** `bOK = GETSTORAGE_BYBUF ( cStream )`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L899) **if_statement** `if ( bOK )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L901) **init_declarator** `pBuff(NULL)`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L902) **init_declarator** `dwSize(NULL)`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L903) **call_expression** `cStream.GetBuffer( pBuff, dwSize )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L905) **cast_expression** `(BYTE*) pBuff`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L905) **init_declarator** `*pSaveClubStorageDB = new CWriteClubStorage ( m_dwID, (BYTE*) pBuff, dwSize )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L905) **new_expression** `new CWriteClubStorage ( m_dwID, (BYTE*) pBuff, dwSize )`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L906) **call_expression** `pDBMan->AddJob ( pSaveClubStorageDB )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L910) **init_declarator** `*pDbAction = new CSetClubMoney ( m_dwID, m_lnStorageMoney )`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L910) **new_expression** `new CSetClubMoney ( m_dwID, m_lnStorageMoney )`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L911) **call_expression** `pDBMan->AddJob ( pDbAction )`


### GLCLUB::ADDBATTLECLUB — [L914–917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L914-L917)

`void GLCLUB::ADDBATTLECLUB( const GLCLUBBATTLE& sBattleClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L916) **assignment_expression** `m_mapBattle[sBattleClub.m_dwCLUBID] = sBattleClub`


### GLCLUB::DELBATTLECLUB — [L919–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L919-L924)

`void GLCLUB::DELBATTLECLUB( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L921) **call_expression** `m_mapBattle.find(dwClubID)`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L921) **init_declarator** `pos = m_mapBattle.find(dwClubID)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L922) **binary_expression** `pos==m_mapBattle.end()`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L922) **call_expression** `m_mapBattle.end()`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L922) **if_statement** `if ( pos==m_mapBattle.end() )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L922) **return_statement** `return;`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L923) **call_expression** `m_mapBattle.erase(pos)`


### GLCLUB::ADDBATTLE_READY_CLUB — [L926–929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L926-L929)

`void GLCLUB::ADDBATTLE_READY_CLUB( const GLCLUBBATTLE& sBattleClub )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L928) **assignment_expression** `m_mapBattleReady[sBattleClub.m_dwCLUBID] = sBattleClub`


### GLCLUB::DELBATTLE_READY_CLUB — [L931–936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L931-L936)

`void GLCLUB::DELBATTLE_READY_CLUB( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L933) **call_expression** `m_mapBattleReady.find(dwClubID)`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L933) **init_declarator** `pos = m_mapBattleReady.find(dwClubID)`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L934) **binary_expression** `pos==m_mapBattleReady.end()`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L934) **call_expression** `m_mapBattleReady.end()`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L934) **if_statement** `if ( pos==m_mapBattleReady.end() )`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L934) **return_statement** `return;`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L935) **call_expression** `m_mapBattleReady.erase(pos)`


### GLCLUB::GetClubBattle — [L938–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L938-L944)

`GLCLUBBATTLE* GLCLUB::GetClubBattle( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L940) **call_expression** `m_mapBattle.find(dwClubID)`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L940) **init_declarator** `pos = m_mapBattle.find(dwClubID)`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L941) **binary_expression** `pos==m_mapBattle.end()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L941) **call_expression** `m_mapBattle.end()`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L941) **if_statement** `if ( pos==m_mapBattle.end() )`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L941) **return_statement** `return NULL;`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L943) **return_statement** `return &(*pos).second;`


### GLCLUB::GetClubBattleReady — [L946–952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L946-L952)

`GLCLUBBATTLE* GLCLUB::GetClubBattleReady( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L948) **call_expression** `m_mapBattleReady.find(dwClubID)`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L948) **init_declarator** `pos = m_mapBattleReady.find(dwClubID)`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L949) **binary_expression** `pos==m_mapBattleReady.end()`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L949) **call_expression** `m_mapBattleReady.end()`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L949) **if_statement** `if ( pos==m_mapBattleReady.end() )`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L949) **return_statement** `return NULL;`
- [L951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L951) **return_statement** `return &(*pos).second;`


### GLCLUB::GetClubBattleDel — [L954–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L954-L960)

`GLCLUBBATTLE_DEL* GLCLUB::GetClubBattleDel( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L956) **call_expression** `m_mapBattleDel.find(dwClubID)`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L956) **init_declarator** `pos = m_mapBattleDel.find(dwClubID)`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L957) **binary_expression** `pos==m_mapBattleDel.end()`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L957) **call_expression** `m_mapBattleDel.end()`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L957) **if_statement** `if ( pos==m_mapBattleDel.end() )`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L957) **return_statement** `return NULL;`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L959) **return_statement** `return &(*pos).second;`


### GLCLUB::IsBattleStop — [L962–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L962-L975)

`bool GLCLUB::IsBattleStop( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L964) **call_expression** `GetClubBattle( dwClubID )`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L964) **init_declarator** `* pClubBattle = GetClubBattle( dwClubID )`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L965) **if_statement** `if ( !pClubBattle )`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L965) **return_statement** `return false;`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L965) **unary_expression** `!pClubBattle`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L967) **call_expression** `CTime::GetCurrentTime()`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L967) **init_declarator** `tStopTime = CTime::GetCurrentTime()`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L968) **init_declarator** `tDisTimeSpan(0,0,GLCONST_CHAR::dwCLUB_BATTLE_DIS_TIME,0)`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L969) **init_declarator** `tDisTime ( pClubBattle->m_tStartTime)`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L970) **assignment_expression** `tDisTime += tDisTimeSpan`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L972) **binary_expression** `tDisTime < tStopTime`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L972) **if_statement** `if ( tDisTime < tStopTime )`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L972) **return_statement** `return true;`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L974) **return_statement** `return false;`


### GLCLUB::IsGuidBattle — [L977–987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L977-L987)

`bool GLCLUB::IsGuidBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L979) **call_expression** `CTime::GetCurrentTime()`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L979) **init_declarator** `tCurTime = CTime::GetCurrentTime()`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L980) **init_declarator** `tDisTimeSpan(0,0,GLCONST_CHAR::dwCLUB_BATTLE_GUID_TIME,0)`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L982) **assignment_expression** `tDisTime += tDisTimeSpan`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L984) **binary_expression** `tDisTime < tCurTime`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L984) **if_statement** `if ( tDisTime < tCurTime )`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L984) **return_statement** `return true;`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L986) **return_statement** `return false;`


### GLCLUB::IsBattle — [L989–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L989-L997)

`bool GLCLUB::IsBattle( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L991) **binary_expression** `dwClubID == 0`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L991) **if_statement** `if ( dwClubID == 0 )`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L991) **return_statement** `return false;`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L993) **call_expression** `GetClubBattle( dwClubID )`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L993) **init_declarator** `* pClubBattle = GetClubBattle( dwClubID )`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L994) **binary_expression** `!pClubBattle \|\| pClubBattle->m_bAlliance`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L994) **if_statement** `if ( !pClubBattle \|\| pClubBattle->m_bAlliance )`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L994) **return_statement** `return false;`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L994) **unary_expression** `!pClubBattle`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L996) **return_statement** `return true;`


### GLCLUB::IsBattleAlliance — [L999–1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L999-L1007)

`bool GLCLUB::IsBattleAlliance( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1001) **binary_expression** `dwClubID == 0`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1001) **if_statement** `if ( dwClubID == 0 )`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1001) **return_statement** `return false;`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1003) **call_expression** `GetClubBattle( dwClubID )`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1003) **init_declarator** `* pClubBattle = GetClubBattle( dwClubID )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1004) **binary_expression** `!pClubBattle \|\| !pClubBattle->m_bAlliance`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1004) **if_statement** `if ( !pClubBattle \|\| !pClubBattle->m_bAlliance )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1004) **return_statement** `return false;`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1004) **unary_expression** `!pClubBattle`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1004) **unary_expression** `!pClubBattle->m_bAlliance`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1006) **return_statement** `return true;`


### GLCLUB::IsBattleReady — [L1009–1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1009-L1015)

`bool GLCLUB::IsBattleReady( DWORD dwClubID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1011) **binary_expression** `dwClubID == 0`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1011) **if_statement** `if ( dwClubID == 0 )`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1011) **return_statement** `return false;`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1013) **call_expression** `m_mapBattleReady.find(dwClubID)`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1013) **init_declarator** `pos = m_mapBattleReady.find(dwClubID)`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1014) **binary_expression** `pos!=m_mapBattleReady.end()`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1014) **call_expression** `m_mapBattleReady.end()`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1014) **return_statement** `return pos!=m_mapBattleReady.end();`


### GLCLUB::KillBattleClubMem — [L1017–1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1017-L1023)

`void GLCLUB::KillBattleClubMem( DWORD dwClubID, WORD nKill )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1019) **call_expression** `GetClubBattle( dwClubID )`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1019) **init_declarator** `* pClubBattle = GetClubBattle( dwClubID )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1020) **if_statement** `if( !pClubBattle )`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1020) **return_statement** `return;`
- [L1020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1020) **unary_expression** `!pClubBattle`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1021) **assignment_expression** `pClubBattle->m_wKillPoint += nKill`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1022) **assignment_expression** `pClubBattle->m_bKillUpdate = true`


### GLCLUB::DeathBattleClubMem — [L1024–1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1024-L1030)

`void GLCLUB::DeathBattleClubMem( DWORD dwClubID, WORD nDeath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1026) **call_expression** `GetClubBattle( dwClubID )`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1026) **init_declarator** `* pClubBattle = GetClubBattle( dwClubID )`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1027) **if_statement** `if( !pClubBattle )`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1027) **return_statement** `return;`
- [L1027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1027) **unary_expression** `!pClubBattle`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1028) **assignment_expression** `pClubBattle->m_wDeathPoint += nDeath`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1029) **assignment_expression** `pClubBattle->m_bKillUpdate = true`


### GLCLUB::SetLastBattlePoint — [L1032–1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1032-L1045)

`void GLCLUB::SetLastBattlePoint( DWORD dwClubID, WORD wKillPoint, WORD wDeathPoint )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1034) **call_expression** `m_mapBattleDel.find(dwClubID)`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1034) **init_declarator** `pos = m_mapBattleDel.find(dwClubID)`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1035) **binary_expression** `pos==m_mapBattleDel.end()`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1035) **call_expression** `m_mapBattleDel.end()`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1035) **if_statement** `if ( pos==m_mapBattleDel.end() )`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1035) **return_statement** `return;`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1037) **init_declarator** `* pClubBattleDel = &(*pos).second`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1038) **update_expression** `pClubBattleDel->m_dwField++`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1039) **assignment_expression** `pClubBattleDel->m_sClubBattle.m_wKillPoint += wKillPoint`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1040) **assignment_expression** `pClubBattleDel->m_sClubBattle.m_wDeathPoint += wDeathPoint`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1042) **call_expression** `GLAgentServer::GetInstance()`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1042) **call_expression** `GLAgentServer::GetInstance().GetFieldNum()`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1042) **init_declarator** `dwFieldNum = GLAgentServer::GetInstance().GetFieldNum()`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1044) **assignment_expression** `pClubBattleDel->m_bIsComplated = true`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1044) **binary_expression** `pClubBattleDel->m_dwField >= dwFieldNum`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1044) **if_statement** `if ( pClubBattleDel->m_dwField >= dwFieldNum )`


### GLCLUB::ReSetAllianceBattle — [L1048–1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1048-L1053)

`void GLCLUB::ReSetAllianceBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1050) **assignment_expression** `m_dwAllianceBattleWin = 0`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1051) **assignment_expression** `m_dwAllianceBattleLose = 0`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1052) **assignment_expression** `m_dwAllianceBattleDraw = 0`


### GLClubMan::FindClub — [L1055–1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1055-L1061)

`DWORD GLClubMan::FindClub ( std::string strName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1057) **call_expression** `m_mapCLUBNAME.find ( strName )`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1057) **init_declarator** `pos = m_mapCLUBNAME.find ( strName )`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1058) **binary_expression** `pos==m_mapCLUBNAME.end()`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1058) **call_expression** `m_mapCLUBNAME.end()`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1058) **if_statement** `if ( pos==m_mapCLUBNAME.end() )`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1058) **return_statement** `return CLUB_NULL;`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1060) **return_statement** `return (*pos).second;`


### GLClubMan::GetClub — [L1063–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1063-L1069)

`GLCLUB* GLClubMan::GetClub ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1065) **call_expression** `m_mapCLUB.find ( dwID )`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1065) **init_declarator** `pos = m_mapCLUB.find ( dwID )`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1066) **binary_expression** `pos==m_mapCLUB.end()`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1066) **call_expression** `m_mapCLUB.end()`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1066) **if_statement** `if ( pos==m_mapCLUB.end() )`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1066) **return_statement** `return NULL;`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1068) **return_statement** `return &(*pos).second;`


### GLClubMan::AddClub — [L1071–1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1071-L1079)

`void GLClubMan::AddClub ( GLCLUB &cCLUB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1073) **binary_expression** `cCLUB.m_dwID==CLUB_NULL`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1073) **if_statement** `if ( cCLUB.m_dwID==CLUB_NULL )`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1073) **return_statement** `return;`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1075) **call_expression** `m_mapCLUB.insert ( std::make_pair ( cCLUB.m_dwID, cCLUB ) )`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1075) **call_expression** `std::make_pair ( cCLUB.m_dwID, cCLUB )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1077) **call_expression** `m_mapCLUBNAME.insert ( std::make_pair ( std::string(cCLUB.m_szName), cCLUB.m_dwID ) )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1077) **call_expression** `std::make_pair ( std::string(cCLUB.m_szName), cCLUB.m_dwID )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1077) **call_expression** `std::string(cCLUB.m_szName)`


### GLClubMan::DelClub — [L1081–1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1081-L1093)

`bool GLClubMan::DelClub ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1083) **call_expression** `m_mapCLUB.find(dwID)`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1083) **init_declarator** `pos = m_mapCLUB.find(dwID)`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1084) **binary_expression** `pos==m_mapCLUB.end()`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1084) **call_expression** `m_mapCLUB.end()`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1084) **if_statement** `if ( pos==m_mapCLUB.end() )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1084) **return_statement** `return false;`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1086) **init_declarator** `cCLUB = (*pos).second`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1087) **call_expression** `m_mapCLUBNAME.find ( std::string(cCLUB.m_szName) )`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1087) **call_expression** `std::string(cCLUB.m_szName)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1087) **init_declarator** `pos_name = m_mapCLUBNAME.find ( std::string(cCLUB.m_szName) )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1088) **binary_expression** `pos_name!=m_mapCLUBNAME.end()`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1088) **call_expression** `m_mapCLUBNAME.end()`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1088) **call_expression** `m_mapCLUBNAME.erase ( pos_name )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1088) **if_statement** `if ( pos_name!=m_mapCLUBNAME.end() )`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1090) **call_expression** `m_mapCLUB.erase ( pos )`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1092) **return_statement** `return true;`


### GLClubMan::LoadFromDB — [L1095–1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1095-L1199)

`bool GLClubMan::LoadFromDB ( GLDBMan *pDBMan, bool bFieldServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1097) **if_statement** `if ( !pDBMan )`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1097) **return_statement** `return false;`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1097) **unary_expression** `!pDBMan`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1100) **init_declarator** `nRET(0)`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1102) **assignment_expression** `nRET = pDBMan->GetClubInfo ( vecClubInfo )`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1102) **call_expression** `pDBMan->GetClubInfo ( vecClubInfo )`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1103) **binary_expression** `nRET!=0`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1103) **if_statement** `if ( nRET!=0 )`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1105) **return_statement** `return false;`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1108) **binary_expression** `i<vecClubInfo.size()`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1108) **call_expression** `vecClubInfo.size()`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1108) **for_statement** `for ( DWORD i=0; i<vecClubInfo.size(); ++i )`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1108) **init_declarator** `i=0`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1108) **update_expression** `++i`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1110) **init_declarator** `&sClubInfo = vecClubInfo[i]`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1113) **call_expression** `sCLUB.SetInfo ( sClubInfo )`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1116) **assignment_expression** `nRET = pDBMan->GetClubMember ( sClubInfo.m_dwID, vecMEMBER )`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1116) **call_expression** `pDBMan->GetClubMember ( sClubInfo.m_dwID, vecMEMBER )`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1117) **binary_expression** `nRET!=0`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1117) **if_statement** `if ( nRET!=0 )`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1119) **continue_statement** `continue;`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1122) **binary_expression** `m<vecMEMBER.size()`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1122) **call_expression** `vecMEMBER.size()`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1122) **for_statement** `for ( DWORD m=0; m<vecMEMBER.size(); ++m )`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1122) **init_declarator** `m=0`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1122) **update_expression** `++m`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1124) **init_declarator** `&sMEMBER = vecMEMBER[m]`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1125) **call_expression** `sCLUB.AddMember ( sMEMBER.dwID, sMEMBER.m_szName, sMEMBER.m_dwFlags )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1128) **call_expression** `sCLUB.IsMemberFlgCDM( sMEMBER.dwID )`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1128) **if_statement** `if ( sCLUB.IsMemberFlgCDM( sMEMBER.dwID ) )`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1130) **call_expression** `sCLUB.m_listCDMMembers.push_back( sMEMBER.dwID )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1135) **binary_expression** `sCLUB.m_dwCDCertifior!=0`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1135) **if_statement** `if ( sCLUB.m_dwCDCertifior!=0 )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1137) **call_expression** `sCLUB.IsMember(sCLUB.m_dwCDCertifior)`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1137) **if_statement** `if ( !sCLUB.IsMember(sCLUB.m_dwCDCertifior) )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1137) **unary_expression** `!sCLUB.IsMember(sCLUB.m_dwCDCertifior)`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1139) **assignment_expression** `sCLUB.m_dwCDCertifior = 0`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1144) **assignment_expression** `nRET = pDBMan->GetClubBattleInfo ( sClubInfo.m_dwID, vecBATTLE )`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1144) **call_expression** `pDBMan->GetClubBattleInfo ( sClubInfo.m_dwID, vecBATTLE )`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1145) **binary_expression** `nRET!=0`
- [L1145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1145) **if_statement** `if ( nRET!=0 )`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1147) **continue_statement** `continue;`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1150) **binary_expression** `m<vecBATTLE.size()`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1150) **call_expression** `vecBATTLE.size()`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1150) **for_statement** `for ( DWORD m=0; m<vecBATTLE.size(); ++m )`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1150) **init_declarator** `m=0`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1150) **update_expression** `++m`
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1152) **init_declarator** `&sBATTLE = vecBATTLE[m]`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1153) **call_expression** `sCLUB.ADDBATTLECLUB ( sBATTLE )`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1158) **if_statement** `if( bFieldServer )`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1160) **assignment_expression** `sCLUB.m_lnIncomeMoney = 0`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1165) **call_expression** `AddClub ( sCLUB )`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1169) **call_expression** `InitClubBattle( bFieldServer )`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1173) **call_expression** `pDBMan->GetClubAlliance ( vecAlliance )`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1174) **binary_expression** `i<vecAlliance.size()`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1174) **call_expression** `vecAlliance.size()`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1174) **for_statement** `for ( size_t i=0; i<vecAlliance.size(); ++i )`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1174) **init_declarator** `i=0`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1174) **update_expression** `++i`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1176) **init_declarator** `&pairAlliance = vecAlliance[i]`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1178) **call_expression** `GetClub ( pairAlliance.first )`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1178) **init_declarator** `* pCLUB_A = GetClub ( pairAlliance.first )`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1179) **continue_statement** `continue;`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1179) **if_statement** `if ( !pCLUB_A )`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1179) **unary_expression** `!pCLUB_A`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1181) **call_expression** `GetClub ( pairAlliance.second )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1181) **init_declarator** `* pCLUB_B = GetClub ( pairAlliance.second )`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1182) **continue_statement** `continue;`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1182) **if_statement** `if ( !pCLUB_B )`
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1182) **unary_expression** `!pCLUB_B`
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1184) **assignment_expression** `pCLUB_A->m_dwAlliance = pairAlliance.first`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1185) **assignment_expression** `pCLUB_B->m_dwAlliance = pairAlliance.first`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1187) **assignment_expression** `pCLUB_B->m_dwAllianceBattleWin = pCLUB_A->m_dwAllianceBattleWin`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1188) **assignment_expression** `pCLUB_B->m_dwAllianceBattleLose = pCLUB_A->m_dwAllianceBattleLose`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1189) **assignment_expression** `pCLUB_B->m_dwAllianceBattleDraw = pCLUB_A->m_dwAllianceBattleDraw`
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1191) **call_expression** `pCLUB_A->AddAlliance ( pCLUB_A->m_dwAlliance, pCLUB_A->m_szName )`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1192) **call_expression** `pCLUB_A->AddAlliance ( pCLUB_B->m_dwID, pCLUB_B->m_szName )`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1196) **call_expression** `InitAllianceBattle ()`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1198) **return_statement** `return true;`


### GLClubMan::InitClubBattle — [L1202–1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1202-L1245)

`bool GLClubMan::InitClubBattle( bool bFieldServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1206) **call_expression** `m_mapCLUB.begin()`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1206) **init_declarator** `pos = m_mapCLUB.begin()`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1207) **call_expression** `m_mapCLUB.end()`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1207) **init_declarator** `end = m_mapCLUB.end()`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1208) **binary_expression** `pos!=end`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1208) **for_statement** `for ( ; pos!=end; ++pos )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1208) **update_expression** `++pos`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1210) **init_declarator** `&cCLUB = (*pos).second`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1212) **call_expression** `cCLUB.m_mapBattle.begin()`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1212) **init_declarator** `pos_B = cCLUB.m_mapBattle.begin()`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1213) **call_expression** `cCLUB.m_mapBattle.end()`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1213) **init_declarator** `end_B = cCLUB.m_mapBattle.end()`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1215) **binary_expression** `pos_B!=end_B`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1215) **for_statement** `for ( ; pos_B!=end_B; pos_B )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1217) **init_declarator** `&sClubBattle = (*pos_B).second`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1218) **assignment_expression** `del_B = pos_B++`
- [L1218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1218) **update_expression** `pos_B++`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1220) **call_expression** `GetClub( sClubBattle.m_dwCLUBID )`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1220) **init_declarator** `* pClub = GetClub( sClubBattle.m_dwCLUBID )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1221) **call_expression** `StringCchCopy( sClubBattle.m_szClubName, CHAR_SZNAME, pClub->m_szName )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1221) **if_statement** `if ( pClub )`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1223) **call_expression** `CTime::GetCurrentTime()`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1223) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1223) **init_declarator** `curTime = CTime::GetCurrentTime().GetTime()`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1226) **binary_expression** `sClubBattle.m_tEndTime < curTime`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1226) **if_statement** `if ( sClubBattle.m_tEndTime < curTime )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1228) **if_statement** `if ( bFieldServer )`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1230) **call_expression** `EndClubBattleField( cCLUB.m_dwID, sClubBattle.m_dwCLUBID )`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1234) **call_expression** `EndClubBattleAgent( cCLUB.m_dwID, sClubBattle.m_dwCLUBID )`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1237) **call_expression** `cCLUB.DELBATTLECLUB( (*del_B).first )`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1238) **call_expression** `GetClub( sClubBattle.m_dwCLUBID )`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1238) **init_declarator** `* pCLUB = GetClub( sClubBattle.m_dwCLUBID )`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1239) **call_expression** `pCLUB->DELBATTLECLUB( cCLUB.m_dwID )`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1239) **if_statement** `if ( pCLUB )`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1244) **return_statement** `return true;`


### GLClubMan::FrameMoveAgent — [L1247–1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1247-L1646)

`HRESULT GLClubMan::FrameMoveAgent( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1250) **call_expression** `GLAgentServer::GetInstance()`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1250) **init_declarator** `& cAgentServer = GLAgentServer::GetInstance()`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1253) **call_expression** `m_mapCLUB.begin()`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1253) **init_declarator** `pos = m_mapCLUB.begin()`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1254) **call_expression** `m_mapCLUB.end()`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1254) **init_declarator** `end = m_mapCLUB.end()`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1255) **binary_expression** `pos!=end`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1255) **for_statement** `for ( ; pos!=end; )`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1257) **init_declarator** `&cCLUB = (*pos).second`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1258) **assignment_expression** `del = pos++`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1258) **update_expression** `pos++`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1262) **init_declarator** `bCONFT_END(false)`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1267) **call_expression** `cCLUB.ISCONFTING()`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1267) **if_statement** `if ( cCLUB.ISCONFTING() )`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1269) **call_expression** `cCLUB.ISCONFT_LOSS()`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1269) **if_statement** `if ( cCLUB.ISCONFT_LOSS() )`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1271) **call_expression** `GetClub(cCLUB.m_dwconftCLUB)`
- [L1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1271) **init_declarator** `*pConftClub = GetClub(cCLUB.m_dwconftCLUB)`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1273) **if_statement** `if ( !pConftClub )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1273) **unary_expression** `!pConftClub`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1275) **assignment_expression** `emEND_A = EMCONFRONT_END_FAIL`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1276) **assignment_expression** `emEND_B = EMCONFRONT_END_FAIL`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1278) **call_expression** `pConftClub->ISCONFT_LOSS()`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1278) **if_statement** `if ( pConftClub->ISCONFT_LOSS() )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1280) **assignment_expression** `emEND_A = EMCONFRONT_END_CLOSS`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1281) **assignment_expression** `emEND_B = EMCONFRONT_END_CLOSS`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1284) **assignment_expression** `bCONFT_END = true`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1285) **assignment_expression** `strCLUB_A = cCLUB.m_szName`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1286) **assignment_expression** `strCLUB_B = pConftClub->m_szName`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1286) **if_statement** `if ( pConftClub )`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1292) **assignment_expression** `NetMsgFld.dwCLUB_A = cCLUB.m_dwID`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1293) **assignment_expression** `NetMsgFld.dwCLUB_B = cCLUB.m_dwconftCLUB`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1294) **assignment_expression** `NetMsgFld.emEND_A = emEND_A`
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1295) **assignment_expression** `NetMsgFld.emEND_B = emEND_B`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1296) **call_expression** `cAgentServer.SENDTOALLCHANNEL(&NetMsgFld)`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1299) **call_expression** `cCLUB.m_setConftCURRENT.begin()`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1299) **init_declarator** `conft_pos = cCLUB.m_setConftCURRENT.begin()`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1300) **call_expression** `cCLUB.m_setConftCURRENT.end()`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1300) **init_declarator** `conft_end = cCLUB.m_setConftCURRENT.end()`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1301) **binary_expression** `conft_pos!=conft_end`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1301) **for_statement** `for ( ; conft_pos!=conft_end; ++conft_pos )`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1301) **update_expression** `++conft_pos`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1303) **call_expression** `cAgentServer.GetCharID ( *conft_pos )`
- [L1303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1303) **init_declarator** `pMEMBER = cAgentServer.GetCharID ( *conft_pos )`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1304) **call_expression** `pMEMBER->ResetConfrontOk ()`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1304) **if_statement** `if ( pMEMBER )`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1308) **if_statement** `if ( pConftClub )`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1310) **call_expression** `pConftClub->m_setConftCURRENT.begin()`
- [L1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1310) **init_declarator** `conft_pos = pConftClub->m_setConftCURRENT.begin()`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1311) **call_expression** `pConftClub->m_setConftCURRENT.end()`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1311) **init_declarator** `conft_end = pConftClub->m_setConftCURRENT.end()`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1312) **binary_expression** `conft_pos!=conft_end`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1312) **for_statement** `for ( ; conft_pos!=conft_end; ++conft_pos )`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1312) **update_expression** `++conft_pos`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1314) **call_expression** `cAgentServer.GetCharID ( *conft_pos )`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1314) **init_declarator** `pMEMBER = cAgentServer.GetCharID ( *conft_pos )`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1315) **call_expression** `pMEMBER->ResetConfrontOk ()`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1315) **if_statement** `if ( pMEMBER )`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1319) **call_expression** `cCLUB.CLEARCONFT()`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1320) **call_expression** `pConftClub->CLEARCONFT()`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1320) **if_statement** `if ( pConftClub )`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1324) **assignment_expression** `cCLUB.m_fconftTIMER += fElapsedTime`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1325) **binary_expression** `cCLUB.m_fconftTIMER > GLCONST_CHAR::fCONFRONT_TIME`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1325) **if_statement** `if ( cCLUB.m_fconftTIMER > GLCONST_CHAR::fCONFRONT_TIME )`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1327) **call_expression** `GetClub(cCLUB.m_dwconftCLUB)`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1327) **init_declarator** `*pConftClub = GetClub(cCLUB.m_dwconftCLUB)`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1329) **assignment_expression** `emEND_A = (EMCONFRONT_END_CTIME)`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1330) **assignment_expression** `emEND_B = (EMCONFRONT_END_CTIME)`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1332) **assignment_expression** `bCONFT_END = true`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1333) **assignment_expression** `strCLUB_A = cCLUB.m_szName`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1334) **assignment_expression** `strCLUB_B = pConftClub->m_szName`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1334) **if_statement** `if ( pConftClub )`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1339) **assignment_expression** `NetMsgFld.dwCLUB_A = cCLUB.m_dwID`
- [L1340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1340) **assignment_expression** `NetMsgFld.dwCLUB_B = cCLUB.m_dwconftCLUB`
- [L1341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1341) **assignment_expression** `NetMsgFld.emEND_A = emEND_A`
- [L1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1342) **assignment_expression** `NetMsgFld.emEND_B = emEND_B`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1343) **call_expression** `cAgentServer.SENDTOALLCHANNEL(&NetMsgFld)`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1346) **call_expression** `cCLUB.m_setConftCURRENT.begin()`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1346) **init_declarator** `conft_pos = cCLUB.m_setConftCURRENT.begin()`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1347) **call_expression** `cCLUB.m_setConftCURRENT.end()`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1347) **init_declarator** `conft_end = cCLUB.m_setConftCURRENT.end()`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1348) **binary_expression** `conft_pos!=conft_end`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1348) **for_statement** `for ( ; conft_pos!=conft_end; ++conft_pos )`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1348) **update_expression** `++conft_pos`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1350) **call_expression** `cAgentServer.GetCharID ( *conft_pos )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1350) **init_declarator** `pMEMBER = cAgentServer.GetCharID ( *conft_pos )`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1351) **call_expression** `pMEMBER->ResetConfrontOk ()`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1351) **if_statement** `if ( pMEMBER )`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1355) **if_statement** `if ( pConftClub )`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1357) **call_expression** `pConftClub->m_setConftCURRENT.begin()`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1357) **init_declarator** `conft_pos = pConftClub->m_setConftCURRENT.begin()`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1358) **call_expression** `pConftClub->m_setConftCURRENT.end()`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1358) **init_declarator** `conft_end = pConftClub->m_setConftCURRENT.end()`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1359) **binary_expression** `conft_pos!=conft_end`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1359) **for_statement** `for ( ; conft_pos!=conft_end; ++conft_pos )`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1359) **update_expression** `++conft_pos`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1361) **call_expression** `cAgentServer.GetCharID ( *conft_pos )`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1361) **init_declarator** `pMEMBER = cAgentServer.GetCharID ( *conft_pos )`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1362) **call_expression** `pMEMBER->ResetConfrontOk ()`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1362) **if_statement** `if ( pMEMBER )`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1366) **call_expression** `cCLUB.CLEARCONFT()`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1367) **call_expression** `pConftClub->CLEARCONFT()`
- [L1367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1367) **if_statement** `if ( pConftClub )`
- [L1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1370) **if_statement** `if ( bCONFT_END )`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1375) **call_expression** `cAgentServer.GetCharID ( cCLUB.m_dwMasterID )`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1375) **init_declarator** `pCHAR_MASTER = cAgentServer.GetCharID ( cCLUB.m_dwMasterID )`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1376) **assignment_expression** `strCUR_MAP = cAgentServer.GetMapName ( pCHAR_MASTER->m_sCurMapID )`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1376) **call_expression** `cAgentServer.GetMapName ( pCHAR_MASTER->m_sCurMapID )`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1376) **if_statement** `if ( pCHAR_MASTER )`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1378) **binary_expression** `emEND_B==EMCONFRONT_END_CWIN`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1378) **if_statement** `if ( emEND_B==EMCONFRONT_END_CWIN )`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1383) **call_expression** `StringCchCopy ( NetMsgConftEndCwin.szMapName, CHAR_SZNAME, strCUR_MAP.c_str() )`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1383) **call_expression** `strCUR_MAP.c_str()`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1384) **call_expression** `StringCchCopy ( NetMsgConftEndCwin.szGuild1, CHAR_SZNAME, strCLUB_B.c_str() )`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1384) **call_expression** `strCLUB_B.c_str()`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1385) **call_expression** `StringCchCopy ( NetMsgConftEndCwin.szGuild2, CHAR_SZNAME, strCLUB_A.c_str() )`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1385) **call_expression** `strCLUB_A.c_str()`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1386) **call_expression** `StringCchCopy ( NetMsgConftEndCwin.szWinner, CHAR_SZNAME, strCLUB_B.c_str() )`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1386) **call_expression** `strCLUB_B.c_str()`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1387) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgConftEndCwin )`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1394) **call_expression** `StringCchCopy ( NetMsgConftEndCDrawn.szMapName, CHAR_SZNAME, strCUR_MAP.c_str() )`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1394) **call_expression** `strCUR_MAP.c_str()`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1395) **call_expression** `StringCchCopy ( NetMsgConftEndCDrawn.szGuild1, CHAR_SZNAME, strCLUB_A.c_str() )`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1395) **call_expression** `strCLUB_A.c_str()`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1396) **call_expression** `StringCchCopy ( NetMsgConftEndCDrawn.szGuild2, CHAR_SZNAME, strCLUB_B.c_str() )`
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1396) **call_expression** `strCLUB_B.c_str()`
- [L1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1397) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgConftEndCDrawn )`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1406) **if_statement** `if ( GLCONST_CHAR::bCLUB_BATTLE )`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1409) **binary_expression** `cCLUB.GetBattleNum() > 0`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1409) **call_expression** `cCLUB.GetBattleNum()`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1409) **if_statement** `if ( cCLUB.GetBattleNum() > 0 )`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1412) **call_expression** `cCLUB.m_mapBattle.begin()`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1412) **init_declarator** `pos = cCLUB.m_mapBattle.begin()`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1413) **call_expression** `cCLUB.m_mapBattle.end()`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1413) **init_declarator** `end = cCLUB.m_mapBattle.end()`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1414) **binary_expression** `pos!=end`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1414) **for_statement** `for ( ; pos!=end; )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1416) **init_declarator** `&sClubBattle = (*pos).second`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1417) **assignment_expression** `del = pos++`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1417) **update_expression** `pos++`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1419) **call_expression** `CTime::GetCurrentTime()`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1419) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1419) **init_declarator** `curTime = CTime::GetCurrentTime().GetTime()`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1422) **binary_expression** `sClubBattle.m_tEndTime < curTime`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1422) **if_statement** `if ( sClubBattle.m_tEndTime < curTime )`
- [L1424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1424) **init_declarator** `dwClubID = CLUB_NULL`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1426) **if_statement** `if ( sClubBattle.m_bAlliance )`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1428) **assignment_expression** `dwClubID = cCLUB.m_dwAlliance`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1430) **call_expression** `DelAllianceBattle( dwClubID, sClubBattle.m_dwCLUBID )`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1434) **call_expression** `cCLUB.DELBATTLECLUB( (*del).first )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1435) **call_expression** `GetClub( sClubBattle.m_dwCLUBID )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1435) **init_declarator** `* pCLUB = GetClub( sClubBattle.m_dwCLUBID )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1436) **call_expression** `pCLUB->DELBATTLECLUB( cCLUB.m_dwID )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1436) **if_statement** `if ( pCLUB )`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1437) **assignment_expression** `dwClubID = cCLUB.m_dwID`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1441) **assignment_expression** `sClubBattleDel.m_sClubBattle = sClubBattle`
- [L1443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1443) **assignment_expression** `cCLUB.m_mapBattleDel[sClubBattle.m_dwCLUBID] = sClubBattleDel`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1446) **assignment_expression** `NetMsg.dwClubID_A = dwClubID`
- [L1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1447) **assignment_expression** `NetMsg.dwClubID_B = sClubBattle.m_dwCLUBID`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1449) **call_expression** `cAgentServer.SENDTOALLCHANNEL ( &NetMsg )`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1455) **binary_expression** `cCLUB.GetBattleDelNum() > 0`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1455) **call_expression** `cCLUB.GetBattleDelNum()`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1455) **if_statement** `if ( cCLUB.GetBattleDelNum() > 0 )`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1458) **call_expression** `cCLUB.m_mapBattleDel.begin()`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1458) **init_declarator** `pos = cCLUB.m_mapBattleDel.begin()`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1459) **call_expression** `cCLUB.m_mapBattleDel.end()`
- [L1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1459) **init_declarator** `end = cCLUB.m_mapBattleDel.end()`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1461) **binary_expression** `pos!=end`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1461) **for_statement** `for ( ; pos!=end; )`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1463) **init_declarator** `&sClubBattleDel = (*pos).second`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1464) **assignment_expression** `del = pos++`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1464) **update_expression** `pos++`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1467) **if_statement** `if ( sClubBattleDel.m_bIsComplated )`
- [L1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1469) **if_statement** `if ( sClubBattleDel.m_sClubBattle.m_bAlliance )`
- [L1471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1471) **call_expression** `EndAllianceBattle( cCLUB.m_dwID, sClubBattleDel.m_sClubBattle.m_dwCLUBID )`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1475) **call_expression** `EndClubBattle( cCLUB.m_dwID, sClubBattleDel.m_sClubBattle.m_dwCLUBID )`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1477) **call_expression** `cCLUB.m_mapBattleDel.erase(del)`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1484) **assignment_expression** `cCLUB.m_fTIMER_BATTLE += fElapsedTime`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1486) **binary_expression** `cCLUB.m_fTIMER_BATTLE > 300.0f`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1486) **if_statement** `if ( cCLUB.m_fTIMER_BATTLE > 300.0f )`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1489) **assignment_expression** `cCLUB.m_fTIMER_BATTLE = seqrandom::getpercent() / 10.0f`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1489) **binary_expression** `seqrandom::getpercent() / 10.0f`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1489) **call_expression** `seqrandom::getpercent()`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1492) **binary_expression** `cCLUB.GetBattleNum() > 0`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1492) **call_expression** `cCLUB.GetBattleNum()`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1492) **if_statement** `if ( cCLUB.GetBattleNum() > 0 )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1494) **call_expression** `cCLUB.m_mapBattle.begin()`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1494) **init_declarator** `pos = cCLUB.m_mapBattle.begin()`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1495) **call_expression** `cCLUB.m_mapBattle.end()`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1495) **init_declarator** `end = cCLUB.m_mapBattle.end()`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1496) **binary_expression** `pos!=end`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1496) **for_statement** `for ( ; pos!=end; pos++ )`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1496) **update_expression** `pos++`
- [L1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1498) **init_declarator** `&sClubBattle = (*pos).second`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1501) **if_statement** `if ( sClubBattle.m_bKillUpdate )`
- [L1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1505) **assignment_expression** `NetMsg.dwBattleClubID = sClubBattle.m_dwCLUBID`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1506) **assignment_expression** `NetMsg.wKillPoint = sClubBattle.m_wKillPoint`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1507) **assignment_expression** `NetMsg.wDeathPoint = sClubBattle.m_wDeathPoint`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1509) **call_expression** `cAgentServer.SENDTOCLUBCLIENT ( cCLUB.m_dwID, &NetMsg )`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1513) **assignment_expression** `NetMsgFld.dwClubID = cCLUB.m_dwID`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1514) **assignment_expression** `NetMsgFld.dwBattleClubID = sClubBattle.m_dwCLUBID`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1515) **assignment_expression** `NetMsgFld.wKillPoint = sClubBattle.m_wKillPoint`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1516) **assignment_expression** `NetMsgFld.wDeathPoint = sClubBattle.m_wDeathPoint`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1518) **call_expression** `cAgentServer.SENDTOALLCHANNEL( &NetMsgFld )`
- [L1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1520) **assignment_expression** `sClubBattle.m_bKillUpdate = false`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1533) **call_expression** `cCLUB.m_mapBattleReady.begin()`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1533) **init_declarator** `pos = cCLUB.m_mapBattleReady.begin()`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1534) **call_expression** `cCLUB.m_mapBattleReady.end()`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1534) **init_declarator** `end = cCLUB.m_mapBattleReady.end()`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1537) **binary_expression** `pos!=end`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1537) **for_statement** `for ( ; pos!=end; )`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1539) **init_declarator** `& sClubBattle = (*pos).second`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1540) **assignment_expression** `del = pos++`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1540) **update_expression** `pos++`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1542) **binary_expression** `cCurTime > sClubBattle.m_tStartTime`
- [L1542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1542) **if_statement** `if ( cCurTime > sClubBattle.m_tStartTime )`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1545) **call_expression** `cAgentServer.StartClubBattle( cCLUB.m_dwID, sClubBattle )`
- [L1546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1546) **call_expression** `cCLUB.m_mapBattleReady.erase( del )`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1554) **call_expression** `cCLUB.CheckDissolution()`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1554) **continue_statement** `continue;`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1554) **if_statement** `if ( !cCLUB.CheckDissolution() )`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1554) **unary_expression** `!cCLUB.CheckDissolution()`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1558) **call_expression** `cCLUB.ISCONFTING()`
- [L1558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1558) **if_statement** `if ( cCLUB.ISCONFTING() )`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1560) **call_expression** `GetClub(cCLUB.m_dwconftCLUB)`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1560) **init_declarator** `*pConftClub = GetClub(cCLUB.m_dwconftCLUB)`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1562) **assignment_expression** `emEND_A = (EMCONFRONT_END_FAIL)`
- [L1563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1563) **assignment_expression** `emEND_B = (EMCONFRONT_END_FAIL)`
- [L1568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1568) **assignment_expression** `NetMsgFld.dwCLUB_A = cCLUB.m_dwID`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1569) **assignment_expression** `NetMsgFld.dwCLUB_B = cCLUB.m_dwconftCLUB`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1570) **assignment_expression** `NetMsgFld.emEND_A = emEND_A`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1571) **assignment_expression** `NetMsgFld.emEND_B = emEND_B`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1572) **call_expression** `cAgentServer.SENDTOALLCHANNEL(&NetMsgFld)`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1574) **call_expression** `cCLUB.CLEARCONFT()`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1575) **call_expression** `pConftClub->CLEARCONFT()`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1575) **if_statement** `if ( pConftClub )`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1580) **call_expression** `cAgentServer.GetCharID ( cCLUB.m_dwMasterID )`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1580) **init_declarator** `pCHAR_MASTER = cAgentServer.GetCharID ( cCLUB.m_dwMasterID )`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1581) **assignment_expression** `strCUR_MAP = cAgentServer.GetMapName ( pCHAR_MASTER->m_sCurMapID )`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1581) **call_expression** `cAgentServer.GetMapName ( pCHAR_MASTER->m_sCurMapID )`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1581) **if_statement** `if ( pCHAR_MASTER )`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1590) **call_expression** `StringCchCopy ( NetMsgCbOvrDraw.szMapName, CHAR_SZNAME, strCUR_MAP.c_str() )`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1590) **call_expression** `strCUR_MAP.c_str()`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1591) **call_expression** `StringCchCopy ( NetMsgCbOvrDraw.szGuild1, CHAR_SZNAME, strCLUB_A.c_str() )`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1591) **call_expression** `strCLUB_A.c_str()`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1592) **call_expression** `StringCchCopy ( NetMsgCbOvrDraw.szGuild2, CHAR_SZNAME, strCLUB_B.c_str() )`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1592) **call_expression** `strCLUB_B.c_str()`
- [L1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1593) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgCbOvrDraw )`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1596) **call_expression** `cAgentServer.GetCharID ( cCLUB.m_dwMasterID )`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1596) **init_declarator** `pCHAR = cAgentServer.GetCharID ( cCLUB.m_dwMasterID )`
- [L1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1597) **if_statement** `if ( pCHAR )`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1600) **assignment_expression** `pCHAR->m_dwGuild = CLUB_NULL`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1604) **call_expression** `cCLUB.m_mapMembers.begin()`
- [L1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1604) **init_declarator** `pos = cCLUB.m_mapMembers.begin()`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1605) **call_expression** `cCLUB.m_mapMembers.end()`
- [L1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1605) **init_declarator** `end = cCLUB.m_mapMembers.end()`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1606) **binary_expression** `pos!=end`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1606) **for_statement** `for ( ; pos!=end; ++pos )`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1606) **update_expression** `++pos`
- [L1608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1608) **init_declarator** `&cMEMBER = (*pos).second`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1609) **call_expression** `cAgentServer.GetCharID ( cMEMBER.dwID )`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1609) **init_declarator** `pMember = cAgentServer.GetCharID ( cMEMBER.dwID )`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1610) **continue_statement** `continue;`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1610) **if_statement** `if ( !pMember )`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1610) **unary_expression** `!pMember`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1613) **assignment_expression** `pMember->m_dwGuild = CLUB_NULL`
- [L1618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1618) **call_expression** `GLITEMLMT::GetInstance()`
- [L1618–1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1618-L1627) **call_expression** `GLITEMLMT::GetInstance().ReqAction ( cCLUB.m_dwMasterID, // 당사자. EMLOGACT_CLUB_DELETE, // 행위. ID_CLUB, cCLUB.m_dwID, // 상대방. 0, // exp 0, // bright 0, // life 0 // money )`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1632) **assignment_expression** `NetMsgFld.dwClubID = cCLUB.m_dwID`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1633) **call_expression** `cAgentServer.SENDTOALLCHANNEL ( &NetMsgFld )`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1637) **init_declarator** `*pDbAction = new CDeleteClub(cCLUB.m_dwID,cCLUB.m_dwMasterID)`
- [L1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1637) **new_expression** `new CDeleteClub(cCLUB.m_dwID,cCLUB.m_dwMasterID)`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1638) **call_expression** `cAgentServer.GetDBMan()`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1638) **call_expression** `cAgentServer.GetDBMan()->AddJob ( pDbAction )`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1642) **call_expression** `DelClub ( (*del).first )`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1645) **return_statement** `return S_OK;`


### GLClubMan::FrameMoveField — [L1648–1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1648-L1759)

`HRESULT GLClubMan::FrameMoveField( float fTime, float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1654) **call_expression** `GLGaeaServer::GetInstance()`
- [L1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1654) **init_declarator** `& cGaeaServer = GLGaeaServer::GetInstance()`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1656) **call_expression** `m_mapCLUB.begin()`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1656) **init_declarator** `pos = m_mapCLUB.begin()`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1657) **call_expression** `m_mapCLUB.end()`
- [L1657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1657) **init_declarator** `end = m_mapCLUB.end()`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1658) **binary_expression** `pos!=end`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1658) **for_statement** `for ( ; pos!=end; ++pos )`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1658) **update_expression** `++pos`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1660) **init_declarator** `&cCLUB = (*pos).second`
- [L1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1663) **assignment_expression** `cCLUB.m_fTIMER_MONEY += fElapsedTime`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1666) **binary_expression** `cCLUB.m_fTIMER_MONEY < 0`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1666) **binary_expression** `cCLUB.m_fTIMER_MONEY > 1800`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1666) **binary_expression** `cCLUB.m_fTIMER_MONEY > 1800 \|\| cCLUB.m_fTIMER_MONEY < 0`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1666) **if_statement** `if ( cCLUB.m_fTIMER_MONEY > 1800 \|\| cCLUB.m_fTIMER_MONEY < 0 )`
- [L1668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1668) **assignment_expression** `cCLUB.m_fTIMER_MONEY = 0.0f`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1670) **binary_expression** `cCLUB.m_lnIncomeMoney > 0`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1670) **if_statement** `if ( cCLUB.m_lnIncomeMoney > 0 )`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1673) **assignment_expression** `NetMsgAgt.dwID = cCLUB.m_dwID`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1674) **assignment_expression** `NetMsgAgt.lnMoney = cCLUB.m_lnIncomeMoney`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1675) **call_expression** `cGaeaServer.SENDTOAGENT ( &NetMsgAgt )`
- [L1677–1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1677-L1678) **call_expression** `CDebugSet::ToFile ( "<string>", "<string>", cCLUB.m_dwID, cCLUB.m_lnIncomeMoney, cCLUB.m_fTIMER_MONEY )`
- [L1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1680) **assignment_expression** `cCLUB.m_lnIncomeMoney = 0`
- [L1684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1684) **assignment_expression** `cCLUB.m_fTIMER_POS += fElapsedTime`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1685) **binary_expression** `cCLUB.m_fTIMER_POS > 10.0f`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1685) **if_statement** `if ( cCLUB.m_fTIMER_POS > 10.0f )`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1688) **assignment_expression** `cCLUB.m_fTIMER_POS = seqrandom::getpercent() / 20.0f`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1688) **binary_expression** `seqrandom::getpercent() / 20.0f`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1688) **call_expression** `seqrandom::getpercent()`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1689) **call_expression** `NetMsgPos.RESET()`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1691) **call_expression** `cCLUB.m_mapMembers.begin ()`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1691) **init_declarator** `mem_pos = cCLUB.m_mapMembers.begin ()`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1692) **call_expression** `cCLUB.m_mapMembers.end ()`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1692) **init_declarator** `mem_end = cCLUB.m_mapMembers.end ()`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1693) **binary_expression** `mem_pos!=mem_end`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1693) **for_statement** `for ( ; mem_pos!=mem_end; ++mem_pos )`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1693) **update_expression** `++mem_pos`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1695) **call_expression** `cGaeaServer.GetCharID ( (*mem_pos).first )`
- [L1695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1695) **init_declarator** `pCHAR = cGaeaServer.GetCharID ( (*mem_pos).first )`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1696) **if_statement** `if ( pCHAR )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1698) **call_expression** `D3DXVECTOR2(pCHAR->m_vPos.x,pCHAR->m_vPos.z)`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1698) **call_expression** `NetMsgPos.ADD ( pCHAR->m_dwCharID, D3DXVECTOR2(pCHAR->m_vPos.x,pCHAR->m_vPos.z) )`
- [L1698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1698) **init_declarator** `bOK = NetMsgPos.ADD ( pCHAR->m_dwCharID, D3DXVECTOR2(pCHAR->m_vPos.x,pCHAR->m_vPos.z) )`
- [L1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1699) **if_statement** `if ( !bOK )`
- [L1699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1699) **unary_expression** `!bOK`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1701) **call_expression** `cGaeaServer.SENDTOCLUBCLIENT ( cCLUB.m_dwID, &NetMsgPos )`
- [L1703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1703) **call_expression** `NetMsgPos.RESET()`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1704) **call_expression** `D3DXVECTOR2(pCHAR->m_vPos.x,pCHAR->m_vPos.z)`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1704) **call_expression** `NetMsgPos.ADD ( pCHAR->m_dwCharID, D3DXVECTOR2(pCHAR->m_vPos.x,pCHAR->m_vPos.z) )`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1709) **binary_expression** `NetMsgPos.dwNumber > 0`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1709) **if_statement** `if ( NetMsgPos.dwNumber > 0 )`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1711) **call_expression** `cGaeaServer.SENDTOCLUBCLIENT ( cCLUB.m_dwID, &NetMsgPos )`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1715) **if_statement** `if ( GLCONST_CHAR::bCLUB_BATTLE )`
- [L1718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1718) **assignment_expression** `cCLUB.m_fTIMER_BATTLE += fElapsedTime`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1719) **binary_expression** `cCLUB.m_fTIMER_BATTLE > 300.0f`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1719) **if_statement** `if ( cCLUB.m_fTIMER_BATTLE > 300.0f )`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1722) **assignment_expression** `cCLUB.m_fTIMER_BATTLE = seqrandom::getpercent() / 20.0f`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1722) **binary_expression** `seqrandom::getpercent() / 20.0f`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1722) **call_expression** `seqrandom::getpercent()`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1725) **binary_expression** `cCLUB.GetBattleNum() > 0`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1725) **call_expression** `cCLUB.GetBattleNum()`
- [L1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1725) **if_statement** `if ( cCLUB.GetBattleNum() > 0 )`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1727) **call_expression** `cCLUB.m_mapBattle.begin()`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1727) **init_declarator** `pos_B = cCLUB.m_mapBattle.begin()`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1728) **call_expression** `cCLUB.m_mapBattle.end()`
- [L1728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1728) **init_declarator** `end_B = cCLUB.m_mapBattle.end()`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1729) **binary_expression** `pos_B!=end_B`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1729) **for_statement** `for ( ; pos_B!=end_B; pos_B++ )`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1729) **update_expression** `pos_B++`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1731) **init_declarator** `&sClubBattle = (*pos_B).second`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1734) **if_statement** `if ( sClubBattle.m_bKillUpdate )`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1737) **assignment_expression** `NetMsgAgt.dwClubID = cCLUB.m_dwID`
- [L1738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1738) **assignment_expression** `NetMsgAgt.dwBattleClubID = sClubBattle.m_dwCLUBID`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1739) **assignment_expression** `NetMsgAgt.wKillPoint = sClubBattle.m_wKillPointTemp`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1740) **assignment_expression** `NetMsgAgt.wDeathPoint = sClubBattle.m_wDeathPointTemp`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1742) **assignment_expression** `sClubBattle.m_wKillPointDB += sClubBattle.m_wKillPointTemp`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1743) **assignment_expression** `sClubBattle.m_wDeathPointDB += sClubBattle.m_wDeathPointTemp`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1745) **assignment_expression** `sClubBattle.m_wKillPointTemp = 0`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1746) **assignment_expression** `sClubBattle.m_wDeathPointTemp = 0`
- [L1747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1747) **assignment_expression** `sClubBattle.m_bKillUpdate = false`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1749) **call_expression** `cGaeaServer.SENDTOAGENT( &NetMsgAgt )`
- [L1758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1758) **return_statement** `return S_OK;`


### GLClubMan::EndClubBattle — [L1761–1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1761-L1902)

`HRESULT GLClubMan::EndClubBattle( DWORD dwClubID_P, DWORD dwClubID_S )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1765) **call_expression** `GLAgentServer::GetInstance()`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1765) **init_declarator** `& cAgentServer = GLAgentServer::GetInstance()`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1775) **call_expression** `GetClub( dwClubID_P )`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1775) **init_declarator** `* pClub_P = GetClub( dwClubID_P )`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1776) **if_statement** `if ( !pClub_P )`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1776) **return_statement** `return E_FAIL;`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1776) **unary_expression** `!pClub_P`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1778) **call_expression** `GetClub( dwClubID_S )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1778) **init_declarator** `* pClub_S = GetClub( dwClubID_S )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1779) **if_statement** `if ( !pClub_S )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1779) **return_statement** `return E_FAIL;`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1779) **unary_expression** `!pClub_S`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1781) **call_expression** `pClub_P->GetClubBattleDel( dwClubID_S )`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1781) **init_declarator** `* pClubBattleDel = pClub_P->GetClubBattleDel( dwClubID_S )`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1782) **if_statement** `if ( !pClubBattleDel )`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1782) **return_statement** `return E_FAIL;`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1782) **unary_expression** `!pClubBattleDel`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1783) **init_declarator** `& sClubBattle = pClubBattleDel->m_sClubBattle`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1785) **binary_expression** `sClubBattle.m_wKillPoint == sClubBattle.m_wDeathPoint`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1785) **if_statement** `if ( sClubBattle.m_wKillPoint == sClubBattle.m_wDeathPoint )`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1787) **assignment_expression** `NetMsg.emFB = EMCLUB_BATTLE_OVER_DRAW`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1788) **assignment_expression** `NetMsg.dwWinClubID = pClub_P->m_dwID`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1789) **assignment_expression** `NetMsg.dwLoseClubID = sClubBattle.m_dwCLUBID`
- [L1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1791) **assignment_expression** `NetMsgCltA.emFB = EMCLUB_BATTLE_OVER_DRAW`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1792) **assignment_expression** `NetMsgCltB.emFB = EMCLUB_BATTLE_OVER_DRAW`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1793) **assignment_expression** `EnumA = GLCLUBBATTLE::CLUB_BATTLE_DRAW`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1794) **assignment_expression** `EnumB = GLCLUBBATTLE::CLUB_BATTLE_DRAW`
- [L1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1797) **call_expression** `StringCchCopy ( NetMsgCbOvrDraw.szGuild1, CHAR_SZNAME, pClub_P->m_szName )`
- [L1798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1798) **call_expression** `StringCchCopy ( NetMsgCbOvrDraw.szGuild2, CHAR_SZNAME, sClubBattle.m_szClubName )`
- [L1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1799) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgCbOvrDraw )`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1802) **update_expression** `pClub_P->m_dwBattleDraw++`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1803) **update_expression** `pClub_S->m_dwBattleDraw++`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1805) **binary_expression** `sClubBattle.m_wKillPoint > sClubBattle.m_wDeathPoint`
- [L1805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1805) **if_statement** `if ( sClubBattle.m_wKillPoint > sClubBattle.m_wDeathPoint )`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1807) **assignment_expression** `NetMsg.emFB = EMCLUB_BATTLE_OVER_WIN`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1808) **assignment_expression** `NetMsg.dwWinClubID = pClub_P->m_dwID`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1809) **assignment_expression** `NetMsg.dwLoseClubID = sClubBattle.m_dwCLUBID`
- [L1811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1811) **assignment_expression** `NetMsgCltA.emFB = EMCLUB_BATTLE_OVER_WIN`
- [L1812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1812) **assignment_expression** `NetMsgCltB.emFB = EMCLUB_BATTLE_OVER_LOSE`
- [L1813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1813) **assignment_expression** `EnumA = GLCLUBBATTLE::CLUB_BATTLE_WIN`
- [L1814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1814) **assignment_expression** `EnumB = GLCLUBBATTLE::CLUB_BATTLE_LOSE`
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1817) **call_expression** `StringCchCopy ( NetMsgCbOvrWin1.szGuild1, CHAR_SZNAME, pClub_P->m_szName )`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1818) **call_expression** `StringCchCopy ( NetMsgCbOvrWin1.szGuild2, CHAR_SZNAME, sClubBattle.m_szClubName )`
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1819) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgCbOvrWin1 )`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1821) **update_expression** `pClub_P->m_dwBattleWin++`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1822) **update_expression** `pClub_S->m_dwBattleLose++`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1826) **assignment_expression** `NetMsg.emFB = EMCLUB_BATTLE_OVER_WIN`
- [L1827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1827) **assignment_expression** `NetMsg.dwWinClubID = sClubBattle.m_dwCLUBID`
- [L1828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1828) **assignment_expression** `NetMsg.dwLoseClubID = pClub_P->m_dwID`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1830) **assignment_expression** `NetMsgCltA.emFB = EMCLUB_BATTLE_OVER_LOSE`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1831) **assignment_expression** `NetMsgCltB.emFB = EMCLUB_BATTLE_OVER_WIN`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1832) **assignment_expression** `EnumA = GLCLUBBATTLE::CLUB_BATTLE_LOSE`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1833) **assignment_expression** `EnumB = GLCLUBBATTLE::CLUB_BATTLE_WIN`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1836) **call_expression** `StringCchCopy ( NetMsgCbOvrWin2.szGuild1, CHAR_SZNAME, sClubBattle.m_szClubName )`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1837) **call_expression** `StringCchCopy ( NetMsgCbOvrWin2.szGuild2, CHAR_SZNAME, pClub_P->m_szName )`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1838) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgCbOvrWin2 )`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1840) **update_expression** `pClub_P->m_dwBattleLose++`
- [L1841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1841) **update_expression** `pClub_S->m_dwBattleWin++`
- [L1844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1844) **assignment_expression** `NetMsgCltA.dwClubID = sClubBattle.m_dwCLUBID`
- [L1845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1845) **assignment_expression** `NetMsgCltA.wKillPoint = sClubBattle.m_wKillPoint`
- [L1846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1846) **assignment_expression** `NetMsgCltA.wDeathPoint = sClubBattle.m_wDeathPoint`
- [L1848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1848) **assignment_expression** `NetMsgCltB.dwClubID = pClub_P->m_dwID`
- [L1849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1849) **assignment_expression** `NetMsgCltB.wKillPoint = sClubBattle.m_wDeathPoint`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1850) **assignment_expression** `NetMsgCltB.wDeathPoint = sClubBattle.m_wKillPoint`
- [L1852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1852) **call_expression** `cAgentServer.SENDTOALLCHANNEL ( &NetMsg )`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1854) **call_expression** `cAgentServer.SENDTOCLUBCLIENT ( pClub_P->m_dwID, &NetMsgCltA )`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1855) **call_expression** `cAgentServer.SENDTOCLUBCLIENT ( sClubBattle.m_dwCLUBID, &NetMsgCltB )`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1858) **call_expression** `StringCchCopy ( NetMsgBattleResult1.szString1, CHAR_SZNAME, pClub_P->m_szName )`
- [L1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1859) **assignment_expression** `NetMsgBattleResult1.dwWin = pClub_P->m_dwBattleWin`
- [L1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1860) **assignment_expression** `NetMsgBattleResult1.dwLose = pClub_P->m_dwBattleLose`
- [L1861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1861) **assignment_expression** `NetMsgBattleResult1.dwDraw = pClub_P->m_dwBattleDraw`
- [L1862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1862) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgBattleResult1 )`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1865) **call_expression** `StringCchCopy ( NetMsgBattleResult2.szString1, CHAR_SZNAME, pClub_S->m_szName )`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1866) **assignment_expression** `NetMsgBattleResult2.dwWin = pClub_S->m_dwBattleWin`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1867) **assignment_expression** `NetMsgBattleResult2.dwLose = pClub_S->m_dwBattleLose`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1868) **assignment_expression** `NetMsgBattleResult2.dwDraw = pClub_S->m_dwBattleDraw`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1869) **call_expression** `cAgentServer.SENDTOALLCLIENT ( &NetMsgBattleResult2 )`
- [L1889–1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1889-L1890) **init_declarator** `*pDbActionA = new CEndClubBattle ( pClub_P->m_dwID, sClubBattle.m_dwCLUBID, EnumA, sClubBattle.m_wKillPoint, sClubBattle.m_wDeathPoint, sClubBattle.m_bAlliance )`
- [L1889–1890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1889-L1890) **new_expression** `new CEndClubBattle ( pClub_P->m_dwID, sClubBattle.m_dwCLUBID, EnumA, sClubBattle.m_wKillPoint, sClubBattle.m_wDeathPoint, sClubBattle.m_bAlliance )`
- [L1891–1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1891-L1892) **init_declarator** `*pDbActionB = new CEndClubBattle ( sClubBattle.m_dwCLUBID, pClub_P->m_dwID, EnumB, sClubBattle.m_wDeathPoint, sClubBattle.m_wKillPoint, sClubBattle.m_bAlliance )`
- [L1891–1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1891-L1892) **new_expression** `new CEndClubBattle ( sClubBattle.m_dwCLUBID, pClub_P->m_dwID, EnumB, sClubBattle.m_wDeathPoint, sClubBattle.m_wKillPoint, sClubBattle.m_bAlliance )`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1894) **call_expression** `GLAgentServer::GetInstance()`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1894) **call_expression** `GLAgentServer::GetInstance().GetDBMan()`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1894) **init_declarator** `* pDbMan = GLAgentServer::GetInstance().GetDBMan()`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1895) **if_statement** `if ( pDbMan )`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1897) **call_expression** `pDbMan->AddJob ( pDbActionA )`
- [L1898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1898) **call_expression** `pDbMan->AddJob ( pDbActionB )`
- [L1901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1901) **return_statement** `return S_OK;`


### GLClubMan::EndAllianceBattle — [L1904–2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1904-L2073)

`HRESULT GLClubMan::EndAllianceBattle ( DWORD dwClubID_P, DWORD dwClubID_S )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1906) **call_expression** `GLAgentServer::GetInstance()`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1906) **init_declarator** `& cAgentServer = GLAgentServer::GetInstance()`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1916) **call_expression** `GetClub( dwClubID_P )`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1916) **init_declarator** `* pClub_P = GetClub( dwClubID_P )`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1917) **if_statement** `if ( !pClub_P )`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1917) **return_statement** `return E_FAIL;`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1917) **unary_expression** `!pClub_P`
- [L1919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1919) **call_expression** `GetClub( dwClubID_S )`
- [L1919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1919) **init_declarator** `* pClub_S = GetClub( dwClubID_S )`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1920) **if_statement** `if ( !pClub_S )`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1920) **return_statement** `return E_FAIL;`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1920) **unary_expression** `!pClub_S`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1922) **call_expression** `pClub_P->GetClubBattleDel( dwClubID_S )`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1922) **init_declarator** `* pClubBattleDel = pClub_P->GetClubBattleDel( dwClubID_S )`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1923) **if_statement** `if ( !pClubBattleDel )`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1923) **return_statement** `return E_FAIL;`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1923) **unary_expression** `!pClubBattleDel`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1924) **init_declarator** `& sClubBattle = pClubBattleDel->m_sClubBattle`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1926) **binary_expression** `sClubBattle.m_wKillPoint == sClubBattle.m_wDeathPoint`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1926) **if_statement** `if ( sClubBattle.m_wKillPoint == sClubBattle.m_wDeathPoint )`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1928) **assignment_expression** `NetMsg.emFB = EMCLUB_BATTLE_OVER_DRAW`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1929) **assignment_expression** `NetMsg.dwWinClubID = pClub_P->m_dwID`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1930) **assignment_expression** `NetMsg.dwLoseClubID = sClubBattle.m_dwCLUBID`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1932) **assignment_expression** `NetMsgCltA.emFB = EMCLUB_BATTLE_OVER_DRAW`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1933) **assignment_expression** `NetMsgCltB.emFB = EMCLUB_BATTLE_OVER_DRAW`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1934) **assignment_expression** `EnumA = GLCLUBBATTLE::CLUB_BATTLE_DRAW`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1935) **assignment_expression** `EnumB = GLCLUBBATTLE::CLUB_BATTLE_DRAW`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1938) **call_expression** `StringCchCopy ( NetMsgDraw.szParty1, CHAR_SZNAME, pClub_P->m_szName )`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1939) **call_expression** `StringCchCopy ( NetMsgDraw.szParty2, CHAR_SZNAME, sClubBattle.m_szClubName )`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1940) **call_expression** `cAgentServer.SENDTOALLCLIENT( &NetMsgDraw )`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1942) **update_expression** `pClub_P->m_dwAllianceBattleDraw++`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1943) **update_expression** `pClub_S->m_dwAllianceBattleDraw++`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1945) **binary_expression** `sClubBattle.m_wKillPoint > sClubBattle.m_wDeathPoint`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1945) **if_statement** `if ( sClubBattle.m_wKillPoint > sClubBattle.m_wDeathPoint )`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubMan.cpp#L1947) **assignment_expression** `NetMsg.emFB = EMCLUB_BATTLE_OVER_WIN`
