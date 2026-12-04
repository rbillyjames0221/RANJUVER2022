# RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h)

- Encoding: `utf-8-sig`; lines: 665
- Parsed function definitions: 41; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L4) `GLContrlCaptureTheFlagMsgEnum.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsgEnum.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L5) `GLPVPCaptureTheFlagData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagData.h)

## Types, fields, declarations, enumerators and macros
- [L11–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L11-L23) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2FC_STATE_REGISTER`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L13) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L14) **field_declaration** `float fTime;`
- [L25–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L25-L41) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2FC_STATE_BATTLE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L27) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L28) **field_declaration** `float fTime;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L29) **field_declaration** `WORD wPlayerNum[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L43–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L43-L57) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2FC_STATE_REWARD`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L45) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L46) **field_declaration** `float fTime;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L47) **field_declaration** `WORD wWinnerTeam;`
- [L59–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L59-L69) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2FC_STATE_ENDED`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L61) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L71–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L71-L83) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2C_TOBATTLE_TIME`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L73) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L74) **field_declaration** `WORD wTime;`
- [L85–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L85-L96) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2FC_NEXTSCHED`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L87) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L88) **field_declaration** `CAPTURE_THE_FLAG_SCHED_NEXT sScheduleNext;`
- [L98–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L98-L112) **struct_specifier** `SNET_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L100) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L101) **field_declaration** `DWORD dwCharID;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L102) **field_declaration** `BOOL bEventMap;`
- [L114–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L114-L149) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2C_BATTLEINFO_PC`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L116) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L117) **field_declaration** `CAPTURE_THE_FLAG_SCHED_NEXT sScheduleNext;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L118) **field_declaration** `CAPTURE_THE_FLAG_STATE emState;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L119) **field_declaration** `float fRemain;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L120) **field_declaration** `WORD wLevelReq;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L121) **field_declaration** `LONGLONG llContributionReq;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L122) **field_declaration** `WORD wPlayerLimit;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L123) **field_declaration** `WORD wMaxScore;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L124) **field_declaration** `WORD wBattleTime;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L125) **field_declaration** `bool bRegistered;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L126) **field_declaration** `WORD wTeam;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L127) **field_declaration** `WORD wPlayerNum[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L151–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L151-L171) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_C2A_REGISTER_REQ`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L153) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L154) **field_declaration** `DWORD dwCharID;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L155) **field_declaration** `WORD wLevel;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L156) **field_declaration** `LONGLONG llContributionReq;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L157) **field_declaration** `BOOL bRegister;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L158) **field_declaration** `WORD wTeam;`
- [L173–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L173-L191) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2C_REGISTER_FB`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L175) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L176) **field_declaration** `CAPTURE_THE_FLAG_REGISTER_FB emFB;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L177) **field_declaration** `WORD wTeam;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L178) **field_declaration** `WORD wPlayerNum[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L193–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L193-L207) **struct_specifier** `SNET_CAPTURE_THE_FLAG_A2C_PLAYER_NUM`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L195) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L196) **field_declaration** `WORD wPlayerNum[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L209–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L209-L223) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_TEAM`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L211) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L212) **field_declaration** `DWORD dwCharID;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L213) **field_declaration** `WORD wTeam;`
- [L225–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L225-L235) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_TEAM_BRD`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L227) **field_declaration** `WORD wTeam;`
- [L237–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L237-L249) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_C2A_REJOIN_REQ`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L239) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L240) **field_declaration** `DWORD dwCharID;`
- [L251–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L251-L263) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2C_REJOIN_FB`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L253) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L254) **field_declaration** `CAPTURE_THE_FLAG_REJOIN_FB emFB;`
- [L265–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L265-L283) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2F_MAP_MOVE`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L267) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L268) **field_declaration** `SNATIVEID nidMAP;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L269) **field_declaration** `DWORD dwCharID;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L270) **field_declaration** `D3DXVECTOR3 vPos;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L271) **field_declaration** `BOOL bCurMapCheck;`
- [L285–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L285-L297) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L287) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L288) **field_declaration** `DWORD dwCharID;`
- [L299–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L299-L331) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_DATA`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L301) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L302) **field_declaration** `WORD wRankNum;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L303) **field_declaration** `CAPTURE_THE_FLAG_REGISTER_DATA sPlayerData[CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM];`
- [L333–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L333-L345) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_C2F_REVIVE_REQ`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L335) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L336) **field_declaration** `DWORD dwCharID;`
- [L347–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L347-L359) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L349) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L350) **field_declaration** `DWORD dwCharID;`
- [L361–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L361-L381) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2C_SCORE_INFO`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L363) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L364) **field_declaration** `WORD wLastWinner;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L365) **field_declaration** `CAPTURE_THE_FLAG_SCORE_DATA sScore[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L366) **field_declaration** `BOOL bFlagHold[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L383–416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L383-L416) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_UPDATE`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L385) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L386) **field_declaration** `WORD wRankNum;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L387) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA sPlayerData[CAPTURE_THE_FLAG_PACKET_RANK_NUM];`
- [L418–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L418-L433) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_END`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L420) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L421) **field_declaration** `WORD wPlayerNum[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L435–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L435-L462) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2A_RANKINFO_PC`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L437) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L438) **field_declaration** `WORD wRankNum;`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L439) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA sPlayerData[CAPTURE_THE_FLAG_MINI_RANKING_NUM];`
- [L464–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L464-L477) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2C_RANKINFO_PC`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L466) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L467) **field_declaration** `WORD wLastWinner;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L468) **field_declaration** `CAPTURE_THE_FLAG_PLAYER_DATA sPlayerData[CAPTURE_THE_FLAG_MINI_RANKING_NUM];`
- [L479–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L479-L493) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2A_KILL_UPDATE`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L481) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L482) **field_declaration** `WORD wTeamKilled;`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L483) **field_declaration** `WORD wTeamKiller;`
- [L495–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L495-L507) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L497) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L498) **field_declaration** `WORD wTeam;`
- [L509–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L509-L527) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2F_CAPTURE_UPDATE`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L511) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L512) **field_declaration** `CAPTURE_THE_FLAG_SCORE_DATA sScore[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L513) **field_declaration** `WORD wTeam;`
- [L529–547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L529-L547) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_CAPTURE_UPDATE`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L531) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L532) **field_declaration** `CAPTURE_THE_FLAG_SCORE_DATA sScore[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L533) **field_declaration** `WORD wTeam;`
- [L549–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L549-L563) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_A2F_WINNER`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L551) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L552) **field_declaration** `WORD wLastWinner;`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L553) **field_declaration** `BOOL bFullCapture;`
- [L565–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L565-L579) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_WINNER`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L567) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L568) **field_declaration** `WORD wLastWinner;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L569) **field_declaration** `BOOL bFullCapture;`
- [L581–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L581-L595) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_C2F_FLAG_ACTION_CAPTURE`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L583) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L584) **field_declaration** `DWORD dwGlobID;`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L585) **field_declaration** `DWORD dwCharID;`
- [L597–611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L597-L611) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2A_FLAG_HOLD`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L599) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L600) **field_declaration** `WORD wTeam;`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L601) **field_declaration** `BOOL bHold;`
- [L613–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L613-L634) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_HOLD`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L615) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L616) **field_declaration** `CAPTURE_THE_FLAG_FLAG_HOLD_STATUS emStatus;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L617) **field_declaration** `WORD wTeam;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L618) **field_declaration** `BOOL bFlagHold[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L619) **field_declaration** `char szName[CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE];`
- [L636–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L636-L645) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_FLAG_HOLD`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L638) **field_declaration** `bool bHold;`
- [L647–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L647-L661) **struct_specifier** `SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_POSITION`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L649) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L650) **field_declaration** `STARGETID sFlagTarget[CAPTURE_THE_FLAG_TEAM_SIZE];`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L16-L22) `SNET_CAPTURE_THE_FLAG_A2FC_STATE_REGISTER () : fTime(0.0f)` → [`SNET_CAPTURE_THE_FLAG_A2FC_STATE_REGISTER`](../../../symbols/da.md#sym-da6b8db9fbdc14c75cacb981e712f8254b9edde7)
- [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L31-L40) `SNET_CAPTURE_THE_FLAG_A2FC_STATE_BATTLE () : fTime(0.0f)` → [`SNET_CAPTURE_THE_FLAG_A2FC_STATE_BATTLE`](../../../symbols/0a.md#sym-0a3aad0aad2956d613db2efd80bcd3a7f649eb9f)
- [L49–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L49-L56) `SNET_CAPTURE_THE_FLAG_A2FC_STATE_REWARD () : fTime(0.0f) , wWinnerTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNET_CAPTURE_THE_FLAG_A2FC_STATE_REWARD`](../../../symbols/50.md#sym-50c7fe06d3821ef4c3b75b5368808d62263c9168)
- [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L63-L68) `SNET_CAPTURE_THE_FLAG_A2FC_STATE_ENDED ()` → [`SNET_CAPTURE_THE_FLAG_A2FC_STATE_ENDED`](../../../symbols/fe.md#sym-fe6572fe92daf909a8f064a9c6cddf3b3614813f)
- [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L76-L82) `SNET_CAPTURE_THE_FLAG_A2C_TOBATTLE_TIME () : wTime(0)` → [`SNET_CAPTURE_THE_FLAG_A2C_TOBATTLE_TIME`](../../../symbols/de.md#sym-de6fb55ca6b7eb6802e3a9684196848d7b969ee7)
- [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L90-L95) `SNET_CAPTURE_THE_FLAG_A2FC_NEXTSCHED ()` → [`SNET_CAPTURE_THE_FLAG_A2FC_NEXTSCHED`](../../../symbols/c8.md#sym-c826e9abfa9c7e22eaff202b722986192a5c6ec2)
- [L104–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L104-L111) `SNET_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC () : dwCharID(GAEAID_NULL) , bEventMap(FALSE)` → [`SNET_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC`](../../../symbols/36.md#sym-36f8c558724b8e1c346f2f30ca66c0c3ff9c6d69)
- [L129–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L129-L148) `SNET_CAPTURE_THE_FLAG_A2C_BATTLEINFO_PC () : emState(CAPTURE_THE_FLAG_STATE_ENDED) , fRemain(0.0f) , wLevelReq(0) , llContributionReq(0) , wPlayerLimit(0) , wMaxScore(0) , wBattleTime(0) , bRegistered(false) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNET_CAPTURE_THE_FLAG_A2C_BATTLEINFO_PC`](../../../symbols/cb.md#sym-cb66c98800fd54b7715b851874e51c1984c30f31)
- [L160–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L160-L170) `SNETPC_CAPTURE_THE_FLAG_C2A_REGISTER_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wLevel(1) , llContributionReq(0) , bRegister(FALSE) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_C2A_REGISTER_REQ`](../../../symbols/f9.md#sym-f9b8922f988443c663999f87f710f60faf677025)
- [L180–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L180-L190) `SNETPC_CAPTURE_THE_FLAG_A2C_REGISTER_FB() : emFB(CAPTURE_THE_FLAG_REGISTER_FB_FAILED) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_A2C_REGISTER_FB`](../../../symbols/6f.md#sym-6f8278c7b375e6c3ab5bfe131285d9fd865ce4e2)
- [L198–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L198-L206) `SNET_CAPTURE_THE_FLAG_A2C_PLAYER_NUM ()` → [`SNET_CAPTURE_THE_FLAG_A2C_PLAYER_NUM`](../../../symbols/d9.md#sym-d90e00f5f45aa5577f8cc3200962feab142f2566)
- [L215–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L215-L222) `SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_TEAM () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_TEAM`](../../../symbols/51.md#sym-516e0dfa93bddf3edbc6f53ad696003bb15b6a24)
- [L229–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L229-L234) `SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_TEAM_BRD () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_TEAM_BRD`](../../../symbols/4d.md#sym-4d6af6d83473df5e28127fbc47e5ca01eb5f8b07)
- [L242–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L242-L248) `SNETPC_CAPTURE_THE_FLAG_C2A_REJOIN_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)` → [`SNETPC_CAPTURE_THE_FLAG_C2A_REJOIN_REQ`](../../../symbols/84.md#sym-8436b6477a87eb62b5904c8c05d7bb2fb2c7a422)
- [L256–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L256-L262) `SNETPC_CAPTURE_THE_FLAG_A2C_REJOIN_FB() : emFB(CAPTURE_THE_FLAG_REJOIN_FB_FAILED)` → [`SNETPC_CAPTURE_THE_FLAG_A2C_REJOIN_FB`](../../../symbols/77.md#sym-773a8194284ae1165be510fe808024ed54d089f5)
- [L273–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L273-L282) `SNETPC_CAPTURE_THE_FLAG_A2F_MAP_MOVE () : nidMAP(false), dwCharID(GAEAID_NULL), vPos(0.0f,0.0f,0.0f), bCurMapCheck(FALSE)` → [`SNETPC_CAPTURE_THE_FLAG_A2F_MAP_MOVE`](../../../symbols/30.md#sym-30ac26429211ecbfda606f7be8624d672d841006)
- [L290–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L290-L296) `SNETPC_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)` → [`SNETPC_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ`](../../../symbols/e4.md#sym-e4cca029499baf8f7372ee0344d18defd0f24b30)
- [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L305-L311) `SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_DATA () : wRankNum(0)` → [`SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_DATA`](../../../symbols/c6.md#sym-c61d4319b760da70fc162f1fe9520fc043506de0)
- [L313–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L313-L322) `BOOL ADDRANK ( const CAPTURE_THE_FLAG_REGISTER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L324–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L324-L330) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L338–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L338-L344) `SNETPC_CAPTURE_THE_FLAG_C2F_REVIVE_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)` → [`SNETPC_CAPTURE_THE_FLAG_C2F_REVIVE_REQ`](../../../symbols/af.md#sym-af28170bd552698110553333342978ab9373daa8)
- [L352–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L352-L358) `SNETPC_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)` → [`SNETPC_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ`](../../../symbols/2c.md#sym-2c9cc9bcd75737fe54fd6972075332d3f63826c0)
- [L368–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L368-L380) `SNETPC_CAPTURE_THE_FLAG_A2C_SCORE_INFO () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_A2C_SCORE_INFO`](../../../symbols/00.md#sym-00ab50cde83ad168b592cb06603f41af0d5feb29)
- [L389–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L389-L395) `SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_UPDATE () : wRankNum(0)` → [`SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_UPDATE`](../../../symbols/bc.md#sym-bc3d8e4044dcb0fc3d19ba57049a45bd9f3f1852)
- [L397–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L397-L407) `BOOL ADDRANK ( const CAPTURE_THE_FLAG_PLAYER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L409–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L409-L415) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L423–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L423-L432) `SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_END ()` → [`SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_END`](../../../symbols/bb.md#sym-bbd6bd809887a7e09cfe05e5336ba106d1cf1b7c)
- [L441–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L441-L447) `SNETPC_CAPTURE_THE_FLAG_F2A_RANKINFO_PC () : wRankNum(0)` → [`SNETPC_CAPTURE_THE_FLAG_F2A_RANKINFO_PC`](../../../symbols/76.md#sym-7654ad46b82fb70a9d7d7cc37adf9da7191648ee)
- [L449–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L449-L461) `bool ADDRANK ( const CAPTURE_THE_FLAG_PLAYER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L470–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L470-L476) `SNETPC_CAPTURE_THE_FLAG_A2C_RANKINFO_PC () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_A2C_RANKINFO_PC`](../../../symbols/b2.md#sym-b2571da56fd2e54475ea243a25bf989b87456f32)
- [L485–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L485-L492) `SNETPC_CAPTURE_THE_FLAG_F2A_KILL_UPDATE () : wTeamKilled(CAPTURE_THE_FLAG_TEAM_SIZE) , wTeamKiller(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_F2A_KILL_UPDATE`](../../../symbols/4f.md#sym-4f1b8ff6f61df41dd0bb4b0b36e0fcfbd7c08f8d)
- [L500–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L500-L506) `SNETPC_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE`](../../../symbols/d6.md#sym-d690a5b7c2b55b7cd63975083916a78e63d4d5e9)
- [L515–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L515-L526) `SNETPC_CAPTURE_THE_FLAG_A2F_CAPTURE_UPDATE () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_A2F_CAPTURE_UPDATE`](../../../symbols/a4.md#sym-a497989ba2b06a23f908609102a4774099d4806f)
- [L535–546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L535-L546) `SNETPC_CAPTURE_THE_FLAG_F2C_CAPTURE_UPDATE () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_F2C_CAPTURE_UPDATE`](../../../symbols/46.md#sym-46db891b2302e3409719ddf5b46760f202fcc6b7)
- [L555–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L555-L562) `SNETPC_CAPTURE_THE_FLAG_A2F_WINNER () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE) , bFullCapture(FALSE)` → [`SNETPC_CAPTURE_THE_FLAG_A2F_WINNER`](../../../symbols/6b.md#sym-6b0e19dc9d6772c086f8184aa3f30dd2ed21071b)
- [L571–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L571-L578) `SNETPC_CAPTURE_THE_FLAG_F2C_WINNER () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE) , bFullCapture(FALSE)` → [`SNETPC_CAPTURE_THE_FLAG_F2C_WINNER`](../../../symbols/38.md#sym-38e0e72a4280ad641d895625f733b2eb3745836f)
- [L587–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L587-L594) `SNETPC_CAPTURE_THE_FLAG_C2F_FLAG_ACTION_CAPTURE () : dwGlobID(CAPTURE_THE_FLAG_PLAYER_NULL) , dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)` → [`SNETPC_CAPTURE_THE_FLAG_C2F_FLAG_ACTION_CAPTURE`](../../../symbols/fc.md#sym-fc991a55faaa2b5913c43ded06d58c3c5f1e6d4d)
- [L603–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L603-L610) `SNETPC_CAPTURE_THE_FLAG_F2A_FLAG_HOLD () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , bHold(FALSE)` → [`SNETPC_CAPTURE_THE_FLAG_F2A_FLAG_HOLD`](../../../symbols/4e.md#sym-4ea943a69497231027abdf3273c8d1a559fc7cce)
- [L621–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L621-L633) `SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_HOLD () : emStatus(CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_NONE) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)` → [`SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_HOLD`](../../../symbols/36.md#sym-3605c4bfbda8fd17eca7db3d7a67fb69c0095aec)
- [L640–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L640-L644) `SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_FLAG_HOLD () : bHold(false)` → [`SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_FLAG_HOLD`](../../../symbols/f8.md#sym-f86af4643d2c169c1c3a728704a68a745b2cec51)
- [L652–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L652-L660) `SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_POSITION ()` → [`SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_POSITION`](../../../symbols/bd.md#sym-bd45847e8dc4286250304e90e1d27cd92f7ba683)

### SNET_CAPTURE_THE_FLAG_A2FC_STATE_REGISTER — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L16-L22)

`SNET_CAPTURE_THE_FLAG_A2FC_STATE_REGISTER () : fTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L19) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L19) **sizeof_expression** `sizeof(*this)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L20) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2FC_STATE_REGISTER`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L21) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L21) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2FC_STATE_BATTLE — [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L31-L40)

`SNET_CAPTURE_THE_FLAG_A2FC_STATE_BATTLE () : fTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L34) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L34) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L34) **init_declarator** `i=0`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L34) **update_expression** `++i`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L35) **assignment_expression** `wPlayerNum[i] = 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L37) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L37) **sizeof_expression** `sizeof(*this)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L38) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2FC_STATE_BATTLE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L39) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L39) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2FC_STATE_REWARD — [L49–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L49-L56)

`SNET_CAPTURE_THE_FLAG_A2FC_STATE_REWARD () : fTime(0.0f) , wWinnerTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L53) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L53) **sizeof_expression** `sizeof(*this)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L54) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2FC_STATE_REWARD`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L55) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L55) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2FC_STATE_ENDED — [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L63-L68)

