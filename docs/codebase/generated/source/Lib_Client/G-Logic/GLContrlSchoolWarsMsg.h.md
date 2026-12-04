# RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h)

- Encoding: `utf-8-sig`; lines: 556
- Parsed function definitions: 35; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L4) `GLContrlSchoolWarsMsgEnum.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsgEnum.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L5) `GLPVPSchoolWarsData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPSchoolWarsData.h)

## Types, fields, declarations, enumerators and macros
- [L11–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L11-L23) **struct_specifier** `SNET_SCHOOLWARS_A2FC_STATE_REGISTER`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L13) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L14) **field_declaration** `float fTime;`
- [L25–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L25-L41) **struct_specifier** `SNET_SCHOOLWARS_A2FC_STATE_BATTLE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L27) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L28) **field_declaration** `float fTime;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L29) **field_declaration** `WORD wPlayerNum[SCHOOLWARS_SCHOOL_SIZE];`
- [L43–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L43-L57) **struct_specifier** `SNET_SCHOOLWARS_A2FC_STATE_REWARD`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L45) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L46) **field_declaration** `float fTime;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L47) **field_declaration** `WORD wWinnerSchool;`
- [L59–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L59-L69) **struct_specifier** `SNET_SCHOOLWARS_A2FC_STATE_ENDED`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L61) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L71–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L71-L83) **struct_specifier** `SNET_SCHOOLWARS_A2C_TOBATTLE_TIME`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L73) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L74) **field_declaration** `WORD wTime;`
- [L85–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L85-L96) **struct_specifier** `SNET_SCHOOLWARS_A2FC_NEXTSCHED`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L87) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L88) **field_declaration** `SCHOOLWARS_SCHED_NEXT sScheduleNext;`
- [L98–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L98-L110) **struct_specifier** `SNET_SCHOOLWARS_F2A_BATTLEINFO_PC`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L100) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L101) **field_declaration** `DWORD dwCharID;`
- [L112–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L112-L143) **struct_specifier** `SNET_SCHOOLWARS_A2C_BATTLEINFO_PC`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L114) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L115) **field_declaration** `SCHOOLWARS_SCHED_NEXT sScheduleNext;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L116) **field_declaration** `SCHOOLWARS_STATE emState;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L117) **field_declaration** `float fRemain;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L118) **field_declaration** `WORD wLevelReq;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L119) **field_declaration** `LONGLONG llContriReq;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L120) **field_declaration** `WORD wPlayerLimit;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L121) **field_declaration** `WORD wMaxScore;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L122) **field_declaration** `WORD wBattleTime;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L123) **field_declaration** `bool bRegistered;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L124) **field_declaration** `bool bQueued;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L125) **field_declaration** `WORD wQueueNum;`
- [L145–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L145-L163) **struct_specifier** `SNETPC_SCHOOLWARS_C2A_REGISTER_REQ`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L147) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L148) **field_declaration** `DWORD dwCharID;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L149) **field_declaration** `WORD wLevel;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L150) **field_declaration** `LONGLONG llContri;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L151) **field_declaration** `BOOL bRegister;`
- [L165–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L165-L179) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_REGISTER_FB`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L167) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L168) **field_declaration** `SCHOOLWARS_REGISTER_FB emFB;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L169) **field_declaration** `WORD wQueueNum;`
- [L182–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L182-L192) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_QUEUE_MOVED`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L184) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L194–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L194-L206) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_QUEUE_UPDATE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L196) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L197) **field_declaration** `WORD wQueueNum;`
- [L209–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L209-L221) **struct_specifier** `SNETPC_SCHOOLWARS_C2A_REJOIN_REQ`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L211) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L212) **field_declaration** `DWORD dwCharID;`
- [L223–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L223-L235) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_REJOIN_FB`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L225) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L226) **field_declaration** `SCHOOLWARS_REJOIN_FB emFB;`
- [L238–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L238-L256) **struct_specifier** `SNETPC_SCHOOLWARS_A2F_MAP_MOVE`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L240) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L241) **field_declaration** `SNATIVEID nidMAP;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L242) **field_declaration** `DWORD dwCharID;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L243) **field_declaration** `D3DXVECTOR3 vPos;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L244) **field_declaration** `BOOL bCurMapCheck;`
- [L258–270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L258-L270) **struct_specifier** `SNETPC_SCHOOLWARS_C2A_MAPEXIT_REQ`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L260) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L261) **field_declaration** `DWORD dwCharID;`
- [L272–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L272-L304) **struct_specifier** `SNETPC_SCHOOLWARS_A2F_PLAYER_DATA`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L274) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L275) **field_declaration** `WORD wRankNum;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L276) **field_declaration** `SCHOOLWARS_REGISTER_DATA sPlayerData[SCHOOLWARS_PACKET_PLAYER_DATA_NUM];`
- [L306–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L306-L318) **struct_specifier** `SNETPC_SCHOOLWARS_C2F_REVIVE_REQ`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L308) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L309) **field_declaration** `DWORD dwCharID;`
- [L320–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L320-L332) **struct_specifier** `SNETPC_SCHOOLWARS_C2A_SCORE_INFO_REQ`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L322) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L323) **field_declaration** `DWORD dwCharID;`
- [L334–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L334-L354) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_SCORE_INFO`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L336) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L337) **field_declaration** `SCHOOLWARS_SCORE_DATA sScore[SCHOOLWARS_SCHOOL_SIZE];`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L338) **field_declaration** `WORD wLastWinner;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L339) **field_declaration** `float fDoublePoint;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L340) **field_declaration** `bool bDoublePoint;`
- [L357–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L357-L373) **struct_specifier** `SNETPC_SCHOOLWARS_F2A_SCORE_UPDATE`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L359) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L360) **field_declaration** `WORD wSchoolKilled;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L361) **field_declaration** `WORD wSchoolKiller;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L362) **field_declaration** `DWORD dwCharID;`
- [L375–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L375-L389) **struct_specifier** `SNETPC_SCHOOLWARS_A2F_SCORE_UPDATE`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L377) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L378) **field_declaration** `SCHOOLWARS_SCORE_DATA sScore[SCHOOLWARS_SCHOOL_SIZE];`
- [L391–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L391-L405) **struct_specifier** `SNETPC_SCHOOLWARS_F2C_SCORE_UPDATE`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L393) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L394) **field_declaration** `SCHOOLWARS_SCORE_DATA sScore[SCHOOLWARS_SCHOOL_SIZE];`
- [L408–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L408-L421) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_RANKINFO_PC`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L410) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L411) **field_declaration** `WORD wLastWinner;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L412) **field_declaration** `SCHOOLWARS_PLAYER_DATA sPlayerData[SCHOOLWARS_MINI_RANKING_NUM];`
- [L424–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L424-L438) **struct_specifier** `SNETPC_SCHOOLWARS_A2F_SCORE_WINNER`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L426) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L427) **field_declaration** `WORD wLastWinner;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L428) **field_declaration** `BOOL bFullScore;`
- [L440–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L440-L454) **struct_specifier** `SNETPC_SCHOOLWARS_F2C_SCORE_WINNER`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L442) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L443) **field_declaration** `WORD wLastWinner;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L444) **field_declaration** `BOOL bFullScore;`
- [L457–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L457-L490) **struct_specifier** `SNETPC_SCHOOLWARS_F2C_RANKING_UPDATE`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L459) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L460) **field_declaration** `WORD wRankNum;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L461) **field_declaration** `SCHOOLWARS_PLAYER_DATA sPlayerData[SCHOOLWARS_PACKET_RANK_NUM];`
- [L492–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L492-L507) **struct_specifier** `SNETPC_SCHOOLWARS_F2C_RANKING_END`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L494) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L495) **field_declaration** `WORD wPlayerNum[SCHOOLWARS_SCHOOL_SIZE];`
- [L509–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L509-L536) **struct_specifier** `SNETPC_SCHOOLWARS_F2A_RANKINFO_PC`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L511) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L512) **field_declaration** `WORD wRankNum;`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L513) **field_declaration** `SCHOOLWARS_PLAYER_DATA sPlayerData[SCHOOLWARS_MINI_RANKING_NUM];`
- [L538–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L538-L552) **struct_specifier** `SNETPC_SCHOOLWARS_A2C_SCORE_UPDATE`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L540) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L541) **field_declaration** `SCHOOLWARS_SCORE_DATA sScore[SCHOOLWARS_SCHOOL_SIZE];`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L16-L22) `SNET_SCHOOLWARS_A2FC_STATE_REGISTER () : fTime(0.0f)` → [`SNET_SCHOOLWARS_A2FC_STATE_REGISTER`](../../../symbols/89.md#sym-89e3e6fd3bdd6ed2fbc103fe75bfad2b3c4c7e9f)
- [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L31-L40) `SNET_SCHOOLWARS_A2FC_STATE_BATTLE () : fTime(0.0f)` → [`SNET_SCHOOLWARS_A2FC_STATE_BATTLE`](../../../symbols/8e.md#sym-8e16c35cf6c128141db7997db1e057ee2035b1b8)
- [L49–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L49-L56) `SNET_SCHOOLWARS_A2FC_STATE_REWARD () : fTime(0.0f) , wWinnerSchool(SCHOOLWARS_SCHOOL_SIZE)` → [`SNET_SCHOOLWARS_A2FC_STATE_REWARD`](../../../symbols/2e.md#sym-2e72cb85775a22e3e0099ebf8a0201ba93eaac62)
- [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L63-L68) `SNET_SCHOOLWARS_A2FC_STATE_ENDED ()` → [`SNET_SCHOOLWARS_A2FC_STATE_ENDED`](../../../symbols/7b.md#sym-7b1307a972938031960d0b965d51fd1e102ec6e9)
- [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L76-L82) `SNET_SCHOOLWARS_A2C_TOBATTLE_TIME () : wTime(0)` → [`SNET_SCHOOLWARS_A2C_TOBATTLE_TIME`](../../../symbols/de.md#sym-de1f37532e79f70a6fc54577df31aefe497c0bb3)
- [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L90-L95) `SNET_SCHOOLWARS_A2FC_NEXTSCHED ()` → [`SNET_SCHOOLWARS_A2FC_NEXTSCHED`](../../../symbols/ec.md#sym-ecc65da5e02c742f315896d73568823fe686e731)
- [L103–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L103-L109) `SNET_SCHOOLWARS_F2A_BATTLEINFO_PC () : dwCharID(GAEAID_NULL)` → [`SNET_SCHOOLWARS_F2A_BATTLEINFO_PC`](../../../symbols/ef.md#sym-efcafae1ba00ffa8676bd97f0126359716314e97)
- [L127–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L127-L142) `SNET_SCHOOLWARS_A2C_BATTLEINFO_PC () : emState(SCHOOLWARS_STATE_ENDED) , fRemain(0.0f) , wLevelReq(0) , llContriReq(0) , wPlayerLimit(0) , wMaxScore(0) , wBattleTime(0) , bRegistered(false) , bQueued(false) , wQueueNum(0)` → [`SNET_SCHOOLWARS_A2C_BATTLEINFO_PC`](../../../symbols/fc.md#sym-fc38885a8b97bce68149bc0564bc4beeda0602e3)
- [L153–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L153-L162) `SNETPC_SCHOOLWARS_C2A_REGISTER_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL) , wLevel(1) , llContri(0) , bRegister(FALSE)` → [`SNETPC_SCHOOLWARS_C2A_REGISTER_REQ`](../../../symbols/75.md#sym-7592dc3e885f54cdd7c033fe825ff087393026d5)
- [L171–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L171-L178) `SNETPC_SCHOOLWARS_A2C_REGISTER_FB() : emFB(SCHOOLWARS_REGISTER_FB_FAILED) , wQueueNum(0)` → [`SNETPC_SCHOOLWARS_A2C_REGISTER_FB`](../../../symbols/92.md#sym-9253a43d218b13d23def40fa55658efe6e7962c5)
- [L186–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L186-L191) `SNETPC_SCHOOLWARS_A2C_QUEUE_MOVED ()` → [`SNETPC_SCHOOLWARS_A2C_QUEUE_MOVED`](../../../symbols/6d.md#sym-6da1e96795f21e1d1c0964939683c6fc7d0f7ccd)
- [L199–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L199-L205) `SNETPC_SCHOOLWARS_A2C_QUEUE_UPDATE () : wQueueNum(0)` → [`SNETPC_SCHOOLWARS_A2C_QUEUE_UPDATE`](../../../symbols/fb.md#sym-fbe95012fb7ef72ce77c509933890a0b48dba7ec)
- [L214–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L214-L220) `SNETPC_SCHOOLWARS_C2A_REJOIN_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)` → [`SNETPC_SCHOOLWARS_C2A_REJOIN_REQ`](../../../symbols/59.md#sym-59a90c9c937bc4a9b6649402535cfdbd59994a51)
- [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L228-L234) `SNETPC_SCHOOLWARS_A2C_REJOIN_FB() : emFB(SCHOOLWARS_REJOIN_FB_FAILED)` → [`SNETPC_SCHOOLWARS_A2C_REJOIN_FB`](../../../symbols/7a.md#sym-7ad2b85d3b6f95aefa3498843c9ca36e445f781c)
- [L246–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L246-L255) `SNETPC_SCHOOLWARS_A2F_MAP_MOVE () : nidMAP(false), dwCharID(GAEAID_NULL), vPos(0.0f,0.0f,0.0f), bCurMapCheck(FALSE)` → [`SNETPC_SCHOOLWARS_A2F_MAP_MOVE`](../../../symbols/e6.md#sym-e6d6f282aa9cd9eb8038ee7c81233bb46b4f93af)
- [L263–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L263-L269) `SNETPC_SCHOOLWARS_C2A_MAPEXIT_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)` → [`SNETPC_SCHOOLWARS_C2A_MAPEXIT_REQ`](../../../symbols/96.md#sym-96244bb0a1f63a76ae9bc5491bdfc2aec3377adb)
- [L278–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L278-L284) `SNETPC_SCHOOLWARS_A2F_PLAYER_DATA () : wRankNum(0)` → [`SNETPC_SCHOOLWARS_A2F_PLAYER_DATA`](../../../symbols/b2.md#sym-b251f6c4e3cc73e42b324ca0a442441fd880056c)
- [L286–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L286-L295) `BOOL ADDRANK ( const SCHOOLWARS_REGISTER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L297–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L297-L303) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L311–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L311-L317) `SNETPC_SCHOOLWARS_C2F_REVIVE_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)` → [`SNETPC_SCHOOLWARS_C2F_REVIVE_REQ`](../../../symbols/8a.md#sym-8aa9adb72a70f4e5b1d3d9672761447a19dd7f88)
- [L325–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L325-L331) `SNETPC_SCHOOLWARS_C2A_SCORE_INFO_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)` → [`SNETPC_SCHOOLWARS_C2A_SCORE_INFO_REQ`](../../../symbols/79.md#sym-79b51abb7abc40c936261664623be2d2fe8acc1e)
- [L342–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L342-L353) `SNETPC_SCHOOLWARS_A2C_SCORE_INFO () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE) , fDoublePoint(0.0f) , bDoublePoint(false)` → [`SNETPC_SCHOOLWARS_A2C_SCORE_INFO`](../../../symbols/30.md#sym-3033aee75b3258df576211caa45ce9e0816af65a)
- [L364–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L364-L372) `SNETPC_SCHOOLWARS_F2A_SCORE_UPDATE () : wSchoolKilled(SCHOOLWARS_SCHOOL_SIZE) , wSchoolKiller(SCHOOLWARS_SCHOOL_SIZE) , dwCharID(SCHOOLWARS_PLAYER_NULL)` → [`SNETPC_SCHOOLWARS_F2A_SCORE_UPDATE`](../../../symbols/35.md#sym-355e5805e39a75826f7154c4ec9c409c3ba25cee)
- [L380–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L380-L388) `SNETPC_SCHOOLWARS_A2F_SCORE_UPDATE ()` → [`SNETPC_SCHOOLWARS_A2F_SCORE_UPDATE`](../../../symbols/2b.md#sym-2b889e91c0b527e9df43b66aa96666ae7edf04b1)
- [L396–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L396-L404) `SNETPC_SCHOOLWARS_F2C_SCORE_UPDATE ()` → [`SNETPC_SCHOOLWARS_F2C_SCORE_UPDATE`](../../../symbols/84.md#sym-843cb2495686e38054ae4caadb005e208943a5f8)
- [L414–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L414-L420) `SNETPC_SCHOOLWARS_A2C_RANKINFO_PC () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE)` → [`SNETPC_SCHOOLWARS_A2C_RANKINFO_PC`](../../../symbols/36.md#sym-36b69297ed0f84bf5ca508418f859467669047e1)
- [L430–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L430-L437) `SNETPC_SCHOOLWARS_A2F_SCORE_WINNER () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE) , bFullScore(FALSE)` → [`SNETPC_SCHOOLWARS_A2F_SCORE_WINNER`](../../../symbols/ee.md#sym-eed81543ebb497f05c2c17b8e9a9e196296e9f5a)
- [L446–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L446-L453) `SNETPC_SCHOOLWARS_F2C_SCORE_WINNER () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE) , bFullScore(FALSE)` → [`SNETPC_SCHOOLWARS_F2C_SCORE_WINNER`](../../../symbols/69.md#sym-69bd681e51d0bc102c7f2f6653142193268c3f35)
- [L463–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L463-L469) `SNETPC_SCHOOLWARS_F2C_RANKING_UPDATE () : wRankNum(0)` → [`SNETPC_SCHOOLWARS_F2C_RANKING_UPDATE`](../../../symbols/16.md#sym-167a1b5ec551caac99f1edc591b882b9865fc19f)
- [L471–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L471-L481) `BOOL ADDRANK ( const SCHOOLWARS_PLAYER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L483–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L483-L489) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L497–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L497-L506) `SNETPC_SCHOOLWARS_F2C_RANKING_END ()` → [`SNETPC_SCHOOLWARS_F2C_RANKING_END`](../../../symbols/1a.md#sym-1a90750f7b77202551517324044ec021dd695a07)
- [L515–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L515-L521) `SNETPC_SCHOOLWARS_F2A_RANKINFO_PC () : wRankNum(0)` → [`SNETPC_SCHOOLWARS_F2A_RANKINFO_PC`](../../../symbols/ac.md#sym-ac9a38413a8ac28921c4cb0b60145e0da1bb0d91)
- [L523–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L523-L535) `bool ADDRANK ( const SCHOOLWARS_PLAYER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L543–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L543-L551) `SNETPC_SCHOOLWARS_A2C_SCORE_UPDATE()` → [`SNETPC_SCHOOLWARS_A2C_SCORE_UPDATE`](../../../symbols/15.md#sym-158cd588467074d94cf923eed24fc81499bd4c17)

### SNET_SCHOOLWARS_A2FC_STATE_REGISTER — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L16-L22)

`SNET_SCHOOLWARS_A2FC_STATE_REGISTER () : fTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L19) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L19) **sizeof_expression** `sizeof(*this)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L20) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2FC_STATE_REGISTER`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L21) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L21) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_A2FC_STATE_BATTLE — [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L31-L40)

`SNET_SCHOOLWARS_A2FC_STATE_BATTLE () : fTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L34) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L34) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++i )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L34) **init_declarator** `i=0`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L34) **update_expression** `++i`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L35) **assignment_expression** `wPlayerNum[i] = 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L37) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L37) **sizeof_expression** `sizeof(*this)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L38) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2FC_STATE_BATTLE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L39) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L39) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_A2FC_STATE_REWARD — [L49–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L49-L56)

`SNET_SCHOOLWARS_A2FC_STATE_REWARD () : fTime(0.0f) , wWinnerSchool(SCHOOLWARS_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L53) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L53) **sizeof_expression** `sizeof(*this)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L54) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2FC_STATE_REWARD`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L55) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L55) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_A2FC_STATE_ENDED — [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L63-L68)

`SNET_SCHOOLWARS_A2FC_STATE_ENDED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L65) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L65) **sizeof_expression** `sizeof(*this)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L66) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2FC_STATE_ENDED`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L67) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L67) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_A2C_TOBATTLE_TIME — [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L76-L82)

`SNET_SCHOOLWARS_A2C_TOBATTLE_TIME () : wTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L79) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L79) **sizeof_expression** `sizeof(*this)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L80) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_TOBATTLE_TIME`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L81) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L81) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_A2FC_NEXTSCHED — [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L90-L95)

