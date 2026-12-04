# RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h)

- Encoding: `utf-8-sig`; lines: 319
- Parsed function definitions: 16; syntax errors: 2
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L11) `map` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L13) `set` — external/unresolved
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L14) `GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L16) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L17) `GLPVPSchoolWarsDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsDefine.h)

## Types, fields, declarations, enumerators and macros
- [L19–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L19-L48) **struct_specifier** `SCHOOLWARS_SCHED`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L21) **field_declaration** `WORD wStartDay;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L22) **field_declaration** `WORD wStartHour;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L23) **field_declaration** `WORD wStartMinute;`
- [L50–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L50-L118) **struct_specifier** `SCHOOLWARS_SCHED_NEXT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L52) **field_declaration** `DWORD dwIndex;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L53) **field_declaration** `SCHOOLWARS_SCHED sStartSched;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L55) **field_declaration** `WORD wPrevStartHour;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L56) **field_declaration** `WORD wPrevStartMinute;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L57) **field_declaration** `WORD wPrevEndHour;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L58) **field_declaration** `WORD wPrevEndMinute;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L60) **field_declaration** `WORD wBattleStartHour;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L61) **field_declaration** `WORD wBattleStartMinute;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L62) **field_declaration** `WORD wBattleEndHour;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L63) **field_declaration** `WORD wBattleEndMinute;`
- [L120–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L120-L150) **struct_specifier** `SCHOOLWARS_REGISTER_DATA`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L122) **field_declaration** `DWORD dwInfoCharID;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L123) **field_declaration** `char szInfoCharName[SCHOOLWARS_CHARNAME_STRING_SIZE];`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L124) **field_declaration** `WORD wInfoSchool;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L125) **field_declaration** `WORD wInfoClass;`
- [L152–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L152-L162) **struct_specifier** `SCHOOLWARS_REGISTER_DATA_QUEUE`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L154) **field_declaration** `SCHOOLWARS_REGISTER_DATA sPlayerData;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L155) **field_declaration** `WORD wQueueNum;`
- [L164–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L164-L237) **struct_specifier** `SCHOOLWARS_PLAYER_DATA`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L167) **field_declaration** `DWORD dwInfoCharID;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L168) **field_declaration** `char szInfoCharName[SCHOOLWARS_CHARNAME_STRING_SIZE];`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L169) **field_declaration** `WORD wInfoSchool;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L170) **field_declaration** `WORD wInfoClass;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L173) **field_declaration** `WORD wRankAll;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L174) **field_declaration** `WORD wRankSchool;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L177) **field_declaration** `WORD wScoreKill;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L178) **field_declaration** `WORD wScoreDeath;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L179) **field_declaration** `DWORD dwScoreHeal;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L180) **field_declaration** `WORD wScoreResu;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L181) **field_declaration** `DWORD dwScoreTotal;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L182) **field_declaration** `WORD wRewardPoint;`
- [L240–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L240-L268) **struct_specifier** `SCHOOLWARS_SCORE_DATA`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L242) **field_declaration** `WORD wSchool;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L243) **field_declaration** `WORD wKills;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L244) **field_declaration** `WORD wDeaths;`
- [L270–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L270-L281) **struct_specifier** `SCHOOLWARS_REWARD_DATA`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L272) **field_declaration** `DWORD dwCharID;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L273) **field_declaration** `SNATIVEID sItemReward;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L274) **field_declaration** `bool bSent;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L284) **type_definition** `typedef std::vector<SCHOOLWARS_SCHED> SCHOOLWARS_SCHED_VEC;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L285) **type_definition** `typedef std::map<DWORD,SCHOOLWARS_REGISTER_DATA> SCHOOLWARS_REGISTER_DATA_MAP;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L286) **type_definition** `typedef SCHOOLWARS_REGISTER_DATA_MAP::iterator SCHOOLWARS_REGISTER_DATA_MAP_ITER;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L287) **type_definition** `typedef std::vector<SCHOOLWARS_REGISTER_DATA> SCHOOLWARS_REGISTER_DATA_VEC;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L288) **type_definition** `typedef std::vector<SCHOOLWARS_REGISTER_DATA_QUEUE> SCHOOLWARS_REGISTER_DATA_QUEUE_VEC;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L290) **type_definition** `typedef std::map<DWORD,SCHOOLWARS_PLAYER_DATA> SCHOOLWARS_PLAYER_DATA_MAP;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L291) **type_definition** `typedef SCHOOLWARS_PLAYER_DATA_MAP::iterator SCHOOLWARS_PLAYER_DATA_MAP_ITER;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L292) **type_definition** `typedef std::vector<SCHOOLWARS_PLAYER_DATA> SCHOOLWARS_PLAYER_DATA_VEC;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L294) **type_definition** `typedef std::vector<SCHOOLWARS_SCORE_DATA> SCHOOLWARS_SCORE_DATA_VEC;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L295) **type_definition** `typedef std::map<DWORD,SCHOOLWARS_REWARD_DATA> SCHOOLWARS_REWARD_MAP;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L296) **type_definition** `typedef SCHOOLWARS_REWARD_MAP::iterator SCHOOLWARS_REWARD_MAP_ITER;`

