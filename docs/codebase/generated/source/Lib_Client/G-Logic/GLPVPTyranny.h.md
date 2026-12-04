# RanSource/Lib_Client/G-Logic/GLPVPTyranny.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPTyranny.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h)

- Encoding: `utf-8-sig`; lines: 126
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L11) `GLPVPTyrannyData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h)

## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L14) **class_specifier** `DxLandGate`
- [L16–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L16-L126) **class_specifier** `GLPVPTyranny`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L19) **field_declaration** `TYRANNY_STATE m_emState;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L20) **field_declaration** `SNATIVEID m_sMap;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L22) **field_declaration** `WORD m_wRegisterTime;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L23) **field_declaration** `WORD m_wBattleTime;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L24) **field_declaration** `WORD m_wRewardTime;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L26) **field_declaration** `WORD m_wLevelReq;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L27) **field_declaration** `WORD m_wPlayerLimit;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L28) **field_declaration** `WORD m_wSchoolGate[TYRANNY_SCHOOL_SIZE];`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L30) **field_declaration** `DWORD m_dwDamageCapture;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L31) **field_declaration** `DWORD m_dwDamageBase;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L33) **field_declaration** `SNATIVEID m_sOutMap;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L34) **field_declaration** `WORD m_wOutGate;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L36) **field_declaration** `float m_fDamageVar;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L37) **field_declaration** `float m_fKillVar;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L38) **field_declaration** `float m_fHealVar;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L39) **field_declaration** `float m_fResuVar;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L41) **field_declaration** `float m_fPointVar;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L42) **field_declaration** `WORD m_wBasePointWin;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L43) **field_declaration** `WORD m_wBasePointLoss;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L44) **field_declaration** `WORD m_wMaxRewardPoint;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L46) **field_declaration** `SNATIVEID m_sItemRewardWin;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L47) **field_declaration** `WORD m_wRewardLimitScoreWin;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L49) **field_declaration** `SNATIVEID m_sItemRewardLost;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L50) **field_declaration** `WORD m_wRewardLimitScoreLost;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L52) **field_declaration** `TYRANNY_TOWER_DATA m_sTowerData[TYRANNY_TOWER_SIZE];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L54) **field_declaration** `BOOL m_bRewardBuff;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L55) **field_declaration** `BOOL m_bBattleBuff;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L56) **field_declaration** `TYRANNY_BUFF_DATA m_sRewardBuffMain;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L57) **field_declaration** `TYRANNY_BUFF_DATA m_sRewardBuff[TYRANNY_REWARD_BUFF_NUM];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L58) **field_declaration** `TYRANNY_BUFF_DATA2 m_sBattleBuff[TYRANNY_BATTLE_BUFF_NUM];`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L61) **field_declaration** `TYRANNY_SCHED_NEXT m_sScheduleNext;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L62) **field_declaration** `TYRANNY_SCHED_VEC m_vecSchedule;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L66) **field_declaration** `bool Load( std::string strFile );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L74) **field_declaration** `void FindScheduleFirst();`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L75) **field_declaration** `bool FindScheduleNext();`

## Function list
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L67) `bool IsRegister()` → [`IsRegister`](../../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L68) `bool IsEnded()` → [`IsEnded`](../../../symbols/9d.md#sym-9d1e36f572c33834b7ef733405069b183e09545c)
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L69) `bool IsBattle()` → [`IsBattle`](../../../symbols/b8.md#sym-b8798cc205c2358e4b92929190b2a68c8801ac6e)
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L70) `bool IsReward()` → [`IsReward`](../../../symbols/a1.md#sym-a121438e352d4c9352370136694494b33a879c39)
- [L80–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L80-L120) `GLPVPTyranny() : m_emState(TYRANNY_STATE_ENDED) , m_sMap(false) , m_wRegisterTime(0) , m_wBattleTime(0) , m_wRewardTime(0) , m_wLevelReq(1) , m_wPlayerLimit(1) , m_sOutMap(false) , m_wOutGate(0) , m_dwDamageCapture(2000) , m_dwDamageBase(1000) , m_fDamageVar(0.1f) , m_fKillVar(1.0f) , m_fHealVar(0.1f) , m_fResuVar(1.0f) , m_sItemRewardWin(false) , m_wRewardLimitScoreWin(10) , m_sItemRewardLost(false) , m_wRewardLimitScoreLost(10) , m_fPointVar(0.0f) , m_wBasePointWin(0) , m_wBasePointLoss(0) , m_wMaxRewardPoint(0) , m_bRewardBuff(FALSE) , m_bBattleBuff(FALSE)` → [`GLPVPTyranny`](../../../symbols/9d.md#sym-9dccf460ab86f6494709fac31c1521dcfd304931)
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L122-L125) `virtual ~GLPVPTyranny()` → [`~GLPVPTyranny`](../../../symbols/e9.md#sym-e93f5cb6ff0585fe32a029fc6e66c1b6b19ac841)

### IsRegister — [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L67)

`bool IsRegister()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L67) **binary_expression** `m_emState == TYRANNY_STATE_REGISTER`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L67) **call_expression** `bool(m_emState == TYRANNY_STATE_REGISTER)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L67) **return_statement** `return bool(m_emState == TYRANNY_STATE_REGISTER);`

### IsEnded — [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L68)

`bool IsEnded()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L68) **binary_expression** `m_emState == TYRANNY_STATE_ENDED`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L68) **call_expression** `bool(m_emState == TYRANNY_STATE_ENDED)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L68) **return_statement** `return bool(m_emState == TYRANNY_STATE_ENDED);`