`SNET_SCHOOLWARS_A2FC_NEXTSCHED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L92) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L92) **sizeof_expression** `sizeof(*this)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L93) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2FC_NEXTSCHED`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L94) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L94) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_F2A_BATTLEINFO_PC — [L103–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L103-L109)

`SNET_SCHOOLWARS_F2A_BATTLEINFO_PC () : dwCharID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L106) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L106) **sizeof_expression** `sizeof(*this)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L107) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2A_BATTLEINFO_PC`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L108) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L108) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SCHOOLWARS_A2C_BATTLEINFO_PC — [L127–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L127-L142)

`SNET_SCHOOLWARS_A2C_BATTLEINFO_PC () : emState(SCHOOLWARS_STATE_ENDED) , fRemain(0.0f) , wLevelReq(0) , llContriReq(0) , wPlayerLimit(0) , wMaxScore(0) , wBattleTime(0) , bRegistered(false) , bQueued(false) , wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L139) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L139) **sizeof_expression** `sizeof(*this)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L140) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_BATTLEINFO_PC`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L141) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L141) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_C2A_REGISTER_REQ — [L153–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L153-L162)

`SNETPC_SCHOOLWARS_C2A_REGISTER_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL) , wLevel(1) , llContri(0) , bRegister(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L159) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L159) **sizeof_expression** `sizeof(*this)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L160) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_C2A_REGISTER_REQ`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L161) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L161) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2C_REGISTER_FB — [L171–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L171-L178)

