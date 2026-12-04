# RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h)

- Encoding: `utf-8-sig`; lines: 605
- Parsed function definitions: 38; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L4) `GLContrlTyrannyMsgEnum.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsgEnum.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L5) `GLPVPTyrannyData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyData.h)

## Types, fields, declarations, enumerators and macros
- [L11–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L11-L23) **struct_specifier** `SNET_TYRANNY_A2FC_STATE_REGISTER`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L13) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L14) **field_declaration** `float fTime;`
- [L25–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L25-L41) **struct_specifier** `SNET_TYRANNY_A2FC_STATE_BATTLE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L27) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L28) **field_declaration** `float fTime;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L29) **field_declaration** `WORD wPlayerNum[TYRANNY_SCHOOL_SIZE];`
- [L43–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L43-L57) **struct_specifier** `SNET_TYRANNY_A2FC_STATE_REWARD`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L45) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L46) **field_declaration** `float fTime;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L47) **field_declaration** `WORD wWinnerSchool;`
- [L59–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L59-L69) **struct_specifier** `SNET_TYRANNY_A2FC_STATE_ENDED`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L61) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L71–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L71-L83) **struct_specifier** `SNET_TYRANNY_A2C_TOBATTLE_TIME`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L73) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L74) **field_declaration** `WORD wTime;`
- [L85–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L85-L96) **struct_specifier** `SNET_TYRANNY_A2FC_NEXTSCHED`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L87) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L88) **field_declaration** `TYRANNY_SCHED_NEXT sScheduleNext;`
- [L98–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L98-L114) **struct_specifier** `SNET_TYRANNY_F2A_BATTLEINFO_PC`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L100) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L101) **field_declaration** `DWORD dwCharID;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L102) **field_declaration** `BOOL bTyrannyMap;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L103) **field_declaration** `BOOL bDisableSystemBuffs;`
- [L116–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L116-L141) **struct_specifier** `SNET_TYRANNY_A2C_BATTLEINFO_PC`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L118) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L119) **field_declaration** `TYRANNY_SCHED_NEXT sScheduleNext;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L120) **field_declaration** `TYRANNY_STATE emState;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L121) **field_declaration** `float fRemain;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L122) **field_declaration** `WORD wLevelReq;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L123) **field_declaration** `WORD wPlayerLimit;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L124) **field_declaration** `bool bRegistered;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L125) **field_declaration** `bool bQueued;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L126) **field_declaration** `WORD wQueueNum;`
- [L143–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L143-L159) **struct_specifier** `SNETPC_TYRANNY_C2A_REGISTER_REQ`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L145) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L146) **field_declaration** `DWORD dwCharID;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L147) **field_declaration** `WORD wLevel;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L148) **field_declaration** `BOOL bRegister;`
- [L161–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L161-L175) **struct_specifier** `SNETPC_TYRANNY_A2C_REGISTER_FB`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L163) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L164) **field_declaration** `TYRANNY_REGISTER_FB emFB;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L165) **field_declaration** `WORD wQueueNum;`
- [L177–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L177-L187) **struct_specifier** `SNETPC_TYRANNY_A2C_QUEUE_MOVED`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L179) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L189–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L189-L201) **struct_specifier** `SNETPC_TYRANNY_A2C_QUEUE_UPDATE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L191) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L192) **field_declaration** `WORD wQueueNum;`
- [L203–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L203-L221) **struct_specifier** `SNETPC_TYRANNY_A2F_MAP_MOVE`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L205) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L206) **field_declaration** `SNATIVEID nidMAP;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L207) **field_declaration** `DWORD dwCharID;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L208) **field_declaration** `D3DXVECTOR3 vPos;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L209) **field_declaration** `BOOL bCurMapCheck;`
- [L223–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L223-L235) **struct_specifier** `SNETPC_TYRANNY_C2A_REJOIN_REQ`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L225) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L226) **field_declaration** `DWORD dwCharID;`
- [L237–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L237-L249) **struct_specifier** `SNETPC_TYRANNY_A2C_REJOIN_FB`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L239) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L240) **field_declaration** `TYRANNY_REJOIN_FB emFB;`
- [L251–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L251-L263) **struct_specifier** `SNETPC_TYRANNY_C2A_MAPEXIT_REQ`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L253) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L254) **field_declaration** `DWORD dwCharID;`
- [L265–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L265-L297) **struct_specifier** `SNETPC_TYRANNY_A2F_PLAYER_DATA`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L267) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L268) **field_declaration** `WORD wRankNum;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L269) **field_declaration** `TYRANNY_REGISTER_DATA sPlayerData[TYRANNY_PACKET_PLAYER_DATA_NUM];`
- [L300–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L300-L312) **struct_specifier** `SNETPC_TYRANNY_C2F_REVIVE_REQ`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L302) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L303) **field_declaration** `DWORD dwCharID;`
- [L314–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L314-L328) **struct_specifier** `SNETPC_TYRANNY_F2A_TOWER_CAPTURE`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L316) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L317) **field_declaration** `SNATIVEID sidMob;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L318) **field_declaration** `WORD wSchool;`
- [L330–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L330-L346) **struct_specifier** `SNETPC_TYRANNY_A2F_TOWER_CAPTURE`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L332) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L333) **field_declaration** `WORD wTowerSchool;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L334) **field_declaration** `WORD wTowerIndex;`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L335) **field_declaration** `WORD wTowerScore;`
- [L348–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L348-L364) **struct_specifier** `SNETPC_TYRANNY_F2C_TOWER_CAPTURE`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L350) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L351) **field_declaration** `WORD wTowerSchool;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L352) **field_declaration** `WORD wTowerIndex;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L353) **field_declaration** `WORD wTowerScore;`
- [L366–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L366-L378) **struct_specifier** `SNETPC_TYRANNY_C2A_TOWER_OWNER_INFO_REQ`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L368) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L369) **field_declaration** `DWORD dwCharID;`
- [L380–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L380-L396) **struct_specifier** `SNETPC_TYRANNY_A2C_TOWER_OWNER_INFO`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L382) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L383) **field_declaration** `WORD wTowerSchool[TYRANNY_TOWER_SIZE];`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L384) **field_declaration** `WORD wLastWinner;`
- [L398–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L398-L412) **struct_specifier** `SNETPC_TYRANNY_F2A_TOWER_SCORE`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L400) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L401) **field_declaration** `WORD wSchoolKilled;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L402) **field_declaration** `WORD wSchoolKiller;`
- [L415–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L415-L429) **struct_specifier** `SNETPC_TYRANNY_A2F_TOWER_WINNER`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L417) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L418) **field_declaration** `WORD wLastWinner;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L419) **field_declaration** `BOOL bFullCapture;`
- [L431–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L431-L445) **struct_specifier** `SNETPC_TYRANNY_F2C_TOWER_WINNER`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L433) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L434) **field_declaration** `WORD wLastWinner;`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L435) **field_declaration** `BOOL bFullCapture;`
- [L447–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L447-L480) **struct_specifier** `SNETPC_TYRANNY_F2C_RANKING_UPDATE`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L449) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L450) **field_declaration** `WORD wRankNum;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L451) **field_declaration** `TYRANNY_PLAYER_DATA sPlayerData[TYRANNY_PACKET_RANK_NUM];`
- [L482–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L482-L497) **struct_specifier** `SNETPC_TYRANNY_F2C_RANKING_END`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L484) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L485) **field_declaration** `WORD wPlayerNum[TYRANNY_SCHOOL_SIZE];`
- [L499–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L499-L526) **struct_specifier** `SNETPC_TYRANNY_F2A_RANKINFO_PC`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L501) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L502) **field_declaration** `WORD wRankNum;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L503) **field_declaration** `TYRANNY_PLAYER_DATA sPlayerData[TYRANNY_MINI_RANKING_NUM];`
- [L528–545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L528-L545) **struct_specifier** `SNETPC_TYRANNY_A2C_RANKINFO_PC`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L530) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L531) **field_declaration** `WORD wLastWinner;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L532) **field_declaration** `TYRANNY_PLAYER_DATA sPlayerData[TYRANNY_MINI_RANKING_NUM];`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L533) **field_declaration** `SNATIVEID sRewardBuff[TYRANNY_REWARD_BUFF_NUM];`
- [L547–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L547-L559) **struct_specifier** `SNETPC_TYRANNY_A2F_BUFF_RESET`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L549) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L550) **field_declaration** `DWORD dwCharID;`
- [L561–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L561-L581) **struct_specifier** `SNETPC_TYRANNY_A2F_BUFF_REWARD`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L563) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L564) **field_declaration** `DWORD dwCharID;`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L566) **field_declaration** `TYRANNY_BUFF_DATA sRewardBuffMain;`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L567) **field_declaration** `TYRANNY_BUFF_DATA sRewardBuff[TYRANNY_REWARD_BUFF_NUM];`
- [L583–600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L583-L600) **struct_specifier** `SNETPC_TYRANNY_A2F_BUFF_BATTLE`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L585) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L586) **field_declaration** `DWORD dwCharID;`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L588) **field_declaration** `TYRANNY_BUFF_DATA sBattleBuff[TYRANNY_BATTLE_BUFF_NUM];`

## Function list
- [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L16-L22) `SNET_TYRANNY_A2FC_STATE_REGISTER () : fTime(0.0f)` → [`SNET_TYRANNY_A2FC_STATE_REGISTER`](../../../symbols/b6.md#sym-b6f7dc0e75dc0d0de7d8f65b26f67510f8367156)
- [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L31-L40) `SNET_TYRANNY_A2FC_STATE_BATTLE () : fTime(0.0f)` → [`SNET_TYRANNY_A2FC_STATE_BATTLE`](../../../symbols/4b.md#sym-4bb1044ea64d4149a75c88cfeef3bbfc9a64654b)
- [L49–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L49-L56) `SNET_TYRANNY_A2FC_STATE_REWARD () : fTime(0.0f) , wWinnerSchool(TYRANNY_SCHOOL_SIZE)` → [`SNET_TYRANNY_A2FC_STATE_REWARD`](../../../symbols/2b.md#sym-2b5ac2c4e282b6529b9ee1fba383dd68a0733388)
- [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L63-L68) `SNET_TYRANNY_A2FC_STATE_ENDED ()` → [`SNET_TYRANNY_A2FC_STATE_ENDED`](../../../symbols/a4.md#sym-a4dbbaf638af7e7126d30ffe38ea4eb850e7b8e5)
- [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L76-L82) `SNET_TYRANNY_A2C_TOBATTLE_TIME () : wTime(0)` → [`SNET_TYRANNY_A2C_TOBATTLE_TIME`](../../../symbols/14.md#sym-1493069e4fd23583ae6632c533978359f0139b9e)
- [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L90-L95) `SNET_TYRANNY_A2FC_NEXTSCHED ()` → [`SNET_TYRANNY_A2FC_NEXTSCHED`](../../../symbols/1a.md#sym-1a506bdf46d33ec8c07a546e572a8e550a161d93)
- [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L105-L113) `SNET_TYRANNY_F2A_BATTLEINFO_PC () : dwCharID(GAEAID_NULL) , bTyrannyMap(FALSE) , bDisableSystemBuffs(FALSE) /*global buffs map setting, Juver, 2018/01/23 */` → [`SNET_TYRANNY_F2A_BATTLEINFO_PC`](../../../symbols/5b.md#sym-5b57cd4b27bb6256230d8d449ab362a3f60e4cd7)
- [L128–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L128-L140) `SNET_TYRANNY_A2C_BATTLEINFO_PC () : emState(TYRANNY_STATE_ENDED) , fRemain(0.0f) , wLevelReq(0) , wPlayerLimit(0) , bRegistered(false) , bQueued(false) , wQueueNum(0)` → [`SNET_TYRANNY_A2C_BATTLEINFO_PC`](../../../symbols/3b.md#sym-3b4fa68ca90ecfa7cf458b319b83150ea8e13c62)
- [L150–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L150-L158) `SNETPC_TYRANNY_C2A_REGISTER_REQ () : dwCharID(TYRANNY_PLAYER_NULL) , wLevel(1) , bRegister(FALSE)` → [`SNETPC_TYRANNY_C2A_REGISTER_REQ`](../../../symbols/cf.md#sym-cf1c56da569e578e8a3159fd47630f6357c78e29)
- [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L167-L174) `SNETPC_TYRANNY_A2C_REGISTER_FB() : emFB(TYRANNY_REGISTER_FB_FAILED) , wQueueNum(0)` → [`SNETPC_TYRANNY_A2C_REGISTER_FB`](../../../symbols/b3.md#sym-b3f08a45e0626d727d4f471b67ff3d94ceab14ed)
- [L181–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L181-L186) `SNETPC_TYRANNY_A2C_QUEUE_MOVED ()` → [`SNETPC_TYRANNY_A2C_QUEUE_MOVED`](../../../symbols/f9.md#sym-f9af5407b918118cf2e1306c198762fb69ed731e)
- [L194–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L194-L200) `SNETPC_TYRANNY_A2C_QUEUE_UPDATE () : wQueueNum(0)` → [`SNETPC_TYRANNY_A2C_QUEUE_UPDATE`](../../../symbols/33.md#sym-33e5900e36b5b8bdb651dce64d5291995902e48c)
- [L211–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L211-L220) `SNETPC_TYRANNY_A2F_MAP_MOVE () : nidMAP(false), dwCharID(GAEAID_NULL), vPos(0.0f,0.0f,0.0f), bCurMapCheck(FALSE)` → [`SNETPC_TYRANNY_A2F_MAP_MOVE`](../../../symbols/e3.md#sym-e368861fcb80c98b51a7f0f05f2a7eaba13a6c95)
- [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L228-L234) `SNETPC_TYRANNY_C2A_REJOIN_REQ () : dwCharID(TYRANNY_PLAYER_NULL)` → [`SNETPC_TYRANNY_C2A_REJOIN_REQ`](../../../symbols/a4.md#sym-a4522b5ebcc507ec8b092e1e687b5668e94e98b6)
- [L242–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L242-L248) `SNETPC_TYRANNY_A2C_REJOIN_FB() : emFB(TYRANNY_REJOIN_FB_FAILED)` → [`SNETPC_TYRANNY_A2C_REJOIN_FB`](../../../symbols/f6.md#sym-f6c4b896b85b849de58af3e603f82e0f8b5ba23f)
- [L256–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L256-L262) `SNETPC_TYRANNY_C2A_MAPEXIT_REQ () : dwCharID(TYRANNY_PLAYER_NULL)` → [`SNETPC_TYRANNY_C2A_MAPEXIT_REQ`](../../../symbols/b5.md#sym-b5d48dc992386a3ce2b5e145c5610ac568baa266)
- [L271–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L271-L277) `SNETPC_TYRANNY_A2F_PLAYER_DATA () : wRankNum(0)` → [`SNETPC_TYRANNY_A2F_PLAYER_DATA`](../../../symbols/9d.md#sym-9dcd1c306c9d2e7a37961594ebdc6125f9f4bc95)
- [L279–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L279-L288) `BOOL ADDRANK ( const TYRANNY_REGISTER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L290–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L290-L296) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L305-L311) `SNETPC_TYRANNY_C2F_REVIVE_REQ () : dwCharID(TYRANNY_PLAYER_NULL)` → [`SNETPC_TYRANNY_C2F_REVIVE_REQ`](../../../symbols/95.md#sym-95684fe1ab422326e3b6f1ae218b1f39d1475a63)
- [L320–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L320-L327) `SNETPC_TYRANNY_F2A_TOWER_CAPTURE () : sidMob(NATIVEID_NULL()) , wSchool(TYRANNY_SCHOOL_SIZE)` → [`SNETPC_TYRANNY_F2A_TOWER_CAPTURE`](../../../symbols/42.md#sym-421c6927c2de8ae12a9511e5a6aeb0647d952c24)
- [L337–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L337-L345) `SNETPC_TYRANNY_A2F_TOWER_CAPTURE () : wTowerSchool(TYRANNY_SCHOOL_SIZE) , wTowerIndex(TYRANNY_TOWER_SIZE) , wTowerScore(0)` → [`SNETPC_TYRANNY_A2F_TOWER_CAPTURE`](../../../symbols/d5.md#sym-d51e44cae4b08f2cc3cdd9fc71e42b3f4879e6a3)
- [L355–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L355-L363) `SNETPC_TYRANNY_F2C_TOWER_CAPTURE () : wTowerSchool(TYRANNY_SCHOOL_SIZE) , wTowerIndex(TYRANNY_TOWER_SIZE) , wTowerScore(0)` → [`SNETPC_TYRANNY_F2C_TOWER_CAPTURE`](../../../symbols/f5.md#sym-f531ea4c6ebdfa7cf33653479ff157f337759923)
- [L371–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L371-L377) `SNETPC_TYRANNY_C2A_TOWER_OWNER_INFO_REQ () : dwCharID(TYRANNY_PLAYER_NULL)` → [`SNETPC_TYRANNY_C2A_TOWER_OWNER_INFO_REQ`](../../../symbols/e0.md#sym-e05a99975627f5e3d3da548138eb9e0efe6d3c4e)
- [L386–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L386-L395) `SNETPC_TYRANNY_A2C_TOWER_OWNER_INFO () : wLastWinner(TYRANNY_SCHOOL_SIZE)` → [`SNETPC_TYRANNY_A2C_TOWER_OWNER_INFO`](../../../symbols/49.md#sym-491788a52b3a122196cd1bac96fe472357db7784)
- [L404–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L404-L411) `SNETPC_TYRANNY_F2A_TOWER_SCORE () : wSchoolKilled(TYRANNY_SCHOOL_SIZE) , wSchoolKiller(TYRANNY_SCHOOL_SIZE)` → [`SNETPC_TYRANNY_F2A_TOWER_SCORE`](../../../symbols/fe.md#sym-feca8b3ead4201710bfa9fc6959635d00ef5fa4c)
- [L421–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L421-L428) `SNETPC_TYRANNY_A2F_TOWER_WINNER () : wLastWinner(TYRANNY_SCHOOL_SIZE) , bFullCapture(FALSE)` → [`SNETPC_TYRANNY_A2F_TOWER_WINNER`](../../../symbols/3a.md#sym-3a329241c141c339946ce67c41ccb16305661f7b)
- [L437–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L437-L444) `SNETPC_TYRANNY_F2C_TOWER_WINNER () : wLastWinner(TYRANNY_SCHOOL_SIZE) , bFullCapture(FALSE)` → [`SNETPC_TYRANNY_F2C_TOWER_WINNER`](../../../symbols/e3.md#sym-e33e9cbf39220c3d2e3a13d9c8f22616ca22a61e)
- [L453–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L453-L459) `SNETPC_TYRANNY_F2C_RANKING_UPDATE () : wRankNum(0)` → [`SNETPC_TYRANNY_F2C_RANKING_UPDATE`](../../../symbols/7e.md#sym-7ebe32503c550d50a8a2c6b98b93936152baa922)
- [L461–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L461-L471) `BOOL ADDRANK ( const TYRANNY_PLAYER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L473–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L473-L479) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L487–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L487-L496) `SNETPC_TYRANNY_F2C_RANKING_END ()` → [`SNETPC_TYRANNY_F2C_RANKING_END`](../../../symbols/61.md#sym-61eb8ed093564ecb0eb279e3638f0ea216a3a4e1)
- [L505–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L505-L511) `SNETPC_TYRANNY_F2A_RANKINFO_PC () : wRankNum(0)` → [`SNETPC_TYRANNY_F2A_RANKINFO_PC`](../../../symbols/2f.md#sym-2f3581848c2046a38753dc23f37b3e83cc1a15cc)
- [L513–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L513-L525) `bool ADDRANK ( const TYRANNY_PLAYER_DATA& sRANK )` → [`ADDRANK`](../../../symbols/1f.md#sym-1f884d1cb3c3959534c31adcb1c2b2f44a813ec5)
- [L535–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L535-L544) `SNETPC_TYRANNY_A2C_RANKINFO_PC () : wLastWinner(TYRANNY_SCHOOL_SIZE)` → [`SNETPC_TYRANNY_A2C_RANKINFO_PC`](../../../symbols/db.md#sym-db2b608e34fdd6b10a591a302e8a7b58f784aff5)
- [L552–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L552-L558) `SNETPC_TYRANNY_A2F_BUFF_RESET () : dwCharID(GAEAID_NULL)` → [`SNETPC_TYRANNY_A2F_BUFF_RESET`](../../../symbols/ef.md#sym-ef9011ea2b39770518ec0604a6e4eeb1a2252f24)
- [L569–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L569-L580) `SNETPC_TYRANNY_A2F_BUFF_REWARD () : dwCharID(GAEAID_NULL)` → [`SNETPC_TYRANNY_A2F_BUFF_REWARD`](../../../symbols/ec.md#sym-ec1196c20fdf66aa449b655e289cac1017bdd738)
- [L590–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L590-L599) `SNETPC_TYRANNY_A2F_BUFF_BATTLE () : dwCharID(GAEAID_NULL)` → [`SNETPC_TYRANNY_A2F_BUFF_BATTLE`](../../../symbols/16.md#sym-16181bb44b378274920dd1a5e9c0f8c0659a3669)

### SNET_TYRANNY_A2FC_STATE_REGISTER — [L16–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L16-L22)

`SNET_TYRANNY_A2FC_STATE_REGISTER () : fTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L19) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L19) **sizeof_expression** `sizeof(*this)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L20) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2FC_STATE_REGISTER`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L21) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L21) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_A2FC_STATE_BATTLE — [L31–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L31-L40)

`SNET_TYRANNY_A2FC_STATE_BATTLE () : fTime(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L34) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L34) **for_statement** `for( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L34) **init_declarator** `i=0`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L34) **update_expression** `++i`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L35) **assignment_expression** `wPlayerNum[i] = 0`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L37) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L37) **sizeof_expression** `sizeof(*this)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L38) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2FC_STATE_BATTLE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L39) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L39) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_A2FC_STATE_REWARD — [L49–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L49-L56)

`SNET_TYRANNY_A2FC_STATE_REWARD () : fTime(0.0f) , wWinnerSchool(TYRANNY_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L53) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L53) **sizeof_expression** `sizeof(*this)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L54) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2FC_STATE_REWARD`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L55) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L55) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_A2FC_STATE_ENDED — [L63–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L63-L68)

