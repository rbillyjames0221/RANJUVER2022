# RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h)

- Encoding: `utf-8-sig`; lines: 326
- Parsed function definitions: 15; syntax errors: 2
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L11) `map` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L13) `set` — external/unresolved
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L14) `GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L16) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L17) `GLPVPCaptureTheFlagDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h)

## Types, fields, declarations, enumerators and macros
- [L19–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L19-L48) **struct_specifier** `CAPTURE_THE_FLAG_SCHED`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L21) **field_declaration** `WORD wStartDay;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L22) **field_declaration** `WORD wStartHour;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L23) **field_declaration** `WORD wStartMinute;`
- [L50–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L50-L118) **struct_specifier** `CAPTURE_THE_FLAG_SCHED_NEXT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L52) **field_declaration** `DWORD dwIndex;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L53) **field_declaration** `CAPTURE_THE_FLAG_SCHED sStartSched;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L55) **field_declaration** `WORD wPrevStartHour;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L56) **field_declaration** `WORD wPrevStartMinute;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L57) **field_declaration** `WORD wPrevEndHour;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L58) **field_declaration** `WORD wPrevEndMinute;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L60) **field_declaration** `WORD wBattleStartHour;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L61) **field_declaration** `WORD wBattleStartMinute;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L62) **field_declaration** `WORD wBattleEndHour;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L63) **field_declaration** `WORD wBattleEndMinute;`
- [L120–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L120-L153) **struct_specifier** `CAPTURE_THE_FLAG_REGISTER_DATA`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L122) **field_declaration** `DWORD dwInfoCharID;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L123) **field_declaration** `char szInfoCharName[CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE];`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L124) **field_declaration** `WORD wInfoSchool;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L125) **field_declaration** `WORD wInfoClass;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L126) **field_declaration** `WORD wInfoTeam;`
- [L155–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L155-L240) **struct_specifier** `CAPTURE_THE_FLAG_PLAYER_DATA`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L158) **field_declaration** `DWORD dwInfoCharID;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L159) **field_declaration** `char szInfoCharName[CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE];`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L160) **field_declaration** `WORD wInfoSchool;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L161) **field_declaration** `WORD wInfoClass;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L162) **field_declaration** `WORD wInfoTeam;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L165) **field_declaration** `WORD wRankAll;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L166) **field_declaration** `WORD wRankTeam;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L169) **field_declaration** `WORD wScoreFlag;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L170) **field_declaration** `WORD wScoreKill;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L171) **field_declaration** `WORD wScoreDeath;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L172) **field_declaration** `DWORD dwScoreDamage;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L173) **field_declaration** `DWORD dwScoreHeal;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L174) **field_declaration** `WORD wScoreResu;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L176) **field_declaration** `DWORD dwScoreTotal;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L177) **field_declaration** `WORD wRewardPoint;`
- [L242–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L242-L275) **struct_specifier** `CAPTURE_THE_FLAG_SCORE_DATA`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L244) **field_declaration** `WORD wTeam;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L245) **field_declaration** `WORD wCapture;`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L246) **field_declaration** `WORD wKills;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L247) **field_declaration** `WORD wDeaths;`
- [L277–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L277-L288) **struct_specifier** `CAPTURE_THE_FLAG_REWARD_DATA`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L279) **field_declaration** `DWORD dwCharID;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L280) **field_declaration** `SNATIVEID sItemReward;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L281) **field_declaration** `bool bSent;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L291) **type_definition** `typedef std::vector<CAPTURE_THE_FLAG_SCHED> CAPTURE_THE_FLAG_SCHED_VEC;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L293) **type_definition** `typedef std::map<DWORD,CAPTURE_THE_FLAG_REGISTER_DATA> CAPTURE_THE_FLAG_REGISTER_DATA_MAP;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L294) **type_definition** `typedef CAPTURE_THE_FLAG_REGISTER_DATA_MAP::iterator CAPTURE_THE_FLAG_REGISTER_DATA_MAP_ITER;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L295) **type_definition** `typedef std::vector<CAPTURE_THE_FLAG_REGISTER_DATA> CAPTURE_THE_FLAG_REGISTER_DATA_VEC;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L297) **type_definition** `typedef std::map<DWORD,CAPTURE_THE_FLAG_PLAYER_DATA> CAPTURE_THE_FLAG_PLAYER_DATA_MAP;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L298) **type_definition** `typedef CAPTURE_THE_FLAG_PLAYER_DATA_MAP::iterator CAPTURE_THE_FLAG_PLAYER_DATA_MAP_ITER;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L299) **type_definition** `typedef std::vector<CAPTURE_THE_FLAG_PLAYER_DATA> CAPTURE_THE_FLAG_PLAYER_DATA_VEC;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L301) **type_definition** `typedef std::vector<CAPTURE_THE_FLAG_SCORE_DATA> CAPTURE_THE_FLAG_SCORE_DATA_VEC;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L302) **type_definition** `typedef std::map<DWORD,CAPTURE_THE_FLAG_REWARD_DATA> CAPTURE_THE_FLAG_REWARD_MAP;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L303) **type_definition** `typedef CAPTURE_THE_FLAG_REWARD_MAP::iterator CAPTURE_THE_FLAG_REWARD_MAP_ITER;`