`SNETPC_SCHOOLWARS_A2C_REGISTER_FB() : emFB(SCHOOLWARS_REGISTER_FB_FAILED) , wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L175) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L175) **sizeof_expression** `sizeof(*this)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L176) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_REGISTER_FB`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L177) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L177) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2C_QUEUE_MOVED — [L186–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L186-L191)

`SNETPC_SCHOOLWARS_A2C_QUEUE_MOVED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L188) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L188) **sizeof_expression** `sizeof(*this)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L189) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_QUEUE_MOVED`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L190) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L190) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2C_QUEUE_UPDATE — [L199–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L199-L205)

`SNETPC_SCHOOLWARS_A2C_QUEUE_UPDATE () : wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L202) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L202) **sizeof_expression** `sizeof(*this)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L203) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_QUEUE_UPDATE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L204) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L204) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_C2A_REJOIN_REQ — [L214–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L214-L220)

`SNETPC_SCHOOLWARS_C2A_REJOIN_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L217) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L217) **sizeof_expression** `sizeof(*this)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L218) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_C2A_REJOIN_REQ`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L219) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L219) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2C_REJOIN_FB — [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L228-L234)

`SNETPC_SCHOOLWARS_A2C_REJOIN_FB() : emFB(SCHOOLWARS_REJOIN_FB_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L231) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L231) **sizeof_expression** `sizeof(*this)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L232) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_REJOIN_FB`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L233) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L233) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2F_MAP_MOVE — [L246–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L246-L255)