`SNET_CAPTURE_THE_FLAG_A2FC_STATE_ENDED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L65) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L65) **sizeof_expression** `sizeof(*this)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L66) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2FC_STATE_ENDED`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L67) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L67) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2C_TOBATTLE_TIME — [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L76-L82)

`SNET_CAPTURE_THE_FLAG_A2C_TOBATTLE_TIME () : wTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L79) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L79) **sizeof_expression** `sizeof(*this)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L80) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_TOBATTLE_TIME`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L81) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L81) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2FC_NEXTSCHED — [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L90-L95)

`SNET_CAPTURE_THE_FLAG_A2FC_NEXTSCHED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L92) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L92) **sizeof_expression** `sizeof(*this)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L93) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2FC_NEXTSCHED`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L94) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L94) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC — [L104–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L104-L111)

`SNET_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC () : dwCharID(GAEAID_NULL) , bEventMap(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L108) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L108) **sizeof_expression** `sizeof(*this)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L109) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_BATTLEINFO_PC`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L110) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L110) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2C_BATTLEINFO_PC — [L129–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L129-L148)

`SNET_CAPTURE_THE_FLAG_A2C_BATTLEINFO_PC () : emState(CAPTURE_THE_FLAG_STATE_ENDED) , fRemain(0.0f) , wLevelReq(0) , llContributionReq(0) , wPlayerLimit(0) , wMaxScore(0) , wBattleTime(0) , bRegistered(false) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L140) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L140) **for_statement** `for ( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L140) **init_declarator** `i=0`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L140) **update_expression** `++i`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L142) **assignment_expression** `wPlayerNum[i] = 0`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L145) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L145) **sizeof_expression** `sizeof(*this)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L146) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_BATTLEINFO_PC`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L147) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L147) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_C2A_REGISTER_REQ — [L160–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L160-L170)

