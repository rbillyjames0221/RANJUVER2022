# RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h)

- Encoding: `utf-8-sig`; lines: 550
- Parsed function definitions: 30; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L5-L10) **enum_specifier** `EMQUEST_COMPLETE_FB`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L7) **enumerator** `EMQUEST_COMPLETE_FB_FAIL = 0`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L8) **enumerator** `EMQUEST_COMPLETE_FB_OK = 1`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L9) **enumerator** `EMQUEST_COMPLETE_FB_NOINVEN = 2`
- [L17–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L17-L29) **struct_specifier** `SNET_QUEST_PROG_GIVEUP`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L19) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L20) **field_declaration** `DWORD dwQUESTID;`
- [L32–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L32-L44) **struct_specifier** `SNET_QUEST_PROG_DEL`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L34) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L35) **field_declaration** `DWORD dwQUESTID;`
- [L46–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L46-L75) **struct_specifier** `SNET_QUEST_PROG_STREAM`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L48) **enumerator** `EMSIZE_MAX = NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)-sizeof(DWORD)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L50) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L52) **field_declaration** `DWORD dwLengthStream;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L53) **field_declaration** `BYTE arraySTREAM[EMSIZE_MAX];`
- [L77–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L77-L89) **struct_specifier** `SNET_QUEST_END_DEL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L79) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L80) **field_declaration** `DWORD dwQUESTID;`
- [L91–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L91-L120) **struct_specifier** `SNET_QUEST_END_STREAM`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L93) **enumerator** `EMSIZE_MAX = NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)-sizeof(DWORD)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L95) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L97) **field_declaration** `DWORD dwLengthStream;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L98) **field_declaration** `BYTE arraySTREAM[EMSIZE_MAX];`
- [L122–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L122-L164) **struct_specifier** `SNET_QUEST_PROG_STEP_STREAM`
- [L124–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124-L126) **enumerator** `EMSIZE_MAX = NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD)-sizeof(DWORD)-sizeof(DWORD) -sizeof(DWORD)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L128) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L130) **field_declaration** `DWORD dwQID;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L131) **field_declaration** `DWORD dwQSTEP;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L132) **field_declaration** `DWORD dwFlag;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L134) **field_declaration** `DWORD dwLengthStream;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L135) **field_declaration** `BYTE arraySTREAM[EMSIZE_MAX];`
- [L166–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L166-L204) **struct_specifier** `SNET_QUEST_PROG_INVEN`
- [L168–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L168-L170) **enumerator** `EMSIZE_MAX = NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD) -sizeof(DWORD)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L172) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L174) **field_declaration** `DWORD dwQID;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L176) **field_declaration** `DWORD dwLengthStream;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L177) **field_declaration** `BYTE arraySTREAM[EMSIZE_MAX];`
- [L206–225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L206-L225) **struct_specifier** `SNET_QUEST_STEP_NPC_TALK`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L208) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L210) **field_declaration** `DWORD dwNpcID;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L211) **field_declaration** `DWORD dwTalkID;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L213) **field_declaration** `DWORD dwQUESTID;`
- [L227–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L227-L242) **struct_specifier** `SNET_QUEST_STEP_NPC_TALK_FB`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L229) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L231) **field_declaration** `DWORD dwQID;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L232) **field_declaration** `DWORD dwQSTEP;`
- [L244–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L244-L264) **struct_specifier** `SNET_QUEST_PROG_MOBKILL`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L246) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L248) **field_declaration** `DWORD dwQID;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L249) **field_declaration** `DWORD dwQSTEP;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L251) **field_declaration** `bool bMOBKILL_ALL;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L252) **field_declaration** `DWORD dwMOBKILL;`
- [L265–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L265-L283) **struct_specifier** `SNET_QUEST_PARTY_PROG_MOBKILL`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L267) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L269) **field_declaration** `DWORD dwQID;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L270) **field_declaration** `DWORD dwQSTEP;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L272) **field_declaration** `bool bMOBKILL_ALL;`
- [L285–304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L285-L304) **struct_specifier** `SNET_QUEST_PROG_QITEM`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L287) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L289) **field_declaration** `DWORD dwQID;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L290) **field_declaration** `DWORD dwQSTEP;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L292) **field_declaration** `bool bQITEM;`
- [L306–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L306-L325) **struct_specifier** `SNET_QUEST_PARTY_PROG_QITEM`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L308) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L310) **field_declaration** `DWORD dwQID;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L311) **field_declaration** `DWORD dwQSTEP;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L313) **field_declaration** `bool bQITEM;`
- [L327–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L327-L346) **struct_specifier** `SNET_QUEST_PROG_REACHZONE`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L329) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L331) **field_declaration** `DWORD dwQID;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L332) **field_declaration** `DWORD dwQSTEP;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L334) **field_declaration** `bool bREACHZONE;`
- [L349–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L349-L370) **struct_specifier** `SNETPC_QUEST_PROG_INVEN_TURNNUM`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L351) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L353) **field_declaration** `DWORD dwQID;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L354) **field_declaration** `WORD wPosX;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L355) **field_declaration** `WORD wPosY;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L357) **field_declaration** `WORD wTurnNum;`
- [L372–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L372-L384) **struct_specifier** `SNETPC_QUEST_PROG_INVEN_PICKUP`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L374) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L375) **field_declaration** `SNATIVEID sNID_ITEM;`
- [L387–401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L387-L401) **struct_specifier** `SNETPC_QUEST_PROG_INVEN_INSERT`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L389) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L391) **field_declaration** `DWORD dwQID;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L392) **field_declaration** `SINVENITEM Data;`
- [L404–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L404-L422) **struct_specifier** `SNETPC_QUEST_PROG_INVEN_DELETE`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L406) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L408) **field_declaration** `DWORD dwQID;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L409) **field_declaration** `WORD wPosX;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L410) **field_declaration** `WORD wPosY;`
- [L424–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L424-L437) **struct_specifier** `SNETPC_QUEST_PROG_READ`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L426) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L428) **field_declaration** `DWORD dwQID;`
- [L439–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L439-L454) **struct_specifier** `SNETPC_QUEST_PROG_TIME`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L441) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L443) **field_declaration** `DWORD dwQID;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L444) **field_declaration** `float fELAPS;`
- [L456–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L456-L469) **struct_specifier** `SNETPC_QUEST_PROG_TIMEOVER`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L458) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L460) **field_declaration** `DWORD dwQID;`
- [L471–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L471-L484) **struct_specifier** `SNETPC_QUEST_PROG_NONDIE`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L473) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L475) **field_declaration** `DWORD dwQID;`
- [L486–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L486-L499) **struct_specifier** `SNETPC_QUEST_PROG_LEAVEMAP`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L488) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L490) **field_declaration** `DWORD dwQID;`
- [L501–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L501-L514) **struct_specifier** `SNETPC_QUEST_PROG_LEVEL`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L503) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L505) **field_declaration** `DWORD dwQID;`
- [L516–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L516-L531) **struct_specifier** `SNETPC_QUEST_COMPLETE_FB`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L518) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L520) **field_declaration** `DWORD dwQID;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L521) **field_declaration** `EMQUEST_COMPLETE_FB emFB;`
- [L533–546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L533-L546) **struct_specifier** `SNETPC_REQ_QUEST_COMPLETE`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L535) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L537) **field_declaration** `DWORD dwQID;`

## Function list
- [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L22-L28) `SNET_QUEST_PROG_GIVEUP () : dwQUESTID(0)` → [`SNET_QUEST_PROG_GIVEUP`](../../../symbols/4e.md#sym-4eb98729eb041d46451672cdf479759deb4478c4)
- [L37–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L37-L43) `SNET_QUEST_PROG_DEL () : dwQUESTID(0)` → [`SNET_QUEST_PROG_DEL`](../../../symbols/ed.md#sym-ed13df1b2d8b0be7672aedfda81c6cd0c10cfba7)
- [L55–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L55-L61) `SNET_QUEST_PROG_STREAM () : dwLengthStream(0)` → [`SNET_QUEST_PROG_STREAM`](../../../symbols/9c.md#sym-9c971271ee1ceb88e3cf444152c097fcb4c220f5)
- [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L63-L74) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )` → [`SETSTREAM`](../../../symbols/0e.md#sym-0eb4a86df91cb3980d15fe65aeca3552f108f7f0)
- [L82–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L82-L88) `SNET_QUEST_END_DEL () : dwQUESTID(0)` → [`SNET_QUEST_END_DEL`](../../../symbols/2e.md#sym-2e661e10698fcc6ced20749597089704e049a223)
- [L100–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L100-L106) `SNET_QUEST_END_STREAM () : dwLengthStream(0)` → [`SNET_QUEST_END_STREAM`](../../../symbols/95.md#sym-95c630c6fc0bbf450040cd8fcb6f92e331be3f0d)
- [L108–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L108-L119) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )` → [`SETSTREAM`](../../../symbols/0e.md#sym-0eb4a86df91cb3980d15fe65aeca3552f108f7f0)
- [L137–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L137-L148) `SNET_QUEST_PROG_STEP_STREAM () : dwQID(0), dwQSTEP(0), dwFlag(0), dwLengthStream(0)` → [`SNET_QUEST_PROG_STEP_STREAM`](../../../symbols/04.md#sym-04edcbd2dc4d13124af7a257aa8c73f5606d22c6)
- [L150–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L150-L163) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )` → [`SETSTREAM`](../../../symbols/0e.md#sym-0eb4a86df91cb3980d15fe65aeca3552f108f7f0)
- [L179–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L179-L188) `SNET_QUEST_PROG_INVEN () : dwQID(0), dwLengthStream(0)` → [`SNET_QUEST_PROG_INVEN`](../../../symbols/59.md#sym-5996cb81ee014265638b2a57893f65285dd06095)
- [L190–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L190-L203) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )` → [`SETSTREAM`](../../../symbols/0e.md#sym-0eb4a86df91cb3980d15fe65aeca3552f108f7f0)
- [L215–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L215-L224) `SNET_QUEST_STEP_NPC_TALK () : dwNpcID(0), dwTalkID(0), dwQUESTID(0)` → [`SNET_QUEST_STEP_NPC_TALK`](../../../symbols/fc.md#sym-fcd7f4b4a828fdfd050e9576b086ca0b19278c65)
- [L234–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L234-L241) `SNET_QUEST_STEP_NPC_TALK_FB () : dwQID(0), dwQSTEP(0)` → [`SNET_QUEST_STEP_NPC_TALK_FB`](../../../symbols/b5.md#sym-b56fcef8da92d1a98d7a78e5a16004004b57c85b)
- [L254–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L254-L263) `SNET_QUEST_PROG_MOBKILL () : dwQID(0), dwQSTEP(0), bMOBKILL_ALL(0), dwMOBKILL(0)` → [`SNET_QUEST_PROG_MOBKILL`](../../../symbols/06.md#sym-063449ced954d7f9236f030fe7c4b2fa92f821b7)
- [L274–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L274-L282) `SNET_QUEST_PARTY_PROG_MOBKILL () : dwQID(0), dwQSTEP(0), bMOBKILL_ALL(0)` → [`SNET_QUEST_PARTY_PROG_MOBKILL`](../../../symbols/b4.md#sym-b4312c6049b16f3f7c84c7297d982449df2b894b)
- [L294–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L294-L303) `SNET_QUEST_PROG_QITEM () : dwQID(0), dwQSTEP(0), bQITEM(0)` → [`SNET_QUEST_PROG_QITEM`](../../../symbols/03.md#sym-03d2528990c203fd7cf731dd0aed79c941b62f03)
- [L315–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L315-L324) `SNET_QUEST_PARTY_PROG_QITEM () : dwQID(0), dwQSTEP(0), bQITEM(0)` → [`SNET_QUEST_PARTY_PROG_QITEM`](../../../symbols/14.md#sym-14394e6745e5928f7cf03f2753808413a7e46e57)
- [L336–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L336-L345) `SNET_QUEST_PROG_REACHZONE () : dwQID(0), dwQSTEP(0), bREACHZONE(0)` → [`SNET_QUEST_PROG_REACHZONE`](../../../symbols/35.md#sym-35f94202c4a2569a1a91764dcc6ff2c26774ee3d)
- [L359–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L359-L369) `SNETPC_QUEST_PROG_INVEN_TURNNUM () : dwQID(0), wPosX(0), wPosY(0), wTurnNum(0)` → [`SNETPC_QUEST_PROG_INVEN_TURNNUM`](../../../symbols/7e.md#sym-7e69be6c7c5d19c10ffa474ae6c87f898d978003)
- [L377–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L377-L383) `SNETPC_QUEST_PROG_INVEN_PICKUP () : sNID_ITEM(false)` → [`SNETPC_QUEST_PROG_INVEN_PICKUP`](../../../symbols/8a.md#sym-8a6c9f659d6025948c2f4b6395d977e99d472a6c)
- [L394–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L394-L400) `SNETPC_QUEST_PROG_INVEN_INSERT () : dwQID(0)` → [`SNETPC_QUEST_PROG_INVEN_INSERT`](../../../symbols/a5.md#sym-a5d7a00e501e14248daa59e567fb5ce34549b965)
- [L412–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L412-L421) `SNETPC_QUEST_PROG_INVEN_DELETE () : dwQID(0), wPosX(0), wPosY(0)` → [`SNETPC_QUEST_PROG_INVEN_DELETE`](../../../symbols/72.md#sym-72d0f6584abf22c0267366a964f08b5cd9275da2)
- [L430–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L430-L436) `SNETPC_QUEST_PROG_READ () : dwQID(0)` → [`SNETPC_QUEST_PROG_READ`](../../../symbols/8a.md#sym-8abd3c05f945f8b0f41e8c94bc66c6ed8de552a7)
- [L446–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L446-L453) `SNETPC_QUEST_PROG_TIME () : dwQID(0), fELAPS(0)` → [`SNETPC_QUEST_PROG_TIME`](../../../symbols/24.md#sym-24170065cf1a61f61dc19107311b17f2ff6ff446)
- [L462–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L462-L468) `SNETPC_QUEST_PROG_TIMEOVER () : dwQID(0)` → [`SNETPC_QUEST_PROG_TIMEOVER`](../../../symbols/32.md#sym-32b4f5950aeb1c6146e03f2de7b30447eb229ae9)
- [L477–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L477-L483) `SNETPC_QUEST_PROG_NONDIE () : dwQID(0)` → [`SNETPC_QUEST_PROG_NONDIE`](../../../symbols/69.md#sym-69b6f8b4b6b0cf8979606be0f4204540e36f089b)
- [L492–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L492-L498) `SNETPC_QUEST_PROG_LEAVEMAP () : dwQID(0)` → [`SNETPC_QUEST_PROG_LEAVEMAP`](../../../symbols/5d.md#sym-5d03276dd39fc8fba18a346c9a4c0569d79db881)
- [L507–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L507-L513) `SNETPC_QUEST_PROG_LEVEL () : dwQID(0)` → [`SNETPC_QUEST_PROG_LEVEL`](../../../symbols/72.md#sym-72e06cc6b34a57ed444af7cc9b09d480cbc9823d)
- [L523–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L523-L530) `SNETPC_QUEST_COMPLETE_FB () : dwQID(0), emFB(EMQUEST_COMPLETE_FB_FAIL)` → [`SNETPC_QUEST_COMPLETE_FB`](../../../symbols/db.md#sym-dbb6484e03e065d62e56f9582605903550e6a810)
- [L539–545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L539-L545) `SNETPC_REQ_QUEST_COMPLETE () : dwQID(0)` → [`SNETPC_REQ_QUEST_COMPLETE`](../../../symbols/33.md#sym-33ee63ee956dffb6add30fc2980317fadb0720ad)

### SNET_QUEST_PROG_GIVEUP — [L22–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L22-L28)

`SNET_QUEST_PROG_GIVEUP () : dwQUESTID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L25) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L25) **sizeof_expression** `sizeof(*this)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L26) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_GIVEUP`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L27) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L27) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PROG_DEL — [L37–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L37-L43)