`SNETPC_SCHOOLWARS_A2F_MAP_MOVE () : nidMAP(false), dwCharID(GAEAID_NULL), vPos(0.0f,0.0f,0.0f), bCurMapCheck(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L252) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L252) **sizeof_expression** `sizeof(*this)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L253) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2F_MAP_MOVE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L254) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L254) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_C2A_MAPEXIT_REQ — [L263–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L263-L269)

`SNETPC_SCHOOLWARS_C2A_MAPEXIT_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L266) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L266) **sizeof_expression** `sizeof(*this)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L267) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_C2A_MAPEXIT_REQ`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L268) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L268) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2F_PLAYER_DATA — [L278–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L278-L284)

`SNETPC_SCHOOLWARS_A2F_PLAYER_DATA () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L281) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L281) **sizeof_expression** `sizeof(*this)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L282) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2F_PLAYER_DATA`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L283) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L283) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L286–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L286-L295)

`BOOL ADDRANK ( const SCHOOLWARS_REGISTER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L288) **binary_expression** `wRankNum == SCHOOLWARS_PACKET_PLAYER_DATA_NUM`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L288) **if_statement** `if ( wRankNum == SCHOOLWARS_PACKET_PLAYER_DATA_NUM )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L288) **return_statement** `return FALSE;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L289) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L290) **update_expression** `wRankNum++`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L292) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(SCHOOLWARS_REGISTER_DATA) * ( SCHOOLWARS_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L292) **binary_expression** `SCHOOLWARS_PACKET_PLAYER_DATA_NUM - wRankNum`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L292) **binary_expression** `sizeof(*this) - sizeof(SCHOOLWARS_REGISTER_DATA) * ( SCHOOLWARS_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L292) **binary_expression** `sizeof(SCHOOLWARS_REGISTER_DATA) * ( SCHOOLWARS_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L292) **sizeof_expression** `sizeof(*this)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L292) **sizeof_expression** `sizeof(SCHOOLWARS_REGISTER_DATA)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L293) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L293) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L294) **return_statement** `return TRUE;`

### Reset — [L297–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L297-L303)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L299) **assignment_expression** `wRankNum = 0`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L300) **binary_expression** `i<SCHOOLWARS_PACKET_PLAYER_DATA_NUM`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L300) **for_statement** `for( int i=0; i<SCHOOLWARS_PACKET_PLAYER_DATA_NUM; ++i )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L300) **init_declarator** `i=0`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L300) **update_expression** `++i`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L301) **assignment_expression** `sPlayerData[i] = SCHOOLWARS_REGISTER_DATA()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L301) **call_expression** `SCHOOLWARS_REGISTER_DATA()`

### SNETPC_SCHOOLWARS_C2F_REVIVE_REQ — [L311–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L311-L317)

`SNETPC_SCHOOLWARS_C2F_REVIVE_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L314) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L314) **sizeof_expression** `sizeof(*this)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L315) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_C2F_REVIVE_REQ`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L316) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L316) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_C2A_SCORE_INFO_REQ — [L325–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L325-L331)

