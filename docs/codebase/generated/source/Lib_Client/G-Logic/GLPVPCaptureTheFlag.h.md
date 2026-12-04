# RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h)

- Encoding: `utf-8-sig`; lines: 111
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L11) `GLPVPCaptureTheFlagData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h)

## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L14) **class_specifier** `DxLandGate`
- [L16–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L16-L111) **class_specifier** `GLPVPCaptureTheFlag`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L19) **field_declaration** `CAPTURE_THE_FLAG_STATE m_emState;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L20) **field_declaration** `SNATIVEID m_sMap;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L22) **field_declaration** `WORD m_wRegisterTime;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L23) **field_declaration** `WORD m_wBattleTime;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L24) **field_declaration** `WORD m_wRewardTime;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L26) **field_declaration** `WORD m_wLevelReq;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L27) **field_declaration** `WORD m_wPlayerLimit;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L28) **field_declaration** `LONGLONG m_llContributionReq;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L30) **field_declaration** `WORD m_wMaxScore;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L31) **field_declaration** `WORD m_wBalancer;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L32) **field_declaration** `WORD m_wTeamGate[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L34) **field_declaration** `SNATIVEID m_sOutMap;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L35) **field_declaration** `WORD m_wOutGate;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L37) **field_declaration** `float m_fFlagVar;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L38) **field_declaration** `float m_fKillVar;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L39) **field_declaration** `float m_fHealVar;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L40) **field_declaration** `float m_fResuVar;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L42) **field_declaration** `float m_fPointVar;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L43) **field_declaration** `WORD m_wBasePointWin;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L44) **field_declaration** `WORD m_wBasePointLoss;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L45) **field_declaration** `WORD m_wMaxRewardPoint;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L47) **field_declaration** `SNATIVEID m_sItemRewardWin;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L48) **field_declaration** `WORD m_wRewardLimitScoreWin;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L50) **field_declaration** `SNATIVEID m_sItemRewardLost;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L51) **field_declaration** `WORD m_wRewardLimitScoreLost;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L54) **field_declaration** `CAPTURE_THE_FLAG_SCHED_NEXT m_sScheduleNext;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L55) **field_declaration** `CAPTURE_THE_FLAG_SCHED_VEC m_vecSchedule;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L57) **field_declaration** `SNATIVEID m_sFlagCrow[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L60) **field_declaration** `bool Load( std::string strFile );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L68) **field_declaration** `void FindScheduleFirst();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L69) **field_declaration** `bool FindScheduleNext();`

## Function list
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L61) `bool IsRegister()` → [`IsRegister`](../../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868)
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L62) `bool IsEnded()` → [`IsEnded`](../../../symbols/9d.md#sym-9d1e36f572c33834b7ef733405069b183e09545c)
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L63) `bool IsBattle()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L64) `bool IsReward()` → [`IsReward`](../../../symbols/a1.md#sym-a121438e352d4c9352370136694494b33a879c39)
- [L74–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L74-L105) `GLPVPCaptureTheFlag() : m_emState(CAPTURE_THE_FLAG_STATE_ENDED) , m_sMap(false) , m_wRegisterTime(0) , m_wBattleTime(0) , m_wRewardTime(0) , m_wLevelReq(1) , m_wPlayerLimit(1) , m_llContributionReq(0) , m_wMaxScore(0) , m_wBalancer(0) , m_sOutMap(false) , m_wOutGate(0) , m_fFlagVar(1.0f) , m_fKillVar(1.0f) , m_fHealVar(0.1f) , m_fResuVar(1.0f) , m_sItemRewardWin(false) , m_wRewardLimitScoreWin(10) , m_sItemRewardLost(false) , m_wRewardLimitScoreLost(10) , m_fPointVar(0.0f) , m_wBasePointWin(0) , m_wBasePointLoss(0) , m_wMaxRewardPoint(0)` → [`GLPVPCaptureTheFlag`](../../../symbols/99.md#sym-992656a382d56dc78920e34724be0c16722a65b3)
- [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L107-L110) `virtual ~GLPVPCaptureTheFlag()` → [`~GLPVPCaptureTheFlag`](../../../symbols/24.md#sym-248d9d087cf3484a4f648b8fb5972d8372099f62)

### IsRegister — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L61)

`bool IsRegister()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L61) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_REGISTER`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L61) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_REGISTER)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L61) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_REGISTER);`

### IsEnded — [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L62)

`bool IsEnded()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L62) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_ENDED`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L62) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_ENDED)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L62) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_ENDED);`

### IsBattle — [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L63)

`bool IsBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L63) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_BATTLE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L63) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_BATTLE)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L63) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_BATTLE);`

### IsReward — [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L64)

`bool IsReward()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L64) **binary_expression** `m_emState == CAPTURE_THE_FLAG_STATE_REWARD`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L64) **call_expression** `bool(m_emState == CAPTURE_THE_FLAG_STATE_REWARD)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L64) **return_statement** `return bool(m_emState == CAPTURE_THE_FLAG_STATE_REWARD);`

### GLPVPCaptureTheFlag — [L74–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L74-L105)

`GLPVPCaptureTheFlag() : m_emState(CAPTURE_THE_FLAG_STATE_ENDED) , m_sMap(false) , m_wRegisterTime(0) , m_wBattleTime(0) , m_wRewardTime(0) , m_wLevelReq(1) , m_wPlayerLimit(1) , m_llContributionReq(0) , m_wMaxScore(0) , m_wBalancer(0) , m_sOutMap(false) , m_wOutGate(0) , m_fFlagVar(1.0f) , m_fKillVar(1.0f) , m_fHealVar(0.1f) , m_fResuVar(1.0f) , m_sItemRewardWin(false) , m_wRewardLimitScoreWin(10) , m_sItemRewardLost(false) , m_wRewardLimitScoreLost(10) , m_fPointVar(0.0f) , m_wBasePointWin(0) , m_wBasePointLoss(0) , m_wMaxRewardPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L100) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L100) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L100) **init_declarator** `i=0`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L100) **update_expression** `++i`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L102) **assignment_expression** `m_wTeamGate[i] = 0`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L103) **assignment_expression** `m_sFlagCrow[i] = NATIVEID_NULL()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L103) **call_expression** `NATIVEID_NULL()`

### ~GLPVPCaptureTheFlag — [L107–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L107-L110)

`virtual ~GLPVPCaptureTheFlag()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L103)
- [`bool`](../../../symbols/50.md#sym-5039d155a71c0a5f7a2b2654ad49cb7ee47a8980): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlag.h#L64)