`SNETPC_CAPTURE_THE_FLAG_C2A_REGISTER_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wLevel(1) , llContributionReq(0) , bRegister(FALSE) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L167) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L167) **sizeof_expression** `sizeof(*this)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L168) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_REGISTER_REQ`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L169) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L169) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2C_REGISTER_FB — [L180–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L180-L190)

`SNETPC_CAPTURE_THE_FLAG_A2C_REGISTER_FB() : emFB(CAPTURE_THE_FLAG_REGISTER_FB_FAILED) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L184) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L184) **for_statement** `for ( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L184) **init_declarator** `i=0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L184) **update_expression** `++i`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L185) **assignment_expression** `wPlayerNum[i] = 0`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L187) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L187) **sizeof_expression** `sizeof(*this)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L188) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_REGISTER_FB`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L189) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L189) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_CAPTURE_THE_FLAG_A2C_PLAYER_NUM — [L198–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L198-L206)

`SNET_CAPTURE_THE_FLAG_A2C_PLAYER_NUM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L200) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L200) **for_statement** `for ( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L200) **init_declarator** `i=0`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L200) **update_expression** `++i`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L201) **assignment_expression** `wPlayerNum[i] = 0`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L203) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L203) **sizeof_expression** `sizeof(*this)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L204) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_PLAYER_NUM`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L205) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L205) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_TEAM — [L215–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L215-L222)

`SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_TEAM () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L219) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L219) **sizeof_expression** `sizeof(*this)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L220) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2F_PLAYER_TEAM`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L221) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L221) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_TEAM_BRD — [L229–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L229-L234)

`SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_TEAM_BRD () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L232) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L232) **sizeof_expression** `sizeof(*this)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L233) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_PLAYER_TEAM_BRD`

### SNETPC_CAPTURE_THE_FLAG_C2A_REJOIN_REQ — [L242–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L242-L248)

`SNETPC_CAPTURE_THE_FLAG_C2A_REJOIN_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L245) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L245) **sizeof_expression** `sizeof(*this)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L246) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_REJOIN_REQ`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L247) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L247) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2C_REJOIN_FB — [L256–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L256-L262)

`SNETPC_CAPTURE_THE_FLAG_A2C_REJOIN_FB() : emFB(CAPTURE_THE_FLAG_REJOIN_FB_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L259) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L259) **sizeof_expression** `sizeof(*this)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L260) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_REJOIN_FB`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L261) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L261) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2F_MAP_MOVE — [L273–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L273-L282)

`SNETPC_CAPTURE_THE_FLAG_A2F_MAP_MOVE () : nidMAP(false), dwCharID(GAEAID_NULL), vPos(0.0f,0.0f,0.0f), bCurMapCheck(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L279) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L279) **sizeof_expression** `sizeof(*this)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L280) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2F_MAP_MOVE`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L281) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L281) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ — [L290–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L290-L296)

`SNETPC_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L293) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L293) **sizeof_expression** `sizeof(*this)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L294) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_MAPEXIT_REQ`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L295) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L295) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_DATA — [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L305-L311)