`SNETPC_SCHOOLWARS_C2A_SCORE_INFO_REQ () : dwCharID(SCHOOLWARS_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L328) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L328) **sizeof_expression** `sizeof(*this)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L329) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_C2A_SCORE_INFO_REQ`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L330) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L330) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2C_SCORE_INFO — [L342–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L342-L353)

`SNETPC_SCHOOLWARS_A2C_SCORE_INFO () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE) , fDoublePoint(0.0f) , bDoublePoint(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L347) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L347) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++ i )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L347) **init_declarator** `i=0`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L347) **update_expression** `++ i`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L348) **call_expression** `sScore[i].Reset()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L350) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L350) **sizeof_expression** `sizeof(*this)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L351) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_SCORE_INFO`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L352) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L352) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_F2A_SCORE_UPDATE — [L364–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L364-L372)

`SNETPC_SCHOOLWARS_F2A_SCORE_UPDATE () : wSchoolKilled(SCHOOLWARS_SCHOOL_SIZE) , wSchoolKiller(SCHOOLWARS_SCHOOL_SIZE) , dwCharID(SCHOOLWARS_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L369) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L369) **sizeof_expression** `sizeof(*this)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L370) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2A_SCORE_UPDATE`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L371) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L371) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2F_SCORE_UPDATE — [L380–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L380-L388)