## Function list
- [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L25-L30) `SCHOOLWARS_SCHED() : wStartDay(0) , wStartHour(0) , wStartMinute(0)` → [`SCHOOLWARS_SCHED`](../../../symbols/d0.md#sym-d022d3ee4448d2bf71d9369520f08f4fd8c798d3)
- [L32–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L32-L47) `bool operator < ( const SCHOOLWARS_SCHED& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L65–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L65-L76) `SCHOOLWARS_SCHED_NEXT() : dwIndex(UINT_MAX) , wPrevStartHour(0) , wPrevStartMinute(0) , wPrevEndHour(0) , wPrevEndMinute(0) , wBattleStartHour(0) , wBattleStartMinute(0) , wBattleEndHour(0) , wBattleEndMinute(0)` → [`SCHOOLWARS_SCHED_NEXT`](../../../symbols/eb.md#sym-eb7ed7e038c94a5566ac2a2b09e3aa472e9e702f)
- [L78–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L78-L117) `void CalculateEndTime( WORD wRegisterDuration, WORD wBattleDuration, WORD wRewardDuration )` → [`CalculateEndTime`](../../../symbols/19.md#sym-1916235ad543268e8136afc797b6ac53fa8a043b)
- [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L127-L133) `SCHOOLWARS_REGISTER_DATA() : dwInfoCharID(SCHOOLWARS_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0)` → [`SCHOOLWARS_REGISTER_DATA`](../../../symbols/4e.md#sym-4ea49bd66e1f016c359c4bf9ec3062e3a23eb9dd)
- [L135–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L135-L138) `SCHOOLWARS_REGISTER_DATA ( const SCHOOLWARS_REGISTER_DATA &value )` → [`SCHOOLWARS_REGISTER_DATA`](../../../symbols/4e.md#sym-4ea49bd66e1f016c359c4bf9ec3062e3a23eb9dd)
- [L140–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L140-L149) `SCHOOLWARS_REGISTER_DATA& operator = ( const SCHOOLWARS_REGISTER_DATA& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L157–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L157-L161) `SCHOOLWARS_REGISTER_DATA_QUEUE() : sPlayerData() , wQueueNum(0)` → [`SCHOOLWARS_REGISTER_DATA_QUEUE`](../../../symbols/24.md#sym-243ba02e5d799737a0eaf365a315a23ea2cc9c2a)
- [L184–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L184-L200) `SCHOOLWARS_PLAYER_DATA() : dwInfoCharID(SCHOOLWARS_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0) , wRankAll(0) , wRankSchool(0) , wScoreKill(0) , wScoreDeath(0) , dwScoreHeal(0) , wScoreResu(0) , dwScoreTotal(0) , wRewardPoint(0)` → [`SCHOOLWARS_PLAYER_DATA`](../../../symbols/46.md#sym-4663c7ba96cf9e07888ee0b267d36e31cf6ea8a3)
- [L202–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L202-L210) `bool operator < ( const SCHOOLWARS_PLAYER_DATA& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L212-L215) `SCHOOLWARS_PLAYER_DATA ( const SCHOOLWARS_PLAYER_DATA &value )` → [`SCHOOLWARS_PLAYER_DATA`](../../../symbols/46.md#sym-4663c7ba96cf9e07888ee0b267d36e31cf6ea8a3)
- [L217–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L217-L236) `SCHOOLWARS_PLAYER_DATA& operator = ( const SCHOOLWARS_PLAYER_DATA& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L246–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L246-L251) `SCHOOLWARS_SCORE_DATA() : wSchool(SCHOOLWARS_SCHOOL_SIZE) , wKills(0) , wDeaths(0)` → [`SCHOOLWARS_SCORE_DATA`](../../../symbols/37.md#sym-378d665118fdc578424266cc59638a95451d9969)
- [L253–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L253-L261) `bool operator < ( const SCHOOLWARS_SCORE_DATA& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L263–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L263-L267) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L276–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L276-L280) `SCHOOLWARS_REWARD_DATA() : dwCharID(SCHOOLWARS_PLAYER_NULL) , bSent( FALSE )` → [`SCHOOLWARS_REWARD_DATA`](../../../symbols/73.md#sym-739e2c9e059da4b4b59c41c09ac25cee41a2dd71)

### SCHOOLWARS_SCHED — [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L25-L30)

`SCHOOLWARS_SCHED() : wStartDay(0) , wStartHour(0) , wStartMinute(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L32–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L32-L47)

`bool operator < ( const SCHOOLWARS_SCHED& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L34) **binary_expression** `wStartDay < sData.wStartDay`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L34) **if_statement** `if ( wStartDay < sData.wStartDay )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L35) **return_statement** `return true;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L37) **binary_expression** `wStartDay == sData.wStartDay`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L37) **if_statement** `if ( wStartDay == sData.wStartDay && wStartHour < sData.wStartHour )`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L37-L38) **binary_expression** `wStartDay == sData.wStartDay && wStartHour < sData.wStartHour`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L38) **binary_expression** `wStartHour < sData.wStartHour`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L39) **return_statement** `return true;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L41) **binary_expression** `wStartDay == sData.wStartDay`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L41) **if_statement** `if ( wStartDay == sData.wStartDay && wStartHour == sData.wStartHour && wStartMinute < sData.wStartMinute )`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L41-L42) **binary_expression** `wStartDay == sData.wStartDay && wStartHour == sData.wStartHour`
- [L41–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L41-L43) **binary_expression** `wStartDay == sData.wStartDay && wStartHour == sData.wStartHour && wStartMinute < sData.wStartMinute`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L42) **binary_expression** `wStartHour == sData.wStartHour`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L43) **binary_expression** `wStartMinute < sData.wStartMinute`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L44) **return_statement** `return true;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L46) **return_statement** `return false;`

### SCHOOLWARS_SCHED_NEXT — [L65–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L65-L76)

`SCHOOLWARS_SCHED_NEXT() : dwIndex(UINT_MAX) , wPrevStartHour(0) , wPrevStartMinute(0) , wPrevEndHour(0) , wPrevEndMinute(0) , wBattleStartHour(0) , wBattleStartMinute(0) , wBattleEndHour(0) , wBattleEndMinute(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CalculateEndTime — [L78–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L78-L117)

`void CalculateEndTime( WORD wRegisterDuration, WORD wBattleDuration, WORD wRewardDuration )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L80) **assignment_expression** `wPrevStartHour = wBattleStartHour`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L81) **assignment_expression** `wPrevStartMinute = wBattleStartMinute`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L82) **assignment_expression** `wPrevEndHour = wBattleEndHour`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L83) **assignment_expression** `wPrevEndMinute = wBattleEndMinute`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L85) **assignment_expression** `wBattleStartHour = sStartSched.wStartHour`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L86) **assignment_expression** `wBattleStartMinute = sStartSched.wStartMinute`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L87) **assignment_expression** `wBattleEndHour = sStartSched.wStartHour`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L88) **assignment_expression** `wBattleEndMinute = sStartSched.wStartMinute`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L90) **binary_expression** `wRegisterDuration/60`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L90) **init_declarator** `wtobattleinterval = wRegisterDuration/60`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L91) **binary_expression** `( wRegisterDuration + wBattleDuration + wRewardDuration )/60`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L91) **binary_expression** `wRegisterDuration + wBattleDuration`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L91) **binary_expression** `wRegisterDuration + wBattleDuration + wRewardDuration`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L91) **init_declarator** `woverallinterval = ( wRegisterDuration + wBattleDuration + wRewardDuration )/60`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L93) **assignment_expression** `wBattleStartMinute += wtobattleinterval`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L94) **assignment_expression** `wBattleEndMinute += woverallinterval`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L96) **binary_expression** `wBattleStartMinute >= 60`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L96) **while_statement** `while ( wBattleStartMinute >= 60 )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L98) **assignment_expression** `wBattleStartHour += 1`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L99) **assignment_expression** `wBattleStartMinute -= 60`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L102) **binary_expression** `wBattleStartHour >= 24`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L102) **while_statement** `while ( wBattleStartHour >= 24 )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L104) **assignment_expression** `wBattleStartHour -= 24`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L107) **binary_expression** `wBattleEndMinute >= 60`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L107) **while_statement** `while ( wBattleEndMinute >= 60 )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L109) **assignment_expression** `wBattleEndHour += 1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L110) **assignment_expression** `wBattleEndMinute -= 60`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L113) **binary_expression** `wBattleEndHour >= 24`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L113) **while_statement** `while ( wBattleEndHour >= 24 )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L115) **assignment_expression** `wBattleEndHour -= 24`