`SNETPC_CAPTURE_THE_FLAG_A2F_PLAYER_DATA () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L308) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L308) **sizeof_expression** `sizeof(*this)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L309) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2F_PLAYER_DATA`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L310) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L310) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L313–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L313-L322)

`BOOL ADDRANK ( const CAPTURE_THE_FLAG_REGISTER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L315) **binary_expression** `wRankNum == CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L315) **if_statement** `if ( wRankNum == CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L315) **return_statement** `return FALSE;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L316) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L317) **update_expression** `wRankNum++`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L319) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(CAPTURE_THE_FLAG_REGISTER_DATA) * ( CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L319) **binary_expression** `CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM - wRankNum`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L319) **binary_expression** `sizeof(*this) - sizeof(CAPTURE_THE_FLAG_REGISTER_DATA) * ( CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L319) **binary_expression** `sizeof(CAPTURE_THE_FLAG_REGISTER_DATA) * ( CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L319) **sizeof_expression** `sizeof(*this)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L319) **sizeof_expression** `sizeof(CAPTURE_THE_FLAG_REGISTER_DATA)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L320) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L320) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L321) **return_statement** `return TRUE;`

### Reset — [L324–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L324-L330)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L326) **assignment_expression** `wRankNum = 0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L327) **binary_expression** `i<CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L327) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_PACKET_PLAYER_DATA_NUM; ++i )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L327) **init_declarator** `i=0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L327) **update_expression** `++i`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L328) **assignment_expression** `sPlayerData[i] = CAPTURE_THE_FLAG_REGISTER_DATA()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L328) **call_expression** `CAPTURE_THE_FLAG_REGISTER_DATA()`

### SNETPC_CAPTURE_THE_FLAG_C2F_REVIVE_REQ — [L338–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L338-L344)

`SNETPC_CAPTURE_THE_FLAG_C2F_REVIVE_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L341) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L341) **sizeof_expression** `sizeof(*this)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L342) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2F_REVIVE_REQ`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L343) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L343) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ — [L352–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L352-L358)