`SNETPC_SCHOOLWARS_A2F_SCORE_UPDATE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L382) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L382) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++ i )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L382) **init_declarator** `i=0`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L382) **update_expression** `++ i`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L383) **call_expression** `sScore[i].Reset()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L385) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L385) **sizeof_expression** `sizeof(*this)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L386) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2F_SCORE_UPDATE`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L387) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L387) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_F2C_SCORE_UPDATE — [L396–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L396-L404)

`SNETPC_SCHOOLWARS_F2C_SCORE_UPDATE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L398) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L398) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++ i )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L398) **init_declarator** `i=0`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L398) **update_expression** `++ i`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L399) **call_expression** `sScore[i].Reset()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L401) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L401) **sizeof_expression** `sizeof(*this)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L402) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2C_SCORE_UPDATE`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L403) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L403) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2C_RANKINFO_PC — [L414–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L414-L420)

`SNETPC_SCHOOLWARS_A2C_RANKINFO_PC () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L417) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L417) **sizeof_expression** `sizeof(*this)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L418) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_RANKINFO_PC`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L419) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L419) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_A2F_SCORE_WINNER — [L430–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L430-L437)

`SNETPC_SCHOOLWARS_A2F_SCORE_WINNER () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE) , bFullScore(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L434) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L434) **sizeof_expression** `sizeof(*this)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L435) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2F_SCORE_WINNER`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L436) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L436) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_F2C_SCORE_WINNER — [L446–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L446-L453)