`SNET_QUEST_PROG_DEL () : dwQUESTID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L40) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L40) **sizeof_expression** `sizeof(*this)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L41) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_DEL`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L42) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L42) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PROG_STREAM — [L55–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L55-L61)

`SNET_QUEST_PROG_STREAM () : dwLengthStream(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L58) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L58) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L58) **sizeof_expression** `sizeof(DWORD)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L58) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L59) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_STREAM`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L60) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L60) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SETSTREAM — [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L63-L74)

`bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L65) **binary_expression** `EMSIZE_MAX <= dwLength`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L65) **if_statement** `if ( EMSIZE_MAX <= dwLength )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L65) **return_statement** `return false;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L67) **assignment_expression** `dwLengthStream = dwLength`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L68) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L68) **call_expression** `memcpy ( arraySTREAM, pSTream, sizeof(BYTE)*dwLengthStream )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L68) **sizeof_expression** `sizeof(BYTE)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **sizeof_expression** `sizeof(BYTE)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **sizeof_expression** `sizeof(DWORD)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L70) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L71) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L71) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L73) **return_statement** `return true;`

### SNET_QUEST_END_DEL — [L82–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L82-L88)

`SNET_QUEST_END_DEL () : dwQUESTID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L85) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L85) **sizeof_expression** `sizeof(*this)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L86) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_END_DEL`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L87) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L87) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_END_STREAM — [L100–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L100-L106)