## Function list
- [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L25-L30) `CAPTURE_THE_FLAG_SCHED() : wStartDay(0) , wStartHour(0) , wStartMinute(0)` → [`CAPTURE_THE_FLAG_SCHED`](../../../symbols/94.md#sym-94848b0e550657c8f06dad2f7d9665ad742e3888)
- [L32–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L32-L47) `bool operator < ( const CAPTURE_THE_FLAG_SCHED& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L65–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L65-L76) `CAPTURE_THE_FLAG_SCHED_NEXT() : dwIndex(UINT_MAX) , wPrevStartHour(0) , wPrevStartMinute(0) , wPrevEndHour(0) , wPrevEndMinute(0) , wBattleStartHour(0) , wBattleStartMinute(0) , wBattleEndHour(0) , wBattleEndMinute(0)` → [`CAPTURE_THE_FLAG_SCHED_NEXT`](../../../symbols/4e.md#sym-4e9a7cab622d9fcb414c5d717c615d471038b247)
- [L78–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L78-L117) `void CalculateEndTime( WORD wRegisterDuration, WORD wBattleDuration, WORD wRewardDuration )` → [`CalculateEndTime`](../../../symbols/19.md#sym-1916235ad543268e8136afc797b6ac53fa8a043b)
- [L128–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L128-L135) `CAPTURE_THE_FLAG_REGISTER_DATA() : dwInfoCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0) , wInfoTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`CAPTURE_THE_FLAG_REGISTER_DATA`](../../../symbols/6f.md#sym-6f2f17098a9b1ee7e30c5af3d4b3c0fe323d2798)
- [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L137-L140) `CAPTURE_THE_FLAG_REGISTER_DATA ( const CAPTURE_THE_FLAG_REGISTER_DATA &value )` → [`CAPTURE_THE_FLAG_REGISTER_DATA`](../../../symbols/6f.md#sym-6f2f17098a9b1ee7e30c5af3d4b3c0fe323d2798)
- [L142–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L142-L152) `CAPTURE_THE_FLAG_REGISTER_DATA& operator = ( const CAPTURE_THE_FLAG_REGISTER_DATA& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L179–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L179-L199) `CAPTURE_THE_FLAG_PLAYER_DATA() : dwInfoCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0) , wInfoTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , wRankAll(0) , wRankTeam(0) , wScoreFlag(0) , wScoreKill(0) , wScoreDeath(0) , dwScoreDamage(0) , dwScoreHeal(0) , wScoreResu(0) , dwScoreTotal(0) , wRewardPoint(0)` → [`CAPTURE_THE_FLAG_PLAYER_DATA`](../../../symbols/8e.md#sym-8e9d85a9cfd5e3bfc83484e1ea990121dae35c2f)
- [L201–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L201-L209) `bool operator < ( const CAPTURE_THE_FLAG_PLAYER_DATA& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L211–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L211-L214) `CAPTURE_THE_FLAG_PLAYER_DATA ( const CAPTURE_THE_FLAG_PLAYER_DATA &value )` → [`CAPTURE_THE_FLAG_PLAYER_DATA`](../../../symbols/8e.md#sym-8e9d85a9cfd5e3bfc83484e1ea990121dae35c2f)
- [L216–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L216-L239) `CAPTURE_THE_FLAG_PLAYER_DATA& operator = ( const CAPTURE_THE_FLAG_PLAYER_DATA& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L249–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L249-L255) `CAPTURE_THE_FLAG_SCORE_DATA() : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , wCapture(0) , wKills(0) , wDeaths(0)` → [`CAPTURE_THE_FLAG_SCORE_DATA`](../../../symbols/68.md#sym-68e7c05115af1a12d6fd3635654edacae0df959a)
- [L257–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L257-L267) `bool operator < ( const CAPTURE_THE_FLAG_SCORE_DATA& sData )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L269–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L269-L274) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L283–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L283-L287) `CAPTURE_THE_FLAG_REWARD_DATA() : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , bSent( FALSE )` → [`CAPTURE_THE_FLAG_REWARD_DATA`](../../../symbols/d4.md#sym-d45cd7a7b572444c5bee916c4d745b6a4483ae4f)

### CAPTURE_THE_FLAG_SCHED — [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L25-L30)

`CAPTURE_THE_FLAG_SCHED() : wStartDay(0) , wStartHour(0) , wStartMinute(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L32–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L32-L47)

`bool operator < ( const CAPTURE_THE_FLAG_SCHED& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L34) **binary_expression** `wStartDay < sData.wStartDay`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L34) **if_statement** `if ( wStartDay < sData.wStartDay )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L35) **return_statement** `return true;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L37) **binary_expression** `wStartDay == sData.wStartDay`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L37) **if_statement** `if ( wStartDay == sData.wStartDay && wStartHour < sData.wStartHour )`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L37-L38) **binary_expression** `wStartDay == sData.wStartDay && wStartHour < sData.wStartHour`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L38) **binary_expression** `wStartHour < sData.wStartHour`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L39) **return_statement** `return true;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L41) **binary_expression** `wStartDay == sData.wStartDay`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L41) **if_statement** `if ( wStartDay == sData.wStartDay && wStartHour == sData.wStartHour && wStartMinute < sData.wStartMinute )`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L41-L42) **binary_expression** `wStartDay == sData.wStartDay && wStartHour == sData.wStartHour`
- [L41–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L41-L43) **binary_expression** `wStartDay == sData.wStartDay && wStartHour == sData.wStartHour && wStartMinute < sData.wStartMinute`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L42) **binary_expression** `wStartHour == sData.wStartHour`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L43) **binary_expression** `wStartMinute < sData.wStartMinute`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L44) **return_statement** `return true;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L46) **return_statement** `return false;`