`SNETPC_SCHOOLWARS_F2C_SCORE_WINNER () : wLastWinner(SCHOOLWARS_SCHOOL_SIZE) , bFullScore(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L450) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L450) **sizeof_expression** `sizeof(*this)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L451) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2C_SCORE_WINNER`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L452) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L452) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_F2C_RANKING_UPDATE — [L463–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L463-L469)

`SNETPC_SCHOOLWARS_F2C_RANKING_UPDATE () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L466) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L466) **sizeof_expression** `sizeof(*this)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L467) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2C_RANKING_UPDATE`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L468) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L468) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L471–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L471-L481)

`BOOL ADDRANK ( const SCHOOLWARS_PLAYER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L473) **binary_expression** `wRankNum == SCHOOLWARS_PACKET_RANK_NUM`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L473) **if_statement** `if ( wRankNum == SCHOOLWARS_PACKET_RANK_NUM )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L473) **return_statement** `return FALSE;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L475) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L476) **update_expression** `wRankNum++`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L478) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(SCHOOLWARS_PLAYER_DATA) * ( SCHOOLWARS_PACKET_RANK_NUM - wRankNum )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L478) **binary_expression** `SCHOOLWARS_PACKET_RANK_NUM - wRankNum`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L478) **binary_expression** `sizeof(*this) - sizeof(SCHOOLWARS_PLAYER_DATA) * ( SCHOOLWARS_PACKET_RANK_NUM - wRankNum )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L478) **binary_expression** `sizeof(SCHOOLWARS_PLAYER_DATA) * ( SCHOOLWARS_PACKET_RANK_NUM - wRankNum )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L478) **sizeof_expression** `sizeof(*this)`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L478) **sizeof_expression** `sizeof(SCHOOLWARS_PLAYER_DATA)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L479) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L479) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L480) **return_statement** `return TRUE;`

