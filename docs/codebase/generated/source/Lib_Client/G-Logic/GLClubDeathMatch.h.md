# RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h

Source: [RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h)

- Encoding: `utf-8-sig`; lines: 168
- Parsed function definitions: 11; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L2) `GLCDMDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCDMDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L5-L6) **preproc_def** `#define RANKING_NUM 10`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L6-L7) **preproc_def** `#define CLUB_NAME 10`
- [L8–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L8-L91) **class_specifier** `GLClubDeathMatch`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L13) **enumerator** `MAX_TIME = 4`
- [L16–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L16-L23) **enum_specifier** `EM_BATTLE_STATE`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L18) **enumerator** `BATTLE_NOSTART = 0`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L19) **enumerator** `BATTLE_READY = 1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L20) **enumerator** `BATTLE_START = 2`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L21) **enumerator** `BATTLE_END_AWARD = 3`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L22) **enumerator** `BATTLE_END = 4`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L26) **field_declaration** `DWORD m_dwID;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L27) **field_declaration** `std::string m_strName;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L28) **field_declaration** `DWORD m_dwClubMap;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L29) **field_declaration** `DWORD m_dwCLubMapGate;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L30) **field_declaration** `DWORD m_dwClubHallMap;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L31) **field_declaration** `DWORD m_dwClubHallGate;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L32) **field_declaration** `DWORD m_dwWinClub;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L33) **field_declaration** `DWORD m_dwBattleTime;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L34) **field_declaration** `SCDM_TIME m_sCdmTIME[MAX_TIME];`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L35) **field_declaration** `SCDM_AWARD_ITEM m_sCdmAwardItem;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L36) **field_declaration** `CDM_AWARD_CHAR m_vecCdmAwardChar;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L37) **field_declaration** `CDM_RANK_INFO_MAP m_mapCdmScore;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L38) **field_declaration** `bool m_bNotifyOneHour;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L39) **field_declaration** `bool m_bNotifyHalfHour;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L40) **field_declaration** `bool m_bNotify10MinHour;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L41) **field_declaration** `EM_BATTLE_STATE m_emBattleState;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L42) **field_declaration** `DWORD m_dwBattleOrder;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L43) **field_declaration** `DWORD m_dwLastBattleDay;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L44) **field_declaration** `float m_fBattleTimer;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L45) **field_declaration** `float m_fCHECK_TIMER;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L46) **field_declaration** `float m_fCHECK_TIME;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L47) **field_declaration** `bool m_bBattleEndCheck;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L48) **field_declaration** `float m_fRankingUpdate;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L51) **declaration** `GLClubDeathMatch ();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L58) **field_declaration** `GLClubDeathMatch& operator= ( const GLClubDeathMatch& value );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L66) **field_declaration** `bool Load ( std::string strFile );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L69) **field_declaration** `void AddCDMScore( DWORD dwKillClub, DWORD dwDeathClub );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L70) **field_declaration** `SCDM_RANK_INFO* GetCDMRankInof( DWORD dwClubID );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L77) **field_declaration** `bool IsEnterMap( DWORD dwClubID );`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L78) **field_declaration** `DWORD IsBattleWeekDay ( int nDayOfWeek, int nDay );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L80) **field_declaration** `bool IsBattleHour ( DWORD dwORDER, int nHour );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L83) **field_declaration** `void UpdateBattleDay ( int nDay );`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L84) **field_declaration** `void UpdateNotifyBattle ( DWORD dwORDER, int nHour, int nMinute );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L85) **field_declaration** `void CheckAwardClub( float fElaps );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L86) **field_declaration** `void CheckExtraClub( float fElaps );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L89) **field_declaration** `void DoBattleStart ( DWORD dwORDER, int nDay );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L90) **field_declaration** `void DoBattleEnd();`
- [L93–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L93-L114) **class_specifier** `GLClubDeathMatchMan`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L96) **type_definition** `typedef std::vector<GLClubDeathMatch> CDM_VEC;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L97) **type_definition** `typedef CDM_VEC::iterator CDM_VEC_ITER;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L98) **type_definition** `typedef std::pair<CDM_VEC_ITER,CDM_VEC_ITER> CDM_VEC_PAIR;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L101) **field_declaration** `CDM_VEC m_vecClubDM;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L104) **field_declaration** `bool Load ( std::vector<std::string> &vecFiles );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L107) **field_declaration** `GLClubDeathMatch* Find ( DWORD dwID );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L108) **field_declaration** `bool IsBattle ();`
- [L116–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L116-L139) **class_specifier** `GLClubDeathMatchAgentMan`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L119) **field_declaration** `float m_fRemainTimer, m_fTimer;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L122) **field_declaration** `bool SetMapState ();`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L128) **field_declaration** `bool FrameMove ( float fElapsedAppTime );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L138) **field_declaration** `static GLClubDeathMatchAgentMan& GetInstance();`
- [L141–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L141-L168) **class_specifier** `GLClubDeathMatchFieldMan`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L144) **field_declaration** `bool SetMapState ();`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L147) **field_declaration** `bool ReadyBattle( DWORD dwID );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L148) **field_declaration** `bool BeginBattle ( DWORD dwID );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L149) **field_declaration** `bool EndBattle ( DWORD dwID );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L152) **field_declaration** `DWORD GetWinClubID ( DWORD dwClubID );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L153) **field_declaration** `const std::string GetName ( DWORD dwID );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L155) **field_declaration** `void UpdateCDMRanking( DWORD dwID );`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L156) **field_declaration** `void CDMAwardItem( DWORD dwID );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L159) **field_declaration** `bool FrameMove ( float fElaps );`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L167) **field_declaration** `static GLClubDeathMatchFieldMan& GetInstance();`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L5) `#define RANKING_NUM 10`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L6) `#define CLUB_NAME 10`