### SCHOOLWARS_REGISTER_DATA — [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L127-L133)

`SCHOOLWARS_REGISTER_DATA() : dwInfoCharID(SCHOOLWARS_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L132) **binary_expression** `sizeof(char) * (SCHOOLWARS_CHARNAME_STRING_SIZE)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L132) **call_expression** `memset( szInfoCharName, 0, sizeof(char) * (SCHOOLWARS_CHARNAME_STRING_SIZE) )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L132) **sizeof_expression** `sizeof(char)`

### SCHOOLWARS_REGISTER_DATA — [L135–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L135-L138)

`SCHOOLWARS_REGISTER_DATA ( const SCHOOLWARS_REGISTER_DATA &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L140–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L140-L149)

`SCHOOLWARS_REGISTER_DATA& operator = ( const SCHOOLWARS_REGISTER_DATA& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L142) **assignment_expression** `dwInfoCharID = rvalue.dwInfoCharID`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L143) **assignment_expression** `wInfoSchool = rvalue.wInfoSchool`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L144) **assignment_expression** `wInfoClass = rvalue.wInfoClass`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L146) **call_expression** `StringCchCopy( szInfoCharName, SCHOOLWARS_CHARNAME_STRING_SIZE, rvalue.szInfoCharName )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L148) **return_statement** `return *this;`