`SNET_QUEST_END_STREAM () : dwLengthStream(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L103) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L103) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L103) **sizeof_expression** `sizeof(DWORD)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L103) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L104) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_END_STREAM`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L105) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L105) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SETSTREAM — [L108–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L108-L119)

`bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L110) **binary_expression** `EMSIZE_MAX <= dwLength`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L110) **if_statement** `if ( EMSIZE_MAX <= dwLength )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L110) **return_statement** `return false;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L112) **assignment_expression** `dwLengthStream = dwLength`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L113) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L113) **call_expression** `memcpy ( arraySTREAM, pSTream, sizeof(BYTE)*dwLengthStream )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L113) **sizeof_expression** `sizeof(BYTE)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **sizeof_expression** `sizeof(BYTE)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **sizeof_expression** `sizeof(DWORD)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L115) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L116) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L116) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L118) **return_statement** `return true;`

### SNET_QUEST_PROG_STEP_STREAM — [L137–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L137-L148)

`SNET_QUEST_PROG_STEP_STREAM () : dwQID(0), dwQSTEP(0), dwFlag(0), dwLengthStream(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L143) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L143–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L143-L144) **binary_expression** `sizeof(NET_MSG_GENERIC) +sizeof(DWORD)`
- [L143–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L143-L144) **binary_expression** `sizeof(NET_MSG_GENERIC) +sizeof(DWORD)+sizeof(DWORD)`
- [L143–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L143-L144) **binary_expression** `sizeof(NET_MSG_GENERIC) +sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD)`
- [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L143-L145) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) +sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)`
- [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L143-L145) **binary_expression** `sizeof(NET_MSG_GENERIC) +sizeof(DWORD)+sizeof(DWORD)+sizeof(DWORD) +sizeof(DWORD)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L144) **sizeof_expression** `sizeof(DWORD)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L145) **sizeof_expression** `sizeof(DWORD)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L146) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_STEP_STREAM`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L147) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L147) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SETSTREAM — [L150–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L150-L163)

`bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L152) **binary_expression** `EMSIZE_MAX <= dwLength`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L152) **if_statement** `if ( EMSIZE_MAX <= dwLength )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L152) **return_statement** `return false;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L154) **assignment_expression** `dwLengthStream = dwLength`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L155) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L155) **call_expression** `memcpy ( arraySTREAM, pSTream, sizeof(BYTE)*dwLengthStream )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L155) **sizeof_expression** `sizeof(BYTE)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L157–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157-L158) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L157–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157-L158) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD)`
- [L157–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157-L158) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD)`
- [L157–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157-L159) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L157–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157-L159) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD)`
- [L157–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L157-L159) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L158) **sizeof_expression** `sizeof(DWORD)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L159) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L159) **sizeof_expression** `sizeof(BYTE)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L159) **sizeof_expression** `sizeof(DWORD)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L160) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L160) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L162) **return_statement** `return true;`

### SNET_QUEST_PROG_INVEN — [L179–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L179-L188)

`SNET_QUEST_PROG_INVEN () : dwQID(0), dwLengthStream(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L183) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L183–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L183-L184) **binary_expression** `sizeof(NET_MSG_GENERIC) +sizeof(DWORD)`
- [L183–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L183-L185) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) +sizeof(DWORD) +sizeof(DWORD)`
- [L183–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L183-L185) **binary_expression** `sizeof(NET_MSG_GENERIC) +sizeof(DWORD) +sizeof(DWORD)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L184) **sizeof_expression** `sizeof(DWORD)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L185) **sizeof_expression** `sizeof(DWORD)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L186) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_INVEN`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L187) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L187) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SETSTREAM — [L190–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L190-L203)

`bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L192) **binary_expression** `EMSIZE_MAX <= dwLength`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L192) **if_statement** `if ( EMSIZE_MAX <= dwLength )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L192) **return_statement** `return false;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L194) **assignment_expression** `dwLengthStream = dwLength`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L195) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L195) **call_expression** `memcpy ( arraySTREAM, pSTream, sizeof(BYTE)*dwLengthStream )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L195) **sizeof_expression** `sizeof(BYTE)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L197) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L197–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L197-L198) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD)`
- [L197–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L197-L199) **assignment_expression** `nmg.dwSize = sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L197–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L197-L199) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD)`
- [L197–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L197-L199) **binary_expression** `sizeof(NET_MSG_GENERIC) + sizeof(DWORD) + sizeof(DWORD) + sizeof(BYTE)*dwLengthStream`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L198) **sizeof_expression** `sizeof(DWORD)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L199) **binary_expression** `sizeof(BYTE)*dwLengthStream`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L199) **sizeof_expression** `sizeof(BYTE)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L199) **sizeof_expression** `sizeof(DWORD)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L200) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L200) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L202) **return_statement** `return true;`