`SNETPC_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ () : dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L355) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L355) **sizeof_expression** `sizeof(*this)`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L356) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2A_SCORE_INFO_REQ`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L357) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L357) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2C_SCORE_INFO — [L368–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L368-L380)

`SNETPC_CAPTURE_THE_FLAG_A2C_SCORE_INFO () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L371) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L371) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++ i )`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L371) **init_declarator** `i=0`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L371) **update_expression** `++ i`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L373) **call_expression** `sScore[i].Reset()`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L374) **assignment_expression** `bFlagHold[i] = FALSE`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L377) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L377) **sizeof_expression** `sizeof(*this)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L378) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_SCORE_INFO`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L379) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L379) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_UPDATE — [L389–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L389-L395)

`SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_UPDATE () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L392) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L392) **sizeof_expression** `sizeof(*this)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L393) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_RANKING_UPDATE`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L394) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L394) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L397–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L397-L407)

`BOOL ADDRANK ( const CAPTURE_THE_FLAG_PLAYER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L399) **binary_expression** `wRankNum == CAPTURE_THE_FLAG_PACKET_RANK_NUM`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L399) **if_statement** `if ( wRankNum == CAPTURE_THE_FLAG_PACKET_RANK_NUM )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L399) **return_statement** `return FALSE;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L401) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L402) **update_expression** `wRankNum++`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L404) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(CAPTURE_THE_FLAG_PLAYER_DATA) * ( CAPTURE_THE_FLAG_PACKET_RANK_NUM - wRankNum )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L404) **binary_expression** `CAPTURE_THE_FLAG_PACKET_RANK_NUM - wRankNum`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L404) **binary_expression** `sizeof(*this) - sizeof(CAPTURE_THE_FLAG_PLAYER_DATA) * ( CAPTURE_THE_FLAG_PACKET_RANK_NUM - wRankNum )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L404) **binary_expression** `sizeof(CAPTURE_THE_FLAG_PLAYER_DATA) * ( CAPTURE_THE_FLAG_PACKET_RANK_NUM - wRankNum )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L404) **sizeof_expression** `sizeof(*this)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L404) **sizeof_expression** `sizeof(CAPTURE_THE_FLAG_PLAYER_DATA)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L405) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L405) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L406) **return_statement** `return TRUE;`