`SNET_TYRANNY_A2FC_STATE_ENDED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L65) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L65) **sizeof_expression** `sizeof(*this)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L66) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2FC_STATE_ENDED`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L67) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L67) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_A2C_TOBATTLE_TIME — [L76–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L76-L82)

`SNET_TYRANNY_A2C_TOBATTLE_TIME () : wTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L79) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L79) **sizeof_expression** `sizeof(*this)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L80) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_TOBATTLE_TIME`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L81) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L81) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_A2FC_NEXTSCHED — [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L90-L95)

`SNET_TYRANNY_A2FC_NEXTSCHED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L92) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L92) **sizeof_expression** `sizeof(*this)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L93) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2FC_NEXTSCHED`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L94) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L94) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_F2A_BATTLEINFO_PC — [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L105-L113)

`SNET_TYRANNY_F2A_BATTLEINFO_PC () : dwCharID(GAEAID_NULL) , bTyrannyMap(FALSE) , bDisableSystemBuffs(FALSE) /*global buffs map setting, Juver, 2018/01/23 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L110) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L110) **sizeof_expression** `sizeof(*this)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L111) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2A_BATTLEINFO_PC`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L112) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L112) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_TYRANNY_A2C_BATTLEINFO_PC — [L128–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L128-L140)

`SNET_TYRANNY_A2C_BATTLEINFO_PC () : emState(TYRANNY_STATE_ENDED) , fRemain(0.0f) , wLevelReq(0) , wPlayerLimit(0) , bRegistered(false) , bQueued(false) , wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L137) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L137) **sizeof_expression** `sizeof(*this)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L138) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_BATTLEINFO_PC`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L139) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L139) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_C2A_REGISTER_REQ — [L150–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L150-L158)

`SNETPC_TYRANNY_C2A_REGISTER_REQ () : dwCharID(TYRANNY_PLAYER_NULL) , wLevel(1) , bRegister(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L155) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L155) **sizeof_expression** `sizeof(*this)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L156) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_C2A_REGISTER_REQ`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L157) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L157) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2C_REGISTER_FB — [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L167-L174)

`SNETPC_TYRANNY_A2C_REGISTER_FB() : emFB(TYRANNY_REGISTER_FB_FAILED) , wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L171) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L171) **sizeof_expression** `sizeof(*this)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L172) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_REGISTER_FB`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L173) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L173) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2C_QUEUE_MOVED — [L181–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L181-L186)

`SNETPC_TYRANNY_A2C_QUEUE_MOVED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L183) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L183) **sizeof_expression** `sizeof(*this)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L184) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_QUEUE_MOVED`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L185) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L185) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2C_QUEUE_UPDATE — [L194–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L194-L200)

`SNETPC_TYRANNY_A2C_QUEUE_UPDATE () : wQueueNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L197) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L197) **sizeof_expression** `sizeof(*this)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L198) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_QUEUE_UPDATE`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L199) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L199) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_MAP_MOVE — [L211–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L211-L220)

`SNETPC_TYRANNY_A2F_MAP_MOVE () : nidMAP(false), dwCharID(GAEAID_NULL), vPos(0.0f,0.0f,0.0f), bCurMapCheck(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L217) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L217) **sizeof_expression** `sizeof(*this)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L218) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_MAP_MOVE`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L219) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L219) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_C2A_REJOIN_REQ — [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L228-L234)

`SNETPC_TYRANNY_C2A_REJOIN_REQ () : dwCharID(TYRANNY_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L231) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L231) **sizeof_expression** `sizeof(*this)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L232) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_C2A_REJOIN_REQ`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L233) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L233) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2C_REJOIN_FB — [L242–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L242-L248)

`SNETPC_TYRANNY_A2C_REJOIN_FB() : emFB(TYRANNY_REJOIN_FB_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L245) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L245) **sizeof_expression** `sizeof(*this)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L246) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_REJOIN_FB`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L247) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L247) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_C2A_MAPEXIT_REQ — [L256–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L256-L262)

`SNETPC_TYRANNY_C2A_MAPEXIT_REQ () : dwCharID(TYRANNY_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L259) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L259) **sizeof_expression** `sizeof(*this)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L260) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_C2A_MAPEXIT_REQ`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L261) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L261) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_PLAYER_DATA — [L271–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L271-L277)

`SNETPC_TYRANNY_A2F_PLAYER_DATA () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L274) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L274) **sizeof_expression** `sizeof(*this)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L275) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_PLAYER_DATA`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L276) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L276) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L279–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L279-L288)

`BOOL ADDRANK ( const TYRANNY_REGISTER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L281) **binary_expression** `wRankNum == TYRANNY_PACKET_PLAYER_DATA_NUM`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L281) **if_statement** `if ( wRankNum == TYRANNY_PACKET_PLAYER_DATA_NUM )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L281) **return_statement** `return FALSE;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L282) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L283) **update_expression** `wRankNum++`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L285) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(TYRANNY_REGISTER_DATA) * ( TYRANNY_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L285) **binary_expression** `TYRANNY_PACKET_PLAYER_DATA_NUM - wRankNum`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L285) **binary_expression** `sizeof(*this) - sizeof(TYRANNY_REGISTER_DATA) * ( TYRANNY_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L285) **binary_expression** `sizeof(TYRANNY_REGISTER_DATA) * ( TYRANNY_PACKET_PLAYER_DATA_NUM - wRankNum )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L285) **sizeof_expression** `sizeof(*this)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L285) **sizeof_expression** `sizeof(TYRANNY_REGISTER_DATA)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L286) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L286) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L287) **return_statement** `return TRUE;`

### Reset — [L290–296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L290-L296)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L292) **assignment_expression** `wRankNum = 0`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L293) **binary_expression** `i<TYRANNY_PACKET_PLAYER_DATA_NUM`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L293) **for_statement** `for( int i=0; i<TYRANNY_PACKET_PLAYER_DATA_NUM; ++i )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L293) **init_declarator** `i=0`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L293) **update_expression** `++i`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L294) **assignment_expression** `sPlayerData[i] = TYRANNY_REGISTER_DATA()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L294) **call_expression** `TYRANNY_REGISTER_DATA()`

### SNETPC_TYRANNY_C2F_REVIVE_REQ — [L305–311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L305-L311)

`SNETPC_TYRANNY_C2F_REVIVE_REQ () : dwCharID(TYRANNY_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L308) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L308) **sizeof_expression** `sizeof(*this)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L309) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_C2F_REVIVE_REQ`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L310) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L310) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_F2A_TOWER_CAPTURE — [L320–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L320-L327)

`SNETPC_TYRANNY_F2A_TOWER_CAPTURE () : sidMob(NATIVEID_NULL()) , wSchool(TYRANNY_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L321) **call_expression** `NATIVEID_NULL()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L324) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L324) **sizeof_expression** `sizeof(*this)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L325) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2A_TOWER_CAPTURE`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L326) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L326) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_TOWER_CAPTURE — [L337–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L337-L345)

`SNETPC_TYRANNY_A2F_TOWER_CAPTURE () : wTowerSchool(TYRANNY_SCHOOL_SIZE) , wTowerIndex(TYRANNY_TOWER_SIZE) , wTowerScore(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L342) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L342) **sizeof_expression** `sizeof(*this)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L343) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_TOWER_CAPTURE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L344) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L344) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_F2C_TOWER_CAPTURE — [L355–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L355-L363)

`SNETPC_TYRANNY_F2C_TOWER_CAPTURE () : wTowerSchool(TYRANNY_SCHOOL_SIZE) , wTowerIndex(TYRANNY_TOWER_SIZE) , wTowerScore(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L360) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L360) **sizeof_expression** `sizeof(*this)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L361) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2C_TOWER_CAPTURE`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L362) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L362) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_C2A_TOWER_OWNER_INFO_REQ — [L371–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L371-L377)

`SNETPC_TYRANNY_C2A_TOWER_OWNER_INFO_REQ () : dwCharID(TYRANNY_PLAYER_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L374) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L374) **sizeof_expression** `sizeof(*this)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L375) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_C2A_TOWER_INFO_REQ`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L376) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L376) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2C_TOWER_OWNER_INFO — [L386–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L386-L395)

`SNETPC_TYRANNY_A2C_TOWER_OWNER_INFO () : wLastWinner(TYRANNY_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L389) **binary_expression** `i<TYRANNY_TOWER_SIZE`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L389) **for_statement** `for( int i=0; i<TYRANNY_TOWER_SIZE; ++ i )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L389) **init_declarator** `i=0`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L389) **update_expression** `++ i`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L390) **assignment_expression** `wTowerSchool[i] = TYRANNY_SCHOOL_SIZE`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L392) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L392) **sizeof_expression** `sizeof(*this)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L393) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_TOWER_INFO`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L394) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L394) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_F2A_TOWER_SCORE — [L404–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L404-L411)

`SNETPC_TYRANNY_F2A_TOWER_SCORE () : wSchoolKilled(TYRANNY_SCHOOL_SIZE) , wSchoolKiller(TYRANNY_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L408) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L408) **sizeof_expression** `sizeof(*this)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L409) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2A_TOWER_SCORE`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L410) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L410) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_TOWER_WINNER — [L421–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L421-L428)

`SNETPC_TYRANNY_A2F_TOWER_WINNER () : wLastWinner(TYRANNY_SCHOOL_SIZE) , bFullCapture(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L425) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L425) **sizeof_expression** `sizeof(*this)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L426) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_TOWER_WINNER`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L427) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L427) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_F2C_TOWER_WINNER — [L437–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L437-L444)

`SNETPC_TYRANNY_F2C_TOWER_WINNER () : wLastWinner(TYRANNY_SCHOOL_SIZE) , bFullCapture(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L441) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L441) **sizeof_expression** `sizeof(*this)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L442) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2C_TOWER_WINNER`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L443) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L443) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_F2C_RANKING_UPDATE — [L453–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L453-L459)

`SNETPC_TYRANNY_F2C_RANKING_UPDATE () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L456) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L456) **sizeof_expression** `sizeof(*this)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L457) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2C_RANKING_UPDATE`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L458) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L458) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L461–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L461-L471)

`BOOL ADDRANK ( const TYRANNY_PLAYER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L463) **binary_expression** `wRankNum == TYRANNY_PACKET_RANK_NUM`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L463) **if_statement** `if ( wRankNum == TYRANNY_PACKET_RANK_NUM )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L463) **return_statement** `return FALSE;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L465) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L466) **update_expression** `wRankNum++`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L468) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(TYRANNY_PLAYER_DATA) * ( TYRANNY_PACKET_RANK_NUM - wRankNum )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L468) **binary_expression** `TYRANNY_PACKET_RANK_NUM - wRankNum`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L468) **binary_expression** `sizeof(*this) - sizeof(TYRANNY_PLAYER_DATA) * ( TYRANNY_PACKET_RANK_NUM - wRankNum )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L468) **binary_expression** `sizeof(TYRANNY_PLAYER_DATA) * ( TYRANNY_PACKET_RANK_NUM - wRankNum )`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L468) **sizeof_expression** `sizeof(*this)`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L468) **sizeof_expression** `sizeof(TYRANNY_PLAYER_DATA)`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L469) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L469) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L470) **return_statement** `return TRUE;`

### Reset — [L473–479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L473-L479)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L475) **assignment_expression** `wRankNum = 0`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L476) **binary_expression** `i<TYRANNY_PACKET_RANK_NUM`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L476) **for_statement** `for( int i=0; i<TYRANNY_PACKET_RANK_NUM; ++i )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L476) **init_declarator** `i=0`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L476) **update_expression** `++i`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L477) **assignment_expression** `sPlayerData[i] = TYRANNY_PLAYER_DATA()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L477) **call_expression** `TYRANNY_PLAYER_DATA()`

### SNETPC_TYRANNY_F2C_RANKING_END — [L487–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L487-L496)

`SNETPC_TYRANNY_F2C_RANKING_END ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L489) **binary_expression** `i<TYRANNY_SCHOOL_SIZE`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L489) **for_statement** `for( int i=0; i<TYRANNY_SCHOOL_SIZE; ++i )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L489) **init_declarator** `i=0`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L489) **update_expression** `++i`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L490) **assignment_expression** `wPlayerNum[i] = 0`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L493) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L493) **sizeof_expression** `sizeof(*this)`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L494) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2C_RANKING_END`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L495) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L495) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_F2A_RANKINFO_PC — [L505–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L505-L511)

`SNETPC_TYRANNY_F2A_RANKINFO_PC () : wRankNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L508) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L508) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L508) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L508) **sizeof_expression** `sizeof(WORD)`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L509) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_F2A_RANKINFO_PC`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L510) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L510) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### ADDRANK — [L513–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L513-L525)

`bool ADDRANK ( const TYRANNY_PLAYER_DATA& sRANK )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L515) **binary_expression** `TYRANNY_MINI_RANKING_NUM==wRankNum`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L515) **if_statement** `if ( TYRANNY_MINI_RANKING_NUM==wRankNum )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L515) **return_statement** `return false;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L517) **assignment_expression** `sPlayerData[wRankNum] = sRANK`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L519) **update_expression** `++wRankNum`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(WORD) + sizeof(TYRANNY_PLAYER_DATA)*wRankNum`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(WORD) + sizeof(TYRANNY_PLAYER_DATA)*wRankNum`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **binary_expression** `sizeof(TYRANNY_PLAYER_DATA)*wRankNum`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **sizeof_expression** `sizeof(TYRANNY_PLAYER_DATA)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L521) **sizeof_expression** `sizeof(WORD)`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L522) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L522) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L524) **return_statement** `return true;`

### SNETPC_TYRANNY_A2C_RANKINFO_PC — [L535–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L535-L544)

`SNETPC_TYRANNY_A2C_RANKINFO_PC () : wLastWinner(TYRANNY_SCHOOL_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L538) **binary_expression** `i<TYRANNY_REWARD_BUFF_NUM`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L538) **for_statement** `for( int i=0; i<TYRANNY_REWARD_BUFF_NUM; ++i )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L538) **init_declarator** `i=0`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L538) **update_expression** `++i`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L539) **assignment_expression** `sRewardBuff[i] = NATIVEID_NULL()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L539) **call_expression** `NATIVEID_NULL()`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L541) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L541) **sizeof_expression** `sizeof(*this)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L542) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2C_RANKINFO_PC`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L543) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L543) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_BUFF_RESET — [L552–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L552-L558)

`SNETPC_TYRANNY_A2F_BUFF_RESET () : dwCharID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L555) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L555) **sizeof_expression** `sizeof(*this)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L556) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_BUFF_RESET`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L557) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L557) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_BUFF_REWARD — [L569–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L569-L580)

`SNETPC_TYRANNY_A2F_BUFF_REWARD () : dwCharID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L572) **assignment_expression** `sRewardBuffMain = TYRANNY_BUFF_DATA()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L572) **call_expression** `TYRANNY_BUFF_DATA()`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L574) **binary_expression** `i<TYRANNY_REWARD_BUFF_NUM`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L574) **for_statement** `for( int i=0; i<TYRANNY_REWARD_BUFF_NUM; ++i )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L574) **init_declarator** `i=0`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L574) **update_expression** `++i`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L575) **assignment_expression** `sRewardBuff[i] = TYRANNY_BUFF_DATA()`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L575) **call_expression** `TYRANNY_BUFF_DATA()`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L577) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L577) **sizeof_expression** `sizeof(*this)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L578) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_BUFF_REWARD`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L579) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L579) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_TYRANNY_A2F_BUFF_BATTLE — [L590–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L590-L599)

`SNETPC_TYRANNY_A2F_BUFF_BATTLE () : dwCharID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L593) **binary_expression** `i<TYRANNY_BATTLE_BUFF_NUM`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L593) **for_statement** `for( int i=0; i<TYRANNY_BATTLE_BUFF_NUM; ++i )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L593) **init_declarator** `i=0`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L593) **update_expression** `++i`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L594) **assignment_expression** `sBattleBuff[i] = TYRANNY_BUFF_DATA()`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L594) **call_expression** `TYRANNY_BUFF_DATA()`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L596) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L596) **sizeof_expression** `sizeof(*this)`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L597) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_TYRANNY_A2F_BUFF_BATTLE`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L598) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L598) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L21), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L39), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L55), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L67), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L81), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L94), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L112), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L139), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L157), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L173), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L185), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L199), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L219), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L233), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L247), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L261), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L276), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L286), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L310), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L326), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L344), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L362), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L376), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L394), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L410), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L427), [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L443), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L458), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L469), [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L495), [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L510), [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L522), [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L543), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L557), [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L579), [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L598)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L321), [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L539)
- [`TYRANNY_BUFF_DATA`](../../../symbols/f5.md#sym-f53fa694ddbc8a595ce5e70e449d153ac9b6137e): [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L572), [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L575), [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L594)
- [`TYRANNY_PLAYER_DATA`](../../../symbols/96.md#sym-967b0ca9e17404870af0e3e32bb3768b9ecb5669): [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L477)
- [`TYRANNY_REGISTER_DATA`](../../../symbols/74.md#sym-74b44adb1a04abb3e631c00b7e650620e676ce35): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlTyrannyMsg.h#L294)