### SNET_QUEST_STEP_NPC_TALK — [L215–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L215-L224)

`SNET_QUEST_STEP_NPC_TALK () : dwNpcID(0), dwTalkID(0), dwQUESTID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L221) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L221) **sizeof_expression** `sizeof(*this)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L222) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_NPCTALK`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L223) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L223) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_STEP_NPC_TALK_FB — [L234–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L234-L241)

`SNET_QUEST_STEP_NPC_TALK_FB () : dwQID(0), dwQSTEP(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L238) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L238) **sizeof_expression** `sizeof(*this)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L239) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_NPCTALK_FB`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L240) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L240) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PROG_MOBKILL — [L254–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L254-L263)

`SNET_QUEST_PROG_MOBKILL () : dwQID(0), dwQSTEP(0), bMOBKILL_ALL(0), dwMOBKILL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L260) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L260) **sizeof_expression** `sizeof(*this)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L261) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_MOBKILL`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L262) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L262) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PARTY_PROG_MOBKILL — [L274–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L274-L282)

`SNET_QUEST_PARTY_PROG_MOBKILL () : dwQID(0), dwQSTEP(0), bMOBKILL_ALL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L279) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L279) **sizeof_expression** `sizeof(*this)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L280) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PARTY_PROG_MOBKILL`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L281) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L281) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PROG_QITEM — [L294–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L294-L303)