### IsBattle — [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L69)

`bool IsBattle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L69) **binary_expression** `m_emState == TYRANNY_STATE_BATTLE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L69) **call_expression** `bool(m_emState == TYRANNY_STATE_BATTLE)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L69) **return_statement** `return bool(m_emState == TYRANNY_STATE_BATTLE);`

### IsReward — [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L70)

`bool IsReward()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L70) **binary_expression** `m_emState == TYRANNY_STATE_REWARD`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L70) **call_expression** `bool(m_emState == TYRANNY_STATE_REWARD)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L70) **return_statement** `return bool(m_emState == TYRANNY_STATE_REWARD);`

### GLPVPTyranny — [L80–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L80-L120)

`GLPVPTyranny() : m_emState(TYRANNY_STATE_ENDED) , m_sMap(false) , m_wRegisterTime(0) , m_wBattleTime(0) , m_wRewardTime(0) , m_wLevelReq(1) , m_wPlayerLimit(1) , m_sOutMap(false) , m_wOutGate(0) , m_dwDamageCapture(2000) , m_dwDamageBase(1000) , m_fDamageVar(0.1f) , m_fKillVar(1.0f) , m_fHealVar(0.1f) , m_fResuVar(1.0f) , m_sItemRewardWin(false) , m_wRewardLimitScoreWin(10) , m_sItemRewardLost(false) , m_wRewardLimitScoreLost(10) , m_fPointVar(0.0f) , m_wBasePointWin(0) , m_wBasePointLoss(0) , m_wMaxRewardPoint(0) , m_bRewardBuff(FALSE) , m_bBattleBuff(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L107) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L107) **for_statement** `for( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L107) **init_declarator** `i=0`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L107) **update_expression** `++i`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L108) **assignment_expression** `m_wSchoolGate[i] = 0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L110) **binary_expression** `i<TYRANNY_TOWER_SIZE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L110) **for_statement** `for( int i=0; i<TYRANNY_TOWER_SIZE; ++i )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L110) **init_declarator** `i=0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L110) **update_expression** `++i`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L111) **assignment_expression** `m_sTowerData[i] = TYRANNY_TOWER_DATA()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L111) **call_expression** `TYRANNY_TOWER_DATA()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L113) **assignment_expression** `m_sRewardBuffMain = TYRANNY_BUFF_DATA()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L113) **call_expression** `TYRANNY_BUFF_DATA()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L115) **binary_expression** `i<TYRANNY_REWARD_BUFF_NUM`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L115) **for_statement** `for( int i=0; i<TYRANNY_REWARD_BUFF_NUM; ++i )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L115) **init_declarator** `i=0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L115) **update_expression** `++i`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L116) **assignment_expression** `m_sRewardBuff[i] = TYRANNY_BUFF_DATA()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L116) **call_expression** `TYRANNY_BUFF_DATA()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L118) **binary_expression** `i<TYRANNY_BATTLE_BUFF_NUM`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L118) **for_statement** `for( int i=0; i<TYRANNY_BATTLE_BUFF_NUM; ++i )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L118) **init_declarator** `i=0`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L118) **update_expression** `++i`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L119) **assignment_expression** `m_sBattleBuff[i] = TYRANNY_BUFF_DATA2()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L119) **call_expression** `TYRANNY_BUFF_DATA2()`

### ~GLPVPTyranny — [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L122-L125)

`virtual ~GLPVPTyranny()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`TYRANNY_BUFF_DATA`](../../../symbols/f5.md#sym-f53fa694ddbc8a595ce5e70e449d153ac9b6137e): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L113), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L116)
- [`TYRANNY_BUFF_DATA2`](../../../symbols/6a.md#sym-6a7afb9686caacb853fe9479025848c2ac7ce4c6): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L119)
- [`TYRANNY_TOWER_DATA`](../../../symbols/dd.md#sym-dd11a56972be3ffee0ff32114c76daca43a38efe): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L111)
- [`bool`](../../../symbols/50.md#sym-5039d155a71c0a5f7a2b2654ad49cb7ee47a8980): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyranny.h#L70)
