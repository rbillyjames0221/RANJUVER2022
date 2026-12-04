# RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h)

- Encoding: `utf-8-sig`; lines: 129
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L10) `GLPVPSchoolWars.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h)

## Types, fields, declarations, enumerators and macros
- [L13–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L13-L129) **class_specifier** `GLPVPSchoolWarsAgent`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L17) **field_declaration** `void LoadEvent( std::string strFile );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L18) **field_declaration** `bool FrameMove ( float fElaps );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L19) **field_declaration** `bool SetMapState ();`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L20) **field_declaration** `void SetEventState( SCHOOLWARS_STATE emState );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L21) **field_declaration** `void ResetData();`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L22) **field_declaration** `void DoStateRegister();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L23) **field_declaration** `void DoStateBattle();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L24) **field_declaration** `void DoStateReward();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L25) **field_declaration** `void DoStateEnd();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L26) **field_declaration** `void NotifyTimeToStart( float fTime );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L27) **field_declaration** `void RequestInfoPC( DWORD dwCharID );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L30) **field_declaration** `SCHOOLWARS_REGISTER_DATA* PlayerDataGet( DWORD dwCharID );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L31) **field_declaration** `SCHOOLWARS_REGISTER_DATA_QUEUE* PlayerQueueGet( DWORD dwCharID );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L34) **field_declaration** `BOOL IsPlayerFull( SCHOOLWARS_REGISTER_DATA_MAP& mapData );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L35) **field_declaration** `BOOL IsPlayerReg( SCHOOLWARS_REGISTER_DATA_MAP& mapData, DWORD dwCharID );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L36) **field_declaration** `BOOL IsPlayerQueue( SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData, DWORD dwCharID );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L37) **field_declaration** `BOOL InsertQueue( SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L38) **field_declaration** `BOOL InsertRegister( SCHOOLWARS_REGISTER_DATA_MAP& mapData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L39) **field_declaration** `BOOL DeleteRegister( DWORD dwCharID, SCHOOLWARS_REGISTER_DATA_MAP& mapData );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L40) **field_declaration** `BOOL DeleteQueue( DWORD dwCharID, SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L41) **field_declaration** `void ProcessQueueData( SCHOOLWARS_REGISTER_DATA_MAP& mapData, SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L42) **field_declaration** `void UpdateQueuePosition( SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L43) **field_declaration** `void ProcessQueueDataAll( SCHOOLWARS_REGISTER_DATA_MAP& mapData, SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L46) **field_declaration** `void RequestPlayerRegister( DWORD dwCharID, WORD wLevel, LONGLONG llContri, BOOL bRegister );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L47) **field_declaration** `void RequestPlayerCancelRegister( DWORD dwCharID );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L48) **field_declaration** `void PlayerRegister( DWORD dwCharID, SCHOOLWARS_REGISTER_DATA_MAP& mapData, SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L49) **field_declaration** `void CancelRegister( DWORD dwCharID, SCHOOLWARS_REGISTER_DATA_MAP& mapData, SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L50) **field_declaration** `void PlayerRejoinBattle( DWORD dwCharID );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L51) **field_declaration** `void MapExit( DWORD dwCharID );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L54) **field_declaration** `void MapMoveInPlayer();`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L55) **field_declaration** `void MapMoveOutPlayer();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L56) **field_declaration** `void QueueMoveIn();`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L57) **field_declaration** `void QueueMoveOut();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L58) **field_declaration** `void SendPlayerData();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L59) **field_declaration** `void CheckWinner();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L62) **field_declaration** `void ScoreCheck();`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L63) **field_declaration** `void RequestScoreInfo( DWORD dwCharID );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L64) **field_declaration** `void ScoreUpdate();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L67) **field_declaration** `float m_fTimer;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L68) **field_declaration** `float m_fRemain;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L69) **field_declaration** `WORD m_wLastNotifyTime;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L70) **field_declaration** `WORD m_wLastWinner;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L72) **field_declaration** `SCHOOLWARS_PLAYER_DATA m_sLastTop[SCHOOLWARS_MINI_RANKING_NUM];`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L74) **field_declaration** `SCHOOLWARS_REGISTER_DATA_VEC m_vecPlayerMove;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L75) **field_declaration** `SCHOOLWARS_REGISTER_DATA_MAP m_mapPlayerDataSG;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L76) **field_declaration** `SCHOOLWARS_REGISTER_DATA_MAP m_mapPlayerDataMP;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L77) **field_declaration** `SCHOOLWARS_REGISTER_DATA_MAP m_mapPlayerDataPHX;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L79) **field_declaration** `SCHOOLWARS_REGISTER_DATA_QUEUE_VEC m_vecPlayerDataQueueSG;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L80) **field_declaration** `SCHOOLWARS_REGISTER_DATA_QUEUE_VEC m_vecPlayerDataQueueMP;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L81) **field_declaration** `SCHOOLWARS_REGISTER_DATA_QUEUE_VEC m_vecPlayerDataQueuePHX;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L83) **field_declaration** `SCHOOLWARS_SCORE_DATA m_sScore[SCHOOLWARS_SCHOOL_SIZE];`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L85) **field_declaration** `bool m_bMoveIn;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L86) **field_declaration** `bool m_bMoveOut;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L87) **field_declaration** `float m_fMoveTimer;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L88) **field_declaration** `float m_fMoveTimerTotal;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L90) **field_declaration** `float m_fScoreUpdate;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L91) **field_declaration** `float m_fDoublePoint;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L92) **field_declaration** `float m_fDoublePointInterval;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L93) **field_declaration** `bool m_bDoublePoint;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L96) **field_declaration** `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L127) **field_declaration** `static GLPVPSchoolWarsAgent& GetInstance();`

## Function list
- [L99–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L99-L118) `GLPVPSchoolWarsAgent() : m_fTimer(0.0f) , m_fRemain(0.0f) , m_wLastNotifyTime(0) , m_wLastWinner( SCHOOLWARS_SCHOOL_SIZE ) , m_bMoveIn(false) , m_bMoveOut(false) , m_fMoveTimer(0.0f) , m_fMoveTimerTotal(0.0f) , m_fScoreUpdate(0.0f) , m_fDoublePoint(0.0f) , m_fDoublePointInterval(0.0f) , m_bDoublePoint(false)` → [`GLPVPSchoolWarsAgent`](../../../symbols/c7.md#sym-c799d282c41fc48673a71d3345367f636ca3b2c6)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L120-L123) `~GLPVPSchoolWarsAgent()` → [`~GLPVPSchoolWarsAgent`](../../../symbols/b8.md#sym-b8878ecc7056f75693d5dc7a19b6ecf779d23d8b)

### GLPVPSchoolWarsAgent — [L99–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L99-L118)

`GLPVPSchoolWarsAgent() : m_fTimer(0.0f) , m_fRemain(0.0f) , m_wLastNotifyTime(0) , m_wLastWinner( SCHOOLWARS_SCHOOL_SIZE ) , m_bMoveIn(false) , m_bMoveOut(false) , m_fMoveTimer(0.0f) , m_fMoveTimerTotal(0.0f) , m_fScoreUpdate(0.0f) , m_fDoublePoint(0.0f) , m_fDoublePointInterval(0.0f) , m_bDoublePoint(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L113) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L113) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++i )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L113) **init_declarator** `i=0`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L113) **update_expression** `++i`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L115) **call_expression** `m_sScore[i].Reset()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L116) **assignment_expression** `m_sScore[i].wSchool = i`

### ~GLPVPSchoolWarsAgent — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L120-L123)

`~GLPVPSchoolWarsAgent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L115)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L30) `SCHOOLWARS_REGISTER_DATA* PlayerDataGet( DWORD dwCharID );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L31) `SCHOOLWARS_REGISTER_DATA_QUEUE* PlayerQueueGet( DWORD dwCharID );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L37) `BOOL InsertQueue( SCHOOLWARS_REGISTER_DATA_QUEUE_VEC& vecData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L38) `BOOL InsertRegister( SCHOOLWARS_REGISTER_DATA_MAP& mapData, DWORD dwCharID, const char* szName, WORD wClass, WORD wSchool );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsAgent.h#L96) `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg, DWORD dwClientID, DWORD dwGaeaID );`