`SNET_QUEST_PROG_QITEM () : dwQID(0), dwQSTEP(0), bQITEM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L300) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L300) **sizeof_expression** `sizeof(*this)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L301) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_QITEM`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L302) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L302) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PARTY_PROG_QITEM — [L315–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L315-L324)

`SNET_QUEST_PARTY_PROG_QITEM () : dwQID(0), dwQSTEP(0), bQITEM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L321) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L321) **sizeof_expression** `sizeof(*this)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L322) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PARTY_PROG_QITEM`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L323) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L323) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_QUEST_PROG_REACHZONE — [L336–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L336-L345)

`SNET_QUEST_PROG_REACHZONE () : dwQID(0), dwQSTEP(0), bREACHZONE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L342) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L342) **sizeof_expression** `sizeof(*this)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L343) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_REACHZONE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L344) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L344) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_INVEN_TURNNUM — [L359–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L359-L369)

`SNETPC_QUEST_PROG_INVEN_TURNNUM () : dwQID(0), wPosX(0), wPosY(0), wTurnNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L366) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L366) **sizeof_expression** `sizeof(*this)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L367) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_INVEN_TURN`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L368) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L368) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_INVEN_PICKUP — [L377–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L377-L383)

`SNETPC_QUEST_PROG_INVEN_PICKUP () : sNID_ITEM(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L380) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L380) **sizeof_expression** `sizeof(*this)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L381) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_INVEN_PICKUP`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L382) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L382) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_INVEN_INSERT — [L394–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L394-L400)