### SCHOOLWARS_REGISTER_DATA_QUEUE — [L157–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L157-L161)

`SCHOOLWARS_REGISTER_DATA_QUEUE() : sPlayerData() , wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SCHOOLWARS_PLAYER_DATA — [L184–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L184-L200)

`SCHOOLWARS_PLAYER_DATA() : dwInfoCharID(SCHOOLWARS_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0) , wRankAll(0) , wRankSchool(0) , wScoreKill(0) , wScoreDeath(0) , dwScoreHeal(0) , wScoreResu(0) , dwScoreTotal(0) , wRewardPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L199) **binary_expression** `sizeof(char) * (SCHOOLWARS_CHARNAME_STRING_SIZE)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L199) **call_expression** `memset( szInfoCharName, 0, sizeof(char) * (SCHOOLWARS_CHARNAME_STRING_SIZE) )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L199) **sizeof_expression** `sizeof(char)`

### operator < — [L202–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L202-L210)

`bool operator < ( const SCHOOLWARS_PLAYER_DATA& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L204) **binary_expression** `dwScoreTotal > sData.dwScoreTotal`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L204) **if_statement** `if ( dwScoreTotal > sData.dwScoreTotal )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L205) **return_statement** `return true;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L206) **binary_expression** `dwScoreTotal == sData.dwScoreTotal`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L206) **binary_expression** `dwScoreTotal == sData.dwScoreTotal && wScoreDeath < sData.wScoreDeath`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L206) **binary_expression** `wScoreDeath < sData.wScoreDeath`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L206) **if_statement** `if ( dwScoreTotal == sData.dwScoreTotal && wScoreDeath < sData.wScoreDeath )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L207) **return_statement** `return true;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L209) **return_statement** `return false;`

### SCHOOLWARS_PLAYER_DATA — [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L212-L215)

`SCHOOLWARS_PLAYER_DATA ( const SCHOOLWARS_PLAYER_DATA &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L217–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L217-L236)