## Function list
- [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L53-L56) `GLClubDeathMatch ( const GLClubDeathMatch &value )` → [`GLClubDeathMatch`](../../../symbols/c0.md#sym-c02a0763a5bea9a33b3377377370ed0e66512867)
- [L60–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L60-L63) `bool operator < ( const GLClubDeathMatch& sClubDM )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L73) `bool IsBattle ()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L74) `bool IsBattleReady()` → [`IsBattleReady`](../../../symbols/45.md#sym-45ddcc3a25aa5eb2d4713abc113666db43fea00a)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L75) `bool IsBattleEndAward()` → [`IsBattleEndAward`](../../../symbols/92.md#sym-924ac8d7727b8a8db1c364aa9e93d754e3845d1d)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L76) `bool IsBattleEnd()` → [`IsBattleEnd`](../../../symbols/6e.md#sym-6ea13d170f5c0b5d0c86ae788506b115de8e1c66)
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L79) `void SetBattle( EM_BATTLE_STATE emBattleState )` → [`SetBattle`](../../../symbols/6b.md#sym-6bee4b6d4cddf7cd4a7a353e4538ec72080393c2)
- [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L111-L113) `GLClubDeathMatchMan ()` → [`GLClubDeathMatchMan`](../../../symbols/cb.md#sym-cb432ce25e87ba129e1b6bd31c091d6125fd8173)
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L125) `DWORD GetRemainTime ()` → [`GetRemainTime`](../../../symbols/d6.md#sym-d67a60addd741b2d9a4555be23ce88b5a4d99fb9)
- [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L131-L135) `GLClubDeathMatchAgentMan () : m_fRemainTimer(0) , m_fTimer(0)` → [`GLClubDeathMatchAgentMan`](../../../symbols/1c.md#sym-1cf2005caefc31024a1944afabbe8aa8a2b3b26c)
- [L162–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L162-L164) `GLClubDeathMatchFieldMan ()` → [`GLClubDeathMatchFieldMan`](../../../symbols/07.md#sym-077b08fa679895dead7cc8b84d5db72071916116)

### GLClubDeathMatch — [L53–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L53-L56)

`GLClubDeathMatch ( const GLClubDeathMatch &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L60–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L60-L63)

`bool operator < ( const GLClubDeathMatch& sClubDM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L62) **binary_expression** `m_dwID < sClubDM.m_dwID`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L62) **return_statement** `return m_dwID < sClubDM.m_dwID;`

### IsBattle — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L73)

`bool IsBattle ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L73) **binary_expression** `m_emBattleState == BATTLE_START`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L73) **return_statement** `return ( m_emBattleState == BATTLE_START );`

### IsBattleReady — [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L74)

`bool IsBattleReady()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L74) **binary_expression** `m_emBattleState == BATTLE_READY`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L74) **return_statement** `return ( m_emBattleState == BATTLE_READY );`

### IsBattleEndAward — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L75)

`bool IsBattleEndAward()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L75) **binary_expression** `m_emBattleState == BATTLE_END_AWARD`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L75) **return_statement** `return ( m_emBattleState == BATTLE_END_AWARD);`

### IsBattleEnd — [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L76)

`bool IsBattleEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L76) **binary_expression** `m_emBattleState == BATTLE_END`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L76) **return_statement** `return ( m_emBattleState == BATTLE_END );`

### SetBattle — [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L79)

`void SetBattle( EM_BATTLE_STATE emBattleState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L79) **assignment_expression** `m_emBattleState = emBattleState`

### GLClubDeathMatchMan — [L111–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L111-L113)

`GLClubDeathMatchMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetRemainTime — [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L125)

`DWORD GetRemainTime ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L125) **cast_expression** `(DWORD)m_fRemainTimer`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L125) **return_statement** `return (DWORD)m_fRemainTimer;`

### GLClubDeathMatchAgentMan — [L131–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L131-L135)

`GLClubDeathMatchAgentMan () : m_fRemainTimer(0) , m_fTimer(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLClubDeathMatchFieldMan — [L162–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L162-L164)

`GLClubDeathMatchFieldMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L13) `MAX_TIME = 4,`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L18) `BATTLE_NOSTART = 0,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L19) `BATTLE_READY = 1,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L20) `BATTLE_START = 2,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L21) `BATTLE_END_AWARD = 3,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L22) `BATTLE_END = 4,`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L70) `SCDM_RANK_INFO* GetCDMRankInof( DWORD dwClubID );`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L107) `GLClubDeathMatch* Find ( DWORD dwID );`

## Parser issue locations
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLClubDeathMatch.h#L55) ERROR