### CAPTURE_THE_FLAG_SCHED_NEXT — [L65–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L65-L76)

`CAPTURE_THE_FLAG_SCHED_NEXT() : dwIndex(UINT_MAX) , wPrevStartHour(0) , wPrevStartMinute(0) , wPrevEndHour(0) , wPrevEndMinute(0) , wBattleStartHour(0) , wBattleStartMinute(0) , wBattleEndHour(0) , wBattleEndMinute(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CalculateEndTime — [L78–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L78-L117)

`void CalculateEndTime( WORD wRegisterDuration, WORD wBattleDuration, WORD wRewardDuration )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L80) **assignment_expression** `wPrevStartHour = wBattleStartHour`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L81) **assignment_expression** `wPrevStartMinute = wBattleStartMinute`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L82) **assignment_expression** `wPrevEndHour = wBattleEndHour`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L83) **assignment_expression** `wPrevEndMinute = wBattleEndMinute`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L85) **assignment_expression** `wBattleStartHour = sStartSched.wStartHour`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L86) **assignment_expression** `wBattleStartMinute = sStartSched.wStartMinute`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L87) **assignment_expression** `wBattleEndHour = sStartSched.wStartHour`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L88) **assignment_expression** `wBattleEndMinute = sStartSched.wStartMinute`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L90) **binary_expression** `wRegisterDuration/60`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L90) **init_declarator** `wtobattleinterval = wRegisterDuration/60`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L91) **binary_expression** `( wRegisterDuration + wBattleDuration + wRewardDuration )/60`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L91) **binary_expression** `wRegisterDuration + wBattleDuration`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L91) **binary_expression** `wRegisterDuration + wBattleDuration + wRewardDuration`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L91) **init_declarator** `woverallinterval = ( wRegisterDuration + wBattleDuration + wRewardDuration )/60`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L93) **assignment_expression** `wBattleStartMinute += wtobattleinterval`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L94) **assignment_expression** `wBattleEndMinute += woverallinterval`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L96) **binary_expression** `wBattleStartMinute >= 60`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L96) **while_statement** `while ( wBattleStartMinute >= 60 )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L98) **assignment_expression** `wBattleStartHour += 1`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L99) **assignment_expression** `wBattleStartMinute -= 60`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L102) **binary_expression** `wBattleStartHour >= 24`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L102) **while_statement** `while ( wBattleStartHour >= 24 )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L104) **assignment_expression** `wBattleStartHour -= 24`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L107) **binary_expression** `wBattleEndMinute >= 60`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L107) **while_statement** `while ( wBattleEndMinute >= 60 )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L109) **assignment_expression** `wBattleEndHour += 1`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L110) **assignment_expression** `wBattleEndMinute -= 60`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L113) **binary_expression** `wBattleEndHour >= 24`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L113) **while_statement** `while ( wBattleEndHour >= 24 )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L115) **assignment_expression** `wBattleEndHour -= 24`

