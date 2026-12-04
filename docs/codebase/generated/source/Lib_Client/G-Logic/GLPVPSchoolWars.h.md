# RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h)

- Encoding: `utf-8-sig`; lines: 102
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L11) `GLPVPSchoolWarsData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h)

## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L14) **class_specifier** `DxLandGate`
- [L16–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L16-L102) **class_specifier** `GLPVPSchoolWars`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L19) **field_declaration** `SCHOOLWARS_STATE m_emState;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L20) **field_declaration** `SNATIVEID m_sMap;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L22) **field_declaration** `WORD m_wRegisterTime;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L23) **field_declaration** `WORD m_wBattleTime;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L24) **field_declaration** `WORD m_wRewardTime;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L26) **field_declaration** `WORD m_wLevelReq;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L27) **field_declaration** `LONGLONG m_llContriReq;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L28) **field_declaration** `WORD m_wPlayerLimit;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L29) **field_declaration** `WORD m_wMaxScore;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L30) **field_declaration** `WORD m_wSchoolGate[SCHOOLWARS_SCHOOL_SIZE];`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L32) **field_declaration** `SNATIVEID m_sOutMap;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L33) **field_declaration** `WORD m_wOutGate;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L35) **field_declaration** `float m_fKillVar;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L36) **field_declaration** `float m_fHealVar;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L37) **field_declaration** `float m_fResuVar;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L39) **field_declaration** `float m_fPointVar;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L40) **field_declaration** `WORD m_wBasePointWin;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L41) **field_declaration** `WORD m_wBasePointLoss;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L42) **field_declaration** `WORD m_wMaxRewardPoint;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L44) **field_declaration** `SNATIVEID m_sItemRewardWin;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L45) **field_declaration** `WORD m_wRewardLimitScoreWin;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L47) **field_declaration** `SNATIVEID m_sItemRewardLost;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L48) **field_declaration** `WORD m_wRewardLimitScoreLost;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L51) **field_declaration** `SCHOOLWARS_SCHED_NEXT m_sScheduleNext;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L52) **field_declaration** `SCHOOLWARS_SCHED_VEC m_vecSchedule;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L56) **field_declaration** `bool Load( std::string strFile );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L64) **field_declaration** `void FindScheduleFirst();`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L65) **field_declaration** `bool FindScheduleNext();`

## Function list
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L57) `bool IsRegister()` → [`IsRegister`](../../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L58) `bool IsEnded()` → [`IsEnded`](../../../symbols/9d.md#sym-9d1e36f572c33834b7ef733405069b183e09545c)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L59) `bool IsBattle()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L60) `bool IsReward()` → [`IsReward`](../../../symbols/a1.md#sym-a121438e352d4c9352370136694494b33a879c39)
- [L70–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L70-L96) `GLPVPSchoolWars() : m_emState(SCHOOLWARS_STATE_ENDED) , m_sMap(false) , m_wRegisterTime(0) , m_wBattleTime(0) , m_wRewardTime(0) , m_wLevelReq(1) , m_llContriReq(0) , m_wPlayerLimit(1) , m_wMaxScore(0) , m_sOutMap(false) , m_wOutGate(0) , m_fKillVar(1.0f) , m_fHealVar(0.1f) , m_fResuVar(1.0f) , m_sItemRewardWin(false) , m_wRewardLimitScoreWin(10) , m_sItemRewardLost(false) , m_wRewardLimitScoreLost(10) , m_fPointVar(0.0f) , m_wBasePointWin(0) , m_wBasePointLoss(0) , m_wMaxRewardPoint(0)` → [`GLPVPSchoolWars`](../../../symbols/11.md#sym-1137852538050c6765ca4a4777590f8dfd281f4f)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L98-L101) `virtual ~GLPVPSchoolWars()` → [`~GLPVPSchoolWars`](../../../symbols/b4.md#sym-b4af3499d86d49d11f013f81b44e270c9973aba9)

### IsRegister — [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L57)

`bool IsRegister()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L57) **binary_expression** `m_emState == SCHOOLWARS_STATE_REGISTER`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L57) **call_expression** `bool(m_emState == SCHOOLWARS_STATE_REGISTER)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L57) **return_statement** `return bool(m_emState == SCHOOLWARS_STATE_REGISTER);`

### IsEnded — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L58)

`bool IsEnded()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L58) **binary_expression** `m_emState == SCHOOLWARS_STATE_ENDED`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L58) **call_expression** `bool(m_emState == SCHOOLWARS_STATE_ENDED)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L58) **return_statement** `return bool(m_emState == SCHOOLWARS_STATE_ENDED);`

### IsBattle — [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L59)

`bool IsBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L59) **binary_expression** `m_emState == SCHOOLWARS_STATE_BATTLE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L59) **call_expression** `bool(m_emState == SCHOOLWARS_STATE_BATTLE)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L59) **return_statement** `return bool(m_emState == SCHOOLWARS_STATE_BATTLE);`

### IsReward — [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L60)

`bool IsReward()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L60) **binary_expression** `m_emState == SCHOOLWARS_STATE_REWARD`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L60) **call_expression** `bool(m_emState == SCHOOLWARS_STATE_REWARD)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L60) **return_statement** `return bool(m_emState == SCHOOLWARS_STATE_REWARD);`

### GLPVPSchoolWars — [L70–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L70-L96)

`GLPVPSchoolWars() : m_emState(SCHOOLWARS_STATE_ENDED) , m_sMap(false) , m_wRegisterTime(0) , m_wBattleTime(0) , m_wRewardTime(0) , m_wLevelReq(1) , m_llContriReq(0) , m_wPlayerLimit(1) , m_wMaxScore(0) , m_sOutMap(false) , m_wOutGate(0) , m_fKillVar(1.0f) , m_fHealVar(0.1f) , m_fResuVar(1.0f) , m_sItemRewardWin(false) , m_wRewardLimitScoreWin(10) , m_sItemRewardLost(false) , m_wRewardLimitScoreLost(10) , m_fPointVar(0.0f) , m_wBasePointWin(0) , m_wBasePointLoss(0) , m_wMaxRewardPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L94) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L94) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++i )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L94) **init_declarator** `i=0`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L94) **update_expression** `++i`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L95) **assignment_expression** `m_wSchoolGate[i] = 0`

### ~GLPVPSchoolWars — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L98-L101)

`virtual ~GLPVPSchoolWars()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`bool`](../../../symbols/50.md#sym-5039d155a71c0a5f7a2b2654ad49cb7ee47a8980): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWars.h#L60)