`SNETPC_QUEST_PROG_INVEN_INSERT () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L397) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L397) **sizeof_expression** `sizeof(*this)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L398) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_INVEN_INSERT`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L399) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L399) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_INVEN_DELETE — [L412–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L412-L421)

`SNETPC_QUEST_PROG_INVEN_DELETE () : dwQID(0), wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L418) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L418) **sizeof_expression** `sizeof(*this)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L419) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_INVEN_DELETE`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L420) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L420) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_READ — [L430–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L430-L436)

`SNETPC_QUEST_PROG_READ () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L433) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L433) **sizeof_expression** `sizeof(*this)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L434) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_READ`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L435) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L435) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_TIME — [L446–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L446-L453)

`SNETPC_QUEST_PROG_TIME () : dwQID(0), fELAPS(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L450) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L450) **sizeof_expression** `sizeof(*this)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L451) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_TIME`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L452) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L452) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_TIMEOVER — [L462–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L462-L468)

`SNETPC_QUEST_PROG_TIMEOVER () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L465) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L465) **sizeof_expression** `sizeof(*this)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L466) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_TIMEOVER`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L467) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L467) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_NONDIE — [L477–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L477-L483)

`SNETPC_QUEST_PROG_NONDIE () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L480) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L480) **sizeof_expression** `sizeof(*this)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L481) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_NONDIE`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L482) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L482) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_LEAVEMAP — [L492–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L492-L498)

`SNETPC_QUEST_PROG_LEAVEMAP () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L495) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L495) **sizeof_expression** `sizeof(*this)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L496) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_LEAVEMAP`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L497) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L497) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_PROG_LEVEL — [L507–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L507-L513)

`SNETPC_QUEST_PROG_LEVEL () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L510) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L510) **sizeof_expression** `sizeof(*this)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L511) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_PROG_LEVEL`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L512) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L512) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_QUEST_COMPLETE_FB — [L523–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L523-L530)

`SNETPC_QUEST_COMPLETE_FB () : dwQID(0), emFB(EMQUEST_COMPLETE_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L527) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L527) **sizeof_expression** `sizeof(*this)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L528) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_QUEST_COMPLETE_FB`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L529) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L529) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_QUEST_COMPLETE — [L539–545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L539-L545)

`SNETPC_REQ_QUEST_COMPLETE () : dwQID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L542) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L542) **sizeof_expression** `sizeof(*this)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L543) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_QUEST_COMPLETE`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L544) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L544) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Global, member initializer and inline expression evidence
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L48) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L48) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)-sizeof(DWORD)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L48) **sizeof_expression** `sizeof(DWORD)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L48) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L93) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L93) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)-sizeof(DWORD)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L93) **sizeof_expression** `sizeof(DWORD)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L93) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124-L125) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD)`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124-L125) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD)-sizeof(DWORD)`
- [L124–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124-L125) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD)-sizeof(DWORD)-sizeof(DWORD)`
- [L124–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L124-L126) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD)-sizeof(DWORD)-sizeof(DWORD) -sizeof(DWORD)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L125) **sizeof_expression** `sizeof(DWORD)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L126) **sizeof_expression** `sizeof(DWORD)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L168) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L168) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L168–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L168-L169) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD)`
- [L168–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L168-L170) **binary_expression** `NET_DATA_BUFSIZE-sizeof(NET_MSG_GENERIC) -sizeof(DWORD) -sizeof(DWORD)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L169) **sizeof_expression** `sizeof(DWORD)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L170) **sizeof_expression** `sizeof(DWORD)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L27), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L42), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L60), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L71), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L87), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L105), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L116), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L147), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L160), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L187), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L200), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L223), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L240), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L262), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L281), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L302), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L323), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L344), [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L368), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L382), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L399), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L420), [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L435), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L452), [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L467), [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L482), [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L497), [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L512), [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L529), [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L544)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L68), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L113), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L155), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L195)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L7) `EMQUEST_COMPLETE_FB_FAIL = 0,`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L8) `EMQUEST_COMPLETE_FB_OK = 1,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L9) `EMQUEST_COMPLETE_FB_NOINVEN = 2,`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L63) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L108) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L150) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlQuestMsg.h#L190) `bool SETSTREAM ( BYTE *pSTream, DWORD dwLength )`