### Reset — [L483–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L483-L489)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L485) **assignment_expression** `wRankNum = 0`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L486) **binary_expression** `i<SCHOOLWARS_PACKET_RANK_NUM`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L486) **for_statement** `for( int i=0; i<SCHOOLWARS_PACKET_RANK_NUM; ++i )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L486) **init_declarator** `i=0`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L486) **update_expression** `++i`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L487) **assignment_expression** `sPlayerData[i] = SCHOOLWARS_PLAYER_DATA()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L487) **call_expression** `SCHOOLWARS_PLAYER_DATA()`

### SNETPC_SCHOOLWARS_F2C_RANKING_END — [L497–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L497-L506)

`SNETPC_SCHOOLWARS_F2C_RANKING_END ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L499) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L499) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++i )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L499) **init_declarator** `i=0`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L499) **update_expression** `++i`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L500) **assignment_expression** `wPlayerNum[i] = 0`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L503) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L503) **sizeof_expression** `sizeof(*this)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L504) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2C_RANKING_END`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L505) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L505) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_SCHOOLWARS_F2A_RANKINFO_PC — [L515–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L515-L521)

`SNETPC_SCHOOLWARS_F2A_RANKINFO_PC () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L518) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L518) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L518) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L518) **sizeof_expression** `sizeof(WORD)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L519) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_F2A_RANKINFO_PC`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L520) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L520) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L523–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L523-L535)

`bool ADDRANK ( const SCHOOLWARS_PLAYER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L525) **binary_expression** `SCHOOLWARS_MINI_RANKING_NUM==wRankNum`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L525) **if_statement** `if ( SCHOOLWARS_MINI_RANKING_NUM==wRankNum )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L525) **return_statement** `return false;`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L527) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L529) **update_expression** `++wRankNum`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(WORD) + sizeof(SCHOOLWARS_PLAYER_DATA)*wRankNum`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD) + sizeof(SCHOOLWARS_PLAYER_DATA)*wRankNum`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **binary_expression** `sizeof(SCHOOLWARS_PLAYER_DATA)*wRankNum`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **sizeof_expression** `sizeof(SCHOOLWARS_PLAYER_DATA)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L531) **sizeof_expression** `sizeof(WORD)`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L532) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L532) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L534) **return_statement** `return true;`

### SNETPC_SCHOOLWARS_A2C_SCORE_UPDATE — [L543–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L543-L551)

`SNETPC_SCHOOLWARS_A2C_SCORE_UPDATE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L545) **binary_expression** `i<SCHOOLWARS_SCHOOL_SIZE`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L545) **for_statement** `for( int i=0; i<SCHOOLWARS_SCHOOL_SIZE; ++ i )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L545) **init_declarator** `i=0`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L545) **update_expression** `++ i`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L546) **call_expression** `sScore[i].Reset()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L548) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L548) **sizeof_expression** `sizeof(*this)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L549) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SCHOOLWARS_A2C_SCORE_UPDATE`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L550) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L550) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L21), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L39), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L55), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L67), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L81), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L94), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L108), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L141), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L161), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L177), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L190), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L204), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L219), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L233), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L254), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L268), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L283), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L293), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L316), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L330), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L352), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L371), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L387), [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L403), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L419), [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L436), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L452), [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L468), [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L479), [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L505), [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L520), [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L532), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L550)
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L348), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L383), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L399), [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L546)
- [`SCHOOLWARS_PLAYER_DATA`](../../../symbols/46.md#sym-4663c7ba96cf9e07888ee0b267d36e31cf6ea8a3): [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L487)
- [`SCHOOLWARS_REGISTER_DATA`](../../../symbols/4e.md#sym-4ea49bd66e1f016c359c4bf9ec3062e3a23eb9dd): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSchoolWarsMsg.h#L301)