`SCHOOLWARS_PLAYER_DATA& operator = ( const SCHOOLWARS_PLAYER_DATA& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L219) **assignment_expression** `dwInfoCharID = rvalue.dwInfoCharID`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L220) **assignment_expression** `wInfoSchool = rvalue.wInfoSchool`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L221) **assignment_expression** `wInfoClass = rvalue.wInfoClass`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L223) **assignment_expression** `wRankAll = rvalue.wRankAll`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L224) **assignment_expression** `wRankSchool = rvalue.wRankSchool`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L226) **assignment_expression** `wScoreKill = rvalue.wScoreKill`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L227) **assignment_expression** `wScoreDeath = rvalue.wScoreDeath`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L228) **assignment_expression** `dwScoreHeal = rvalue.dwScoreHeal`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L229) **assignment_expression** `wScoreResu = rvalue.wScoreResu`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L230) **assignment_expression** `dwScoreTotal = rvalue.dwScoreTotal`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L231) **assignment_expression** `wRewardPoint = rvalue.wRewardPoint`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L233) **call_expression** `StringCchCopy( szInfoCharName, SCHOOLWARS_CHARNAME_STRING_SIZE, rvalue.szInfoCharName )`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L235) **return_statement** `return *this;`

### SCHOOLWARS_SCORE_DATA — [L246–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L246-L251)

`SCHOOLWARS_SCORE_DATA() : wSchool(SCHOOLWARS_SCHOOL_SIZE) , wKills(0) , wDeaths(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L253–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L253-L261)

`bool operator < ( const SCHOOLWARS_SCORE_DATA& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L255) **binary_expression** `wKills > sData.wKills`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L255) **if_statement** `if ( wKills > sData.wKills )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L256) **return_statement** `return true;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L257) **binary_expression** `wDeaths < sData.wDeaths`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L257) **binary_expression** `wKills == sData.wKills`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L257) **binary_expression** `wKills == sData.wKills && wDeaths < sData.wDeaths`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L257) **if_statement** `if ( wKills == sData.wKills && wDeaths < sData.wDeaths )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L258) **return_statement** `return true;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L260) **return_statement** `return false;`

### Reset — [L263–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L263-L267)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L265) **assignment_expression** `wKills = 0`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L266) **assignment_expression** `wDeaths = 0`

### SCHOOLWARS_REWARD_DATA — [L276–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L276-L280)

`SCHOOLWARS_REWARD_DATA() : dwCharID(SCHOOLWARS_PLAYER_NULL) , bSent( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L146), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L233)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L132), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L199)

## Lexical fallback (review macro or parser coverage)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L140) `SCHOOLWARS_REGISTER_DATA& operator = ( const SCHOOLWARS_REGISTER_DATA& rvalue )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L217) `SCHOOLWARS_PLAYER_DATA& operator = ( const SCHOOLWARS_PLAYER_DATA& rvalue )`

## Parser issue locations
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L137) ERROR
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h#L214) ERROR