### CAPTURE_THE_FLAG_REGISTER_DATA — [L128–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L128-L135)

`CAPTURE_THE_FLAG_REGISTER_DATA() : dwInfoCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0) , wInfoTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L134) **binary_expression** `sizeof(char) * (CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L134) **call_expression** `memset( szInfoCharName, 0, sizeof(char) * (CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE) )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L134) **sizeof_expression** `sizeof(char)`

### CAPTURE_THE_FLAG_REGISTER_DATA — [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L137-L140)

`CAPTURE_THE_FLAG_REGISTER_DATA ( const CAPTURE_THE_FLAG_REGISTER_DATA &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L142–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L142-L152)

`CAPTURE_THE_FLAG_REGISTER_DATA& operator = ( const CAPTURE_THE_FLAG_REGISTER_DATA& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L144) **assignment_expression** `dwInfoCharID = rvalue.dwInfoCharID`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L145) **assignment_expression** `wInfoSchool = rvalue.wInfoSchool`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L146) **assignment_expression** `wInfoClass = rvalue.wInfoClass`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L147) **assignment_expression** `wInfoTeam = rvalue.wInfoTeam`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L149) **call_expression** `StringCchCopy( szInfoCharName, CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE, rvalue.szInfoCharName )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L151) **return_statement** `return *this;`

### CAPTURE_THE_FLAG_PLAYER_DATA — [L179–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L179-L199)

`CAPTURE_THE_FLAG_PLAYER_DATA() : dwInfoCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wInfoSchool(0) , wInfoClass(0) , wInfoTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , wRankAll(0) , wRankTeam(0) , wScoreFlag(0) , wScoreKill(0) , wScoreDeath(0) , dwScoreDamage(0) , dwScoreHeal(0) , wScoreResu(0) , dwScoreTotal(0) , wRewardPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L198) **binary_expression** `sizeof(char) * (CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L198) **call_expression** `memset( szInfoCharName, 0, sizeof(char) * (CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE) )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L198) **sizeof_expression** `sizeof(char)`

### operator < — [L201–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L201-L209)

`bool operator < ( const CAPTURE_THE_FLAG_PLAYER_DATA& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L203) **binary_expression** `dwScoreTotal > sData.dwScoreTotal`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L203) **if_statement** `if ( dwScoreTotal > sData.dwScoreTotal )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L204) **return_statement** `return true;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L205) **binary_expression** `dwScoreTotal == sData.dwScoreTotal`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L205) **binary_expression** `dwScoreTotal == sData.dwScoreTotal && wScoreDeath < sData.wScoreDeath`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L205) **binary_expression** `wScoreDeath < sData.wScoreDeath`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L205) **if_statement** `if ( dwScoreTotal == sData.dwScoreTotal && wScoreDeath < sData.wScoreDeath )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L206) **return_statement** `return true;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L208) **return_statement** `return false;`