### Reset — [L409–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L409-L415)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L411) **assignment_expression** `wRankNum = 0`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L412) **binary_expression** `i<CAPTURE_THE_FLAG_PACKET_RANK_NUM`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L412) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_PACKET_RANK_NUM; ++i )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L412) **init_declarator** `i=0`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L412) **update_expression** `++i`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L413) **assignment_expression** `sPlayerData[i] = CAPTURE_THE_FLAG_PLAYER_DATA()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L413) **call_expression** `CAPTURE_THE_FLAG_PLAYER_DATA()`

### SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_END — [L423–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L423-L432)

`SNETPC_CAPTURE_THE_FLAG_F2C_RANKING_END ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L425) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L425) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++i )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L425) **init_declarator** `i=0`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L425) **update_expression** `++i`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L426) **assignment_expression** `wPlayerNum[i] = 0`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L429) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L429) **sizeof_expression** `sizeof(*this)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L430) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_RANKING_END`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L431) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L431) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2A_RANKINFO_PC — [L441–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L441-L447)

`SNETPC_CAPTURE_THE_FLAG_F2A_RANKINFO_PC () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L444) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L444) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L444) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L444) **sizeof_expression** `sizeof(WORD)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L445) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_RANKINFO_PC`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L446) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L446) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L449–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L449-L461)

`bool ADDRANK ( const CAPTURE_THE_FLAG_PLAYER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L451) **binary_expression** `CAPTURE_THE_FLAG_MINI_RANKING_NUM==wRankNum`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L451) **if_statement** `if ( CAPTURE_THE_FLAG_MINI_RANKING_NUM==wRankNum )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L451) **return_statement** `return false;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L453) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L455) **update_expression** `++wRankNum`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(WORD) + sizeof(CAPTURE_THE_FLAG_PLAYER_DATA)*wRankNum`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **binary_expression** `sizeof(CAPTURE_THE_FLAG_PLAYER_DATA)*wRankNum`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD) + sizeof(CAPTURE_THE_FLAG_PLAYER_DATA)*wRankNum`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **sizeof_expression** `sizeof(CAPTURE_THE_FLAG_PLAYER_DATA)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L457) **sizeof_expression** `sizeof(WORD)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L458) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L458) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L460) **return_statement** `return true;`

### SNETPC_CAPTURE_THE_FLAG_A2C_RANKINFO_PC — [L470–476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L470-L476)

`SNETPC_CAPTURE_THE_FLAG_A2C_RANKINFO_PC () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L473) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L473) **sizeof_expression** `sizeof(*this)`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L474) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2C_RANKINFO_PC`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L475) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L475) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2A_KILL_UPDATE — [L485–492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L485-L492)

`SNETPC_CAPTURE_THE_FLAG_F2A_KILL_UPDATE () : wTeamKilled(CAPTURE_THE_FLAG_TEAM_SIZE) , wTeamKiller(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L489) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L489) **sizeof_expression** `sizeof(*this)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L490) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_KILL_UPDATE`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L491) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L491) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE — [L500–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L500-L506)

