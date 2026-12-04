# RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h)

- Encoding: `utf-8-sig`; lines: 108
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L10) `GLPVPCaptureTheFlagData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h)

## Types, fields, declarations, enumerators and macros
- [L14–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L14-L108) **class_specifier** `GLPVPCaptureTheFlagClient`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L17) **field_declaration** `CAPTURE_THE_FLAG_STATE m_emState;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L18) **field_declaration** `CAPTURE_THE_FLAG_SCHED_NEXT m_sScheduleNext;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L20) **field_declaration** `WORD m_wLevelReq;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L21) **field_declaration** `WORD m_wPlayerLimit;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L22) **field_declaration** `LONGLONG m_llContributionReq;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L24) **field_declaration** `WORD m_wMaxScore;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L25) **field_declaration** `WORD m_wBattleTime;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L27) **field_declaration** `float m_fRemain;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L28) **field_declaration** `bool m_bRegistered;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L29) **field_declaration** `WORD m_wTeam;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L31) **field_declaration** `WORD m_wPlayerNum[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L33) **field_declaration** `WORD m_wLastWinner;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L34) **field_declaration** `CAPTURE_THE_FLAG_SCORE_DATA m_sScore[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L36) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA_VEC m_vecRankingAll;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L37) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA_VEC m_vecRankingA;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L38) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA_VEC m_vecRankingB;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L40) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA m_sLastTop[CAPTURE_THE_FLAG_MINI_RANKING_NUM];`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L42) **field_declaration** `BOOL m_bFlagHold[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L43) **field_declaration** `STARGETID m_sFlagTarget[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L44) **field_declaration** `BOOL m_bShowStartNotice;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L47) **field_declaration** `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L50) **field_declaration** `bool FrameMove ( float fTime, float fElapsedTime );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L57) **field_declaration** `void SetEventState( CAPTURE_THE_FLAG_STATE emState );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L58) **field_declaration** `void DoStateRegister();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L59) **field_declaration** `void DoStateBattle();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L60) **field_declaration** `void DoStateReward();`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L61) **field_declaration** `void DoStateEnd();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L62) **field_declaration** `void NotifyTimeToStart( WORD wTime );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L63) **field_declaration** `void DoRegister( WORD wTeam );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L64) **field_declaration** `void DoRevive();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L65) **field_declaration** `void RequestScoreInfo();`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L66) **field_declaration** `void ResetScore();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L68) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA* GetOwnRanking();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L69) **field_declaration** `int GetRankingSize( int nType );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L70) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA_VEC& GetRankingVector( int nType );`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L71) **field_declaration** `void RequestMapExit();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L74) **field_declaration** `void FlagActionCapture( DWORD dwCharID, EMNPC_CTF_FLAG_TYPE emCTFType, DWORD dwGlobID );`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L106) **field_declaration** `static GLPVPCaptureTheFlagClient& GetInstance();`

## Function list
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L53) `bool IsRegister()` → [`IsRegister`](../../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868)
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L54) `bool IsEnded()` → [`IsEnded`](../../../symbols/9d.md#sym-9d1e36f572c33834b7ef733405069b183e09545c)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L55) `bool IsBattle()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L56) `bool IsReward()` → [`IsReward`](../../../symbols/a1.md#sym-a121438e352d4c9352370136694494b33a879c39)
- [L78–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L78-L98) `GLPVPCaptureTheFlagClient() : m_emState(CAPTURE_THE_FLAG_STATE_ENDED) , m_fRemain(0.0f) , m_wLevelReq(1) , m_wPlayerLimit(1) , m_llContributionReq(0) , m_wMaxScore(1) , m_wBattleTime(0) , m_bRegistered(FALSE) , m_wTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , m_wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE) , m_bShowStartNotice(FALSE)` → [`GLPVPCaptureTheFlagClient`](../../../symbols/66.md#sym-66ddcb553123fb7d449fd013122489d66ab46228)
- [L100–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L100-L103) `~GLPVPCaptureTheFlagClient()` → [`~GLPVPCaptureTheFlagClient`](../../../symbols/83.md#sym-8352abf78ff4e5848a7b2aa5a75783e4aab69a85)

### IsRegister — [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L53)

`bool IsRegister()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L53) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_REGISTER`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L53) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_REGISTER)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L53) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_REGISTER);`

### IsEnded — [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L54)

`bool IsEnded()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L54) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_ENDED`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L54) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_ENDED)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L54) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_ENDED);`

### IsBattle — [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L55)

`bool IsBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L55) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_BATTLE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L55) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_BATTLE)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L55) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_BATTLE);`

### IsReward — [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L56)

`bool IsReward()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L56) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_REWARD`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L56) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_REWARD)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L56) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_REWARD);`

### GLPVPCaptureTheFlagClient — [L78–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L78-L98)

`GLPVPCaptureTheFlagClient() : m_emState(CAPTURE_THE_FLAG_STATE_ENDED) , m_fRemain(0.0f) , m_wLevelReq(1) , m_wPlayerLimit(1) , m_llContributionReq(0) , m_wMaxScore(1) , m_wBattleTime(0) , m_bRegistered(FALSE) , m_wTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , m_wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE) , m_bShowStartNotice(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L91) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L91) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L91) **init_declarator** `i=0`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L91) **update_expression** `++i`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L93) **assignment_expression** `m_sScore[i].wTeam = i`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L94) **call_expression** `m_sScore[i].Reset()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L95) **assignment_expression** `m_bFlagHold[i] = FALSE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L96) **call_expression** `m_sFlagTarget[i].RESET()`

### ~GLPVPCaptureTheFlagClient — [L100–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L100-L103)

`~GLPVPCaptureTheFlagClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L96)
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L94)
- [`bool`](../../../symbols/50.md#sym-5039d155a71c0a5f7a2b2654ad49cb7ee47a8980): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L56)

## Lexical fallback (review macro or parser coverage)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L47) `HRESULT MsgProcess ( NET_MSG_GENERIC* nmg );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagClient.h#L68) `CAPTURE_THE_FLAG_PLAYER_DATA* GetOwnRanking();`
