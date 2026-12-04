# RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h)

- Encoding: `utf-8-sig`; lines: 126
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L11) `GLPVPTyranny.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyranny.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h)

## Types, fields, declarations, enumerators and macros
- [L14–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L14-L126) **class_specifier** `GLPVPTyrannyAgent`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L18) **field_declaration** `void LoadEvent( std::string strFile );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L19) **field_declaration** `bool FrameMove ( float fElaps );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L20) **field_declaration** `bool SetMapState ();`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L21) **field_declaration** `void SetEventState( TYRANNY_STATE emState );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L22) **field_declaration** `void ResetData();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L23) **field_declaration** `void DoStateRegister();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L24) **field_declaration** `void DoStateBattle();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L25) **field_declaration** `void DoStateReward();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L26) **field_declaration** `void DoStateEnd();`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L27) **field_declaration** `void NotifyTimeToStart( float fTime );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L30) **field_declaration** `void RequestInfoPC( DWORD dwCharID, BOOL bTyrannyMap, BOOL bDisableSystemBuffs );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L33) **field_declaration** `TYRANNY_REGISTER_DATA* PlayerDataGet( DWORD dwCharID );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L34) **field_declaration** `TYRANNY_REGISTER_DATA_QUEUE* PlayerQueueGet( DWORD dwCharID );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L37) **field_declaration** `BOOL IsPlayerFull( TYRANNY_REGISTER_DATA_MAP& mapData );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L38) **field_declaration** `BOOL IsPlayerReg( TYRANNY_REGISTER_DATA_MAP& mapData, DWORD dwCharID );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L39) **field_declaration** `BOOL IsPlayerQueue( TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData, DWORD dwCharID );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L40) **field_declaration** `BOOL InsertQueue( TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L41) **field_declaration** `BOOL InsertRegister( TYRANNY_REGISTER_DATA_MAP& mapData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L42) **field_declaration** `BOOL DeleteRegister( DWORD dwCharID, TYRANNY_REGISTER_DATA_MAP& mapData );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L43) **field_declaration** `BOOL DeleteQueue( DWORD dwCharID, TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L44) **field_declaration** `void ProcessQueueData( TYRANNY_REGISTER_DATA_MAP& mapData, TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L45) **field_declaration** `void UpdateQueuePosition( TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L46) **field_declaration** `void ProcessQueueDataAll( TYRANNY_REGISTER_DATA_MAP& mapData, TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L49) **field_declaration** `void RequestPlayerRegister( DWORD dwCharID, WORD wLevel, BOOL bRegister );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L50) **field_declaration** `void RequestPlayerCancelRegister( DWORD dwCharID );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L51) **field_declaration** `void PlayerRegister( DWORD dwCharID, TYRANNY_REGISTER_DATA_MAP& mapData, TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L52) **field_declaration** `void CancelRegister( DWORD dwCharID, TYRANNY_REGISTER_DATA_MAP& mapData, TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L53) **field_declaration** `void PlayerRejoinBattle( DWORD dwCharID );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L54) **field_declaration** `void MapExit( DWORD dwCharID );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L57) **field_declaration** `void MapMoveInPlayer();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L58) **field_declaration** `void MapMoveOutPlayer();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L59) **field_declaration** `void QueueMoveIn();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L60) **field_declaration** `void QueueMoveOut();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L61) **field_declaration** `void SendPlayerData();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L62) **field_declaration** `void CheckWinner();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L65) **field_declaration** `void TowerCapture( SNATIVEID sidMob, WORD wSchool );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L66) **field_declaration** `void RequestTowerInfo( DWORD dwCharID );`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L67) **field_declaration** `void CalculateBattleBuff();`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L70) **field_declaration** `float m_fTimer;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L71) **field_declaration** `float m_fRemain;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L72) **field_declaration** `WORD m_wLastNotifyTime;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L73) **field_declaration** `WORD m_wLastWinner;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L75) **field_declaration** `TYRANNY_PLAYER_DATA m_sLastTop[TYRANNY_MINI_RANKING_NUM];`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L77) **field_declaration** `TYRANNY_REGISTER_DATA_VEC m_vecPlayerMove;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L78) **field_declaration** `TYRANNY_REGISTER_DATA_MAP m_mapPlayerDataSG;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L79) **field_declaration** `TYRANNY_REGISTER_DATA_MAP m_mapPlayerDataMP;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L80) **field_declaration** `TYRANNY_REGISTER_DATA_MAP m_mapPlayerDataPHX;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L82) **field_declaration** `TYRANNY_REGISTER_DATA_QUEUE_VEC m_vecPlayerDataQueueSG;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L83) **field_declaration** `TYRANNY_REGISTER_DATA_QUEUE_VEC m_vecPlayerDataQueueMP;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L84) **field_declaration** `TYRANNY_REGISTER_DATA_QUEUE_VEC m_vecPlayerDataQueuePHX;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L86) **field_declaration** `TYRANNY_SCORE_DATA m_sTowerScore[TYRANNY_SCHOOL_SIZE];`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L88) **field_declaration** `bool m_bMoveIn;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L89) **field_declaration** `bool m_bMoveOut;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L90) **field_declaration** `float m_fMoveTimer;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L91) **field_declaration** `float m_fMoveTimerTotal;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L93) **field_declaration** `WORD m_wBattleBuffLevelIndex[TYRANNY_SCHOOL_SIZE];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L96) **field_declaration** `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID );`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L124) **field_declaration** `static GLPVPTyrannyAgent& GetInstance();`

## Function list
- [L99–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L99-L115) `GLPVPTyrannyAgent() : m_fTimer(0.0f) , m_fRemain(0.0f) , m_wLastNotifyTime(0) , m_wLastWinner( TYRANNY_SCHOOL_SIZE ) , m_bMoveIn(false) , m_bMoveOut(false) , m_fMoveTimer(0.0f) , m_fMoveTimerTotal(0.0f)` → [`GLPVPTyrannyAgent`](../../../symbols/15.md#sym-1590237066a7f261bd212523bb0da806c9828902)
- [L117–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L117-L120) `~GLPVPTyrannyAgent()` → [`~GLPVPTyrannyAgent`](../../../symbols/66.md#sym-6679b223e0ac3b97ade5f34540461bdd8766a609)

### GLPVPTyrannyAgent — [L99–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L99-L115)

`GLPVPTyrannyAgent() : m_fTimer(0.0f) , m_fRemain(0.0f) , m_wLastNotifyTime(0) , m_wLastWinner( TYRANNY_SCHOOL_SIZE ) , m_bMoveIn(false) , m_bMoveOut(false) , m_fMoveTimer(0.0f) , m_fMoveTimerTotal(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L109) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L109) **for_statement** `for( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L109) **init_declarator** `i=0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L109) **update_expression** `++i`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L111) **call_expression** `m_sTowerScore[i].Reset()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L112) **assignment_expression** `m_sTowerScore[i].wSchool = i`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L113) **assignment_expression** `m_wBattleBuffLevelIndex[i] = 0`

### ~GLPVPTyrannyAgent — [L117–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L117-L120)

`~GLPVPTyrannyAgent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L111)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L33) `TYRANNY_REGISTER_DATA* PlayerDataGet( DWORD dwCharID );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L34) `TYRANNY_REGISTER_DATA_QUEUE* PlayerQueueGet( DWORD dwCharID );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L40) `BOOL InsertQueue( TYRANNY_REGISTER_DATA_QUEUE_VEC& vecData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L41) `BOOL InsertRegister( TYRANNY_REGISTER_DATA_MAP& mapData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyAgent.h#L96) `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID );`