`SNETPC_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L503) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L503) **sizeof_expression** `sizeof(*this)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L504) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_CAPTURE_UPDATE`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L505) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L505) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2F_CAPTURE_UPDATE — [L515–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L515-L526)

`SNETPC_CAPTURE_THE_FLAG_A2F_CAPTURE_UPDATE () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L518) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L518) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++ i )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L518) **init_declarator** `i=0`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L518) **update_expression** `++ i`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L520) **call_expression** `sScore[i].Reset()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L523) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L523) **sizeof_expression** `sizeof(*this)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L524) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2F_CAPTURE_UPDATE`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L525) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L525) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2C_CAPTURE_UPDATE — [L535–546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L535-L546)

`SNETPC_CAPTURE_THE_FLAG_F2C_CAPTURE_UPDATE () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L538) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L538) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++ i )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L538) **init_declarator** `i=0`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L538) **update_expression** `++ i`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L540) **call_expression** `sScore[i].Reset()`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L543) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L543) **sizeof_expression** `sizeof(*this)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L544) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_CAPTURE_UPDATE`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L545) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L545) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_A2F_WINNER — [L555–562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L555-L562)

`SNETPC_CAPTURE_THE_FLAG_A2F_WINNER () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE) , bFullCapture(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L559) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L559) **sizeof_expression** `sizeof(*this)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L560) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_A2F_WINNER`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L561) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L561) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2C_WINNER — [L571–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L571-L578)

`SNETPC_CAPTURE_THE_FLAG_F2C_WINNER () : wLastWinner(CAPTURE_THE_FLAG_TEAM_SIZE) , bFullCapture(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L575) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L575) **sizeof_expression** `sizeof(*this)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L576) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_WINNER`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L577) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L577) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_C2F_FLAG_ACTION_CAPTURE — [L587–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L587-L594)

`SNETPC_CAPTURE_THE_FLAG_C2F_FLAG_ACTION_CAPTURE () : dwGlobID(CAPTURE_THE_FLAG_PLAYER_NULL) , dwCharID(CAPTURE_THE_FLAG_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L591) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L591) **sizeof_expression** `sizeof(*this)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L592) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_C2F_FLAG_ACTION_CAPTURE`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L593) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L593) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2A_FLAG_HOLD — [L603–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L603-L610)

`SNETPC_CAPTURE_THE_FLAG_F2A_FLAG_HOLD () : wTeam(CAPTURE_THE_FLAG_TEAM_SIZE) , bHold(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L607) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L607) **sizeof_expression** `sizeof(*this)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L608) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2A_FLAG_HOLD`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L609) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L609) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_HOLD — [L621–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L621-L633)

`SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_HOLD () : emStatus(CAPTURE_THE_FLAG_FLAG_HOLD_STATUS_NONE) , wTeam(CAPTURE_THE_FLAG_TEAM_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L625) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L625) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++ i )`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L625) **init_declarator** `i=0`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L625) **update_expression** `++ i`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L626) **assignment_expression** `bFlagHold[i] = FALSE`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L628) **binary_expression** `sizeof(char) * CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L628) **call_expression** `memset (szName, 0, sizeof(char) * CAPTURE_THE_FLAG_CHARNAME_STRING_SIZE)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L628) **sizeof_expression** `sizeof(char)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L630) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L630) **sizeof_expression** `sizeof(*this)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L631) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_FLAG_HOLD`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L632) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L632) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_FLAG_HOLD — [L640–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L640-L644)

`SNETPC_CAPTURE_THE_FLAG_F2C_PLAYER_FLAG_HOLD () : bHold(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L642) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L642) **sizeof_expression** `sizeof(*this)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L643) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_FLAG_HOLD_BRD`

### SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_POSITION — [L652–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L652-L660)

`SNETPC_CAPTURE_THE_FLAG_F2C_FLAG_POSITION ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L654) **binary_expression** `i<CAPTURE_THE_FLAG_TEAM_SIZE`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L654) **for_statement** `for( int i=0; i<CAPTURE_THE_FLAG_TEAM_SIZE; ++ i )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L654) **init_declarator** `i=0`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L654) **update_expression** `++ i`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L655) **call_expression** `sFlagTarget[i].RESET()`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L657) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L657) **sizeof_expression** `sizeof(*this)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L658) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CAPTURE_THE_FLAG_F2C_FLAG_POSITION`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L659) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L659) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`CAPTURE_THE_FLAG_PLAYER_DATA`](../../../symbols/8e.md#sym-8e9d85a9cfd5e3bfc83484e1ea990121dae35c2f): [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L413)
- [`CAPTURE_THE_FLAG_REGISTER_DATA`](../../../symbols/6f.md#sym-6f2f17098a9b1ee7e30c5af3d4b3c0fe323d2798): [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L328)
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L21), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L39), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L55), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L67), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L81), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L94), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L110), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L147), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L169), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L189), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L205), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L221), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L247), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L261), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L281), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L295), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L310), [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L320), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L343), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L357), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L379), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L394), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L405), [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L431), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L446), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L458), [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L475), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L491), [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L505), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L525), [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L545), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L561), [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L577), [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L593), [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L609), [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L632), [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L659)
- [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710): [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L655)
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L373), [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L520), [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L540)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlCaptureTheFlagMsg.h#L628)
