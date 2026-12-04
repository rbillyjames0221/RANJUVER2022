# RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h

Source: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h)

- Encoding: `utf-8-sig`; lines: 49
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L12-L13) **preproc_def** `#define CAPTURE_THE_FLAG_SCHEDULE_NONE UINT_MAX`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L13-L14) **preproc_def** `#define CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE 33 //similar to CHAR_SZNAME`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L14-L15) **preproc_def** `#define CAPTURE_THE_FLAG_PLAYER_NULL 0xFFFFFFFF //similar to GAEAID_NULL`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L15-L16) **preproc_def** `#define CAPTURE_THE_FLAG_MINI_RANKING_NUM 10 //top rankings size`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L16-L17) **preproc_def** `#define CAPTURE_THE_FLAG_REVIVE_TIME 10.0f //revive time`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L17-L18) **preproc_def** `#define CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM 32 //agent to field player data`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L18-L19) **preproc_def** `#define CAPTURE_THE_FLAG_PACKET_RANK_NUM 26 //field to client ranking data`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L19-L20) **preproc_def** `#define CAPTURE_THE_FLAG_REG_NUM_BRD_TIME 10.0f //time to broadcast member num`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L20-L21) **preproc_def** `#define CAPTURE_THE_FLAG_DETECT_GATE_TIMER 2.0f //time to detect gate`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L21-L22) **preproc_def** `#define CAPTURE_THE_FLAG_HOLD_MAX_TIME 60.0f //max time to hold flag`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L22-L23) **preproc_def** `#define CAPTURE_THE_FLAG_FLAG_POS_BRD_TIME 2.0f //to to check holder status`
- [L24–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L24-L31) **enum_specifier** `CAPTURE_THE_FLAG_STATE`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L26) **enumerator** `CAPTURE_THE_FLAG_STATE_ENDED = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L27) **enumerator** `CAPTURE_THE_FLAG_STATE_REGISTER = 1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L28) **enumerator** `CAPTURE_THE_FLAG_STATE_BATTLE = 2`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L29) **enumerator** `CAPTURE_THE_FLAG_STATE_REWARD = 3`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L30) **enumerator** `CAPTURE_THE_FLAG_STATE_SIZE = 4`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L35) **enumerator** `CAPTURE_THE_FLAG_TEAM_A = 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L36) **enumerator** `CAPTURE_THE_FLAG_TEAM_B = 1`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L37) **enumerator** `CAPTURE_THE_FLAG_TEAM_SIZE = 2`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L38) **enumerator** `CAPTURE_THE_FLAG_INFO_SCHOOL_SIZE = 3`
- [L41–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L41-L49) **enum_specifier** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L43) **enumerator** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_NONE = 0`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L44) **enumerator** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_TIMEOUT = 1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L45) **enumerator** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_LEFTBATTLE = 2`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L46) **enumerator** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_DEAD = 3`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L47) **enumerator** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_CAPTURE = 4`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L48) **enumerator** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_SCORE = 5`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L12) `#define CAPTURE_THE_FLAG_SCHEDULE_NONE UINT_MAX`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L13) `#define CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE 33`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L14) `#define CAPTURE_THE_FLAG_PLAYER_NULL 0xFFFFFFFF`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L15) `#define CAPTURE_THE_FLAG_MINI_RANKING_NUM 10`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L16) `#define CAPTURE_THE_FLAG_REVIVE_TIME 10.0f`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L17) `#define CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM 32`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L18) `#define CAPTURE_THE_FLAG_PACKET_RANK_NUM 26`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L19) `#define CAPTURE_THE_FLAG_REG_NUM_BRD_TIME 10.0f`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L20) `#define CAPTURE_THE_FLAG_DETECT_GATE_TIMER 2.0f`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L21) `#define CAPTURE_THE_FLAG_HOLD_MAX_TIME 60.0f`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L22) `#define CAPTURE_THE_FLAG_FLAG_POS_BRD_TIME 2.0f`

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L26) `CAPTURE_THE_FLAG_STATE_ENDED = 0,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L27) `CAPTURE_THE_FLAG_STATE_REGISTER = 1,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L28) `CAPTURE_THE_FLAG_STATE_BATTLE = 2,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L29) `CAPTURE_THE_FLAG_STATE_REWARD = 3,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L30) `CAPTURE_THE_FLAG_STATE_SIZE = 4,`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L35) `CAPTURE_THE_FLAG_TEAM_A = 0,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L36) `CAPTURE_THE_FLAG_TEAM_B = 1,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L37) `CAPTURE_THE_FLAG_TEAM_SIZE = 2,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L38) `CAPTURE_THE_FLAG_INFO_SCHOOL_SIZE = 3,`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L43) `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_NONE = 0,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L44) `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_TIMEOUT = 1,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L45) `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_LEFTBATTLE = 2,`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L46) `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_DEAD = 3,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L47) `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_CAPTURE = 4,`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h#L48) `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_SCORE = 5,`