### CAPTURE_THE_FLAG_PLAYER_DATA — [L211–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L211-L214)

`CAPTURE_THE_FLAG_PLAYER_DATA ( const CAPTURE_THE_FLAG_PLAYER_DATA &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L216–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L216-L239)

`CAPTURE_THE_FLAG_PLAYER_DATA& operator = ( const CAPTURE_THE_FLAG_PLAYER_DATA& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L218) **assignment_expression** `dwInfoCharID = rvalue.dwInfoCharID`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L219) **assignment_expression** `wInfoSchool = rvalue.wInfoSchool`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L220) **assignment_expression** `wInfoClass = rvalue.wInfoClass`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L221) **assignment_expression** `wInfoTeam = rvalue.wInfoTeam`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L223) **assignment_expression** `wRankAll = rvalue.wRankAll`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L224) **assignment_expression** `wRankTeam = rvalue.wRankTeam`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L226) **assignment_expression** `wScoreFlag = rvalue.wScoreFlag`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L227) **assignment_expression** `wScoreKill = rvalue.wScoreKill`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L228) **assignment_expression** `wScoreDeath = rvalue.wScoreDeath`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L229) **assignment_expression** `dwScoreDamage = rvalue.dwScoreDamage`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L230) **assignment_expression** `dwScoreHeal = rvalue.dwScoreHeal`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L231) **assignment_expression** `wScoreResu = rvalue.wScoreResu`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L233) **assignment_expression** `dwScoreTotal = rvalue.dwScoreTotal`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L234) **assignment_expression** `wRewardPoint = rvalue.wRewardPoint`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L236) **call_expression** `StringCchCopy( szInfoCharName, CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE, rvalue.szInfoCharName )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L238) **return_statement** `return *this;`

### CAPTURE_THE_FLAG_SCORE_DATA — [L249–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L249-L255)

`CAPTURE_THE_FLAG_SCORE_DATA() : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , wCapture(0) , wKills(0) , wDeaths(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L257–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L257-L267)

`bool operator < ( const CAPTURE_THE_FLAG_SCORE_DATA& sData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L259) **binary_expression** `wCapture > sData.wCapture`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L259) **if_statement** `if ( wCapture > sData.wCapture )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L260) **return_statement** `return true;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L261) **binary_expression** `wCapture == sData.wCapture`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L261) **binary_expression** `wCapture == sData.wCapture && wKills > sData.wKills`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L261) **binary_expression** `wKills > sData.wKills`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L261) **if_statement** `if ( wCapture == sData.wCapture && wKills > sData.wKills )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L262) **return_statement** `return true;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L263) **binary_expression** `wCapture == sData.wCapture`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L263) **binary_expression** `wCapture == sData.wCapture && wKills == sData.wKills`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L263) **binary_expression** `wCapture == sData.wCapture && wKills == sData.wKills && wDeaths < sData.wDeaths`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L263) **binary_expression** `wDeaths < sData.wDeaths`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L263) **binary_expression** `wKills == sData.wKills`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L263) **if_statement** `if ( wCapture == sData.wCapture && wKills == sData.wKills && wDeaths < sData.wDeaths )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L264) **return_statement** `return true;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L266) **return_statement** `return false;`

### Reset — [L269–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L269-L274)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L271) **assignment_expression** `wCapture = 0`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L272) **assignment_expression** `wKills = 0`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L273) **assignment_expression** `wDeaths = 0`

### CAPTURE_THE_FLAG_REWARD_DATA — [L283–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L283-L287)

`CAPTURE_THE_FLAG_REWARD_DATA() : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , bSent( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L149), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L236)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L134), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L198)

## Lexical fallback (review macro or parser coverage)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L142) `CAPTURE_THE_FLAG_REGISTER_DATA& operator = ( const CAPTURE_THE_FLAG_REGISTER_DATA& rvalue )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L216) `CAPTURE_THE_FLAG_PLAYER_DATA& operator = ( const CAPTURE_THE_FLAG_PLAYER_DATA& rvalue )`

## Parser issue locations
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L139) ERROR
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h#L213) ERROR
