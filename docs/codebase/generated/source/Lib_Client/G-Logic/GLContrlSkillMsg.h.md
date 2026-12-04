# RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h)

- Encoding: `cp949`; lines: 447
- Parsed function definitions: 28; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L9–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L9-L21) **struct_specifier** `SNETPC_REQ_SKILLQUICK_SET`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L11) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L12) **field_declaration** `WORD wSLOT;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L13) **field_declaration** `SNATIVEID skill_id;`
- [L23–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L23-L34) **struct_specifier** `SNETPC_REQ_SKILLQUICK_RESET`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L25) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L26) **field_declaration** `WORD wSLOT;`
- [L36–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L36-L48) **struct_specifier** `SNETPC_REQ_SKILLQUICK_FB`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L38) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L39) **field_declaration** `WORD wSLOT;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L40) **field_declaration** `SNATIVEID skill_id;`
- [L50–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L50-L61) **struct_specifier** `SNETPC_REQ_SKILLQUICK_ACTIVE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L52) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L53) **field_declaration** `WORD wSLOT;`
- [L63–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L63-L76) **struct_specifier** `SNETPC_REQ_ACTIONQUICK_SET`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L65) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L66) **field_declaration** `WORD wSLOT;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L67) **field_declaration** `WORD wACT;`
- [L78–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L78-L89) **struct_specifier** `SNETPC_REQ_ACTIONQUICK_RESET`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L80) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L81) **field_declaration** `WORD wSLOT;`
- [L91–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L91-L104) **struct_specifier** `SNETPC_REQ_ACTIONQUICK_FB`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L93) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L95) **field_declaration** `WORD wSLOT;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L96) **field_declaration** `SACTION_SLOT sACT;`
- [L107–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L107-L116) **struct_specifier** `SNETPC_SKILL_CANCEL`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L109) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L119–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L119-L126) **struct_specifier** `SNETPC_SKILL_CANCEL_BRD`
- [L128–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L128-L139) **struct_specifier** `SNETPC_REQ_SKILLUP`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L130) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L131) **field_declaration** `SNATIVEID skill_id;`
- [L141–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L141-L153) **struct_specifier** `SNETPC_REQ_SKILLUP_FB`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L143) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L145) **field_declaration** `SCHARSKILL sSkill;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L146) **field_declaration** `EMSKILL_LEARNCHECK emCHECK;`
- [L155–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L155-L245) **struct_specifier** `SNETPC_REQ_SKILL`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L157) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L158) **field_declaration** `SNATIVEID skill_id;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L159) **field_declaration** `D3DXVECTOR3 vTARPOS;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L160) **field_declaration** `DWORD dwFlags;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L161) **field_declaration** `bool bDefenseSkill;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L162) **field_declaration** `bool bHover;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L163) **field_declaration** `float moveVelo;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L166) **field_declaration** `WORD wskill_level;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L167) **field_declaration** `WORD wtar_range;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L168) **field_declaration** `WORD wapply_range;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L169) **field_declaration** `WORD wapply_num;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L170) **field_declaration** `WORD wapply_angle;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L171) **field_declaration** `WORD wrange_rhand;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L172) **field_declaration** `WORD wrange_lhand;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L173) **field_declaration** `WORD wapply_tarnum;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L174) **field_declaration** `float fTarRange;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L175) **field_declaration** `float fAttackRange;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L176) **field_declaration** `float fApplyRange;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L177) **field_declaration** `float skVelo;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L178) **field_declaration** `float twVelo;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L179) **field_declaration** `float fWalkVelo;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L180) **field_declaration** `float fRunVelo;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L182) **field_declaration** `WORD wIMPACT_SIDE;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L183) **field_declaration** `WORD wIMPACT_TAR;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L184) **field_declaration** `WORD wIMPACT_REALM;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L186) **field_declaration** `WORD wTARGET_NUM;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L187) **field_declaration** `STARID sTARGET_IDS[EMTARGET_NET];`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L188) **field_declaration** `float tarLength[EMTARGET_NET];`
- [L247–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L247-L260) **struct_specifier** `SNETPC_REQ_SKILL_FB`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L249) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L250) **field_declaration** `EMSKILLCHECK emSKILL_FB;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L251) **field_declaration** `char szName[CHAR_SZNAME];`
- [L262–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L262-L273) **struct_specifier** `SNET_MSG_REQ_SKILL_REVIVEL_FAILED`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L264) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L265) **field_declaration** `char szName[CHAR_SZNAME];`
- [L275–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L275-L324) **struct_specifier** `SNETPC_REQ_SKILL_BRD`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L277) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L279) **field_declaration** `EMCROW emCrow;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L280) **field_declaration** `DWORD dwID;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L282) **field_declaration** `SNATIVEID skill_id;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L283) **field_declaration** `WORD wLEVEL;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L285) **field_declaration** `D3DXVECTOR3 vTARPOS;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L287) **field_declaration** `WORD wTARNUM;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L288) **field_declaration** `STARID sTARIDS[EMTARGET_NET];`
- [L326–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L326-L344) **struct_specifier** `SNETPC_SKILLFACT_BRD`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L328) **field_declaration** `STARID sACTOR;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L330) **field_declaration** `DWORD dwDamageFlag;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L331) **field_declaration** `int nVAR_HP;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L332) **field_declaration** `short nVAR_MP;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L333) **field_declaration** `short nVAR_SP;`
- [L346–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L346-L365) **struct_specifier** `SNETPC_SKILLHOLD_BRD`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L348) **field_declaration** `SNATIVEID skill_id;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L349) **field_declaration** `WORD wLEVEL;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L350) **field_declaration** `WORD wSELSLOT;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L352) **field_declaration** `WORD wCasterCrow;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L353) **field_declaration** `DWORD dwCasterID;`
- [L367–378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L367-L378) **struct_specifier** `SNETPC_SKILLHOLD_RS_BRD`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L369) **field_declaration** `bool bRESET[SKILLFACT_SIZE];`
- [L380–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L380-L391) **struct_specifier** `SNETPC_REQ_SKILLHOLDEX_BRD`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L382) **field_declaration** `WORD wSLOT;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L383) **field_declaration** `SSKILLFACT sSKILLEF;`
- [L393–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L393-L409) **struct_specifier** `SNETPC_STATEBLOW_BRD`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L395) **field_declaration** `EMSTATE_BLOW emBLOW;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L396) **field_declaration** `float fAGE;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L397) **field_declaration** `float fSTATE_VAR1;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L398) **field_declaration** `float fSTATE_VAR2;`
- [L411–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L411-L421) **struct_specifier** `SNETPC_CURESTATEBLOW_BRD`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L413) **field_declaration** `DWORD dwCUREFLAG;`
- [L423–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L423-L443) **struct_specifier** `SNETPC_SKILLCONSUME_FB`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L425) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L427) **field_declaration** `WORD wTurnNum;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L428) **field_declaration** `WORD wNowHP;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L429) **field_declaration** `WORD wNowMP;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L430) **field_declaration** `WORD wNowSP;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L431) **field_declaration** `WORD wNowCP;`

## Function list
- [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L15-L20) `SNETPC_REQ_SKILLQUICK_SET () : wSLOT(0)` → [`SNETPC_REQ_SKILLQUICK_SET`](../../../symbols/5f.md#sym-5f6a6f4ade49144d9cd7ca1c45874a16df90a68c)
- [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L28-L33) `SNETPC_REQ_SKILLQUICK_RESET () : wSLOT(0)` → [`SNETPC_REQ_SKILLQUICK_RESET`](../../../symbols/c4.md#sym-c4f1537457d8bd852619f2d4457cdc67f78996d1)
- [L42–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L42-L47) `SNETPC_REQ_SKILLQUICK_FB () : wSLOT(0)` → [`SNETPC_REQ_SKILLQUICK_FB`](../../../symbols/bb.md#sym-bba1a2ff23965aeb24750f238c639cd40f492dd8)
- [L55–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L55-L60) `SNETPC_REQ_SKILLQUICK_ACTIVE () : wSLOT(0)` → [`SNETPC_REQ_SKILLQUICK_ACTIVE`](../../../symbols/ef.md#sym-eff85b38a5e4ee6c939011f845a9c03686a0a571)
- [L69–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L69-L75) `SNETPC_REQ_ACTIONQUICK_SET () : wSLOT(0), wACT(EMACT_SLOT_DRUG)` → [`SNETPC_REQ_ACTIONQUICK_SET`](../../../symbols/8e.md#sym-8e7c9a8d3d0bfd002983211c1af950480661dff4)
- [L83–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L83-L88) `SNETPC_REQ_ACTIONQUICK_RESET () : wSLOT(0)` → [`SNETPC_REQ_ACTIONQUICK_RESET`](../../../symbols/11.md#sym-1152651dd6c32b88cc713de299dc97a482d0d9f5)
- [L98–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L98-L103) `SNETPC_REQ_ACTIONQUICK_FB () : wSLOT(0)` → [`SNETPC_REQ_ACTIONQUICK_FB`](../../../symbols/8d.md#sym-8d355b457b6172870b2194d78bd3aca4e5f8e55d)
- [L111–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L111-L115) `SNETPC_SKILL_CANCEL ()` → [`SNETPC_SKILL_CANCEL`](../../../symbols/08.md#sym-087082b661563d11221cffebf48162d793137503)
- [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L121-L125) `SNETPC_SKILL_CANCEL_BRD ()` → [`SNETPC_SKILL_CANCEL_BRD`](../../../symbols/7f.md#sym-7fc377858664d68d0acc882c85ff4a509cf72030)
- [L133–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L133-L138) `SNETPC_REQ_SKILLUP () : skill_id(NATIVEID_NULL())` → [`SNETPC_REQ_SKILLUP`](../../../symbols/9c.md#sym-9c0dafd9cd1030af3f639081651d7d7920c740a3)
- [L148–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L148-L152) `SNETPC_REQ_SKILLUP_FB ()` → [`SNETPC_REQ_SKILLUP_FB`](../../../symbols/86.md#sym-86cfe22c57e0663fa9c7af0eead6e7c3f34e9ab0)
- [L190–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L190-L221) `SNETPC_REQ_SKILL () : skill_id(NATIVEID_NULL()) , vTARPOS(0,0,0) , wTARGET_NUM(0) , dwFlags(NULL) , moveVelo(0.0f) , fTarRange(0.0f) , fAttackRange(0.0f) , fApplyRange(0.0f) , skVelo(0.0f) , twVelo(0.0f) , fWalkVelo(0.0f) , fRunVelo(0.0f) , bDefenseSkill(false) , bHover(false) /*skill validity check, Juver, 2017/11/26 */ , wskill_level(0) , wtar_range(0) , wapply_range(0) , wapply_num(0) , wapply_angle(0) , wrange_rhand(0) , wrange_lhand(0) , wapply_tarnum(0) , wIMPACT_SIDE(0) , wIMPACT_TAR(0) , wIMPACT_REALM(0)` → [`SNETPC_REQ_SKILL`](../../../symbols/98.md#sym-985f3d872b6873837378cedccf92bcd1f2676674)
- [L223–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L223-L226) `void CALCSIZE ()` → [`CALCSIZE`](../../../symbols/0f.md#sym-0f7b2bbcf20d40204f5dfc8b9a7ba4eaab0b75d2)
- [L228–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L228-L239) `BOOL ADDTARGET ( EMCROW emCrow, DWORD dwID )` → [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44)
- [L241–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L241-L244) `BOOL ADDTARGET ( const STARID &starget )` → [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44)
- [L253–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L253-L259) `SNETPC_REQ_SKILL_FB () : emSKILL_FB(EMSKILL_OK)` → [`SNETPC_REQ_SKILL_FB`](../../../symbols/36.md#sym-36fe3eefa7c02c58e37953a5b612e8dbde95a44d)
- [L267–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L267-L272) `SNET_MSG_REQ_SKILL_REVIVEL_FAILED ()` → [`SNET_MSG_REQ_SKILL_REVIVEL_FAILED`](../../../symbols/0d.md#sym-0d5ff5bdc5b3a009675f75f903d5b77ce25b5aa7)
- [L290–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L290-L301) `SNETPC_REQ_SKILL_BRD () : emCrow(CROW_PC), dwID(0), skill_id(NATIVEID_NULL()), wLEVEL(0), vTARPOS(0,0,0), wTARNUM(0)` → [`SNETPC_REQ_SKILL_BRD`](../../../symbols/65.md#sym-65ff3c0f5bfc97670d704ddf446e39067e992d53)
- [L303–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L303-L306) `void CALCSIZE ()` → [`CALCSIZE`](../../../symbols/0f.md#sym-0f7b2bbcf20d40204f5dfc8b9a7ba4eaab0b75d2)
- [L308–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L308-L319) `BOOL ADDTARGET ( EMCROW emCrow, DWORD dwID )` → [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44)
- [L320–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L320-L323) `BOOL ADDTARGET ( const STARID &starget )` → [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44)
- [L335–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L335-L343) `SNETPC_SKILLFACT_BRD () : dwDamageFlag( DAMAGE_TYPE_NONE ), nVAR_HP(0), nVAR_MP(0), nVAR_SP(0)` → [`SNETPC_SKILLFACT_BRD`](../../../symbols/57.md#sym-57912104cf230aa396d0e10d4f26eeafb1e27a87)
- [L355–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L355-L364) `SNETPC_SKILLHOLD_BRD () : skill_id(NATIVEID_NULL()), wLEVEL(0), wSELSLOT(0), wCasterCrow(0), dwCasterID(NATIVEID_NULL().dwID)` → [`SNETPC_SKILLHOLD_BRD`](../../../symbols/a3.md#sym-a310ec06e8bc52cf5fcd4d9b867a8a0503b11b09)
- [L371–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L371-L377) `SNETPC_SKILLHOLD_RS_BRD ()` → [`SNETPC_SKILLHOLD_RS_BRD`](../../../symbols/bb.md#sym-bb1a947525ea3a156a6f6f69422bb38bbfff9320)
- [L385–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L385-L390) `SNETPC_REQ_SKILLHOLDEX_BRD () : wSLOT(0)` → [`SNETPC_REQ_SKILLHOLDEX_BRD`](../../../symbols/fa.md#sym-faa3a60e5b04d3ab11ab4b50811ff2ba7b4016b0)
- [L400–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L400-L408) `SNETPC_STATEBLOW_BRD() : emBLOW(EMBLOW_NONE), fAGE(0), fSTATE_VAR1(0), fSTATE_VAR2(0)` → [`SNETPC_STATEBLOW_BRD`](../../../symbols/29.md#sym-29d8c8088fe0dc61e5997eb0595e1077d29c3040)
- [L415–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L415-L420) `SNETPC_CURESTATEBLOW_BRD () : dwCUREFLAG(NULL)` → [`SNETPC_CURESTATEBLOW_BRD`](../../../symbols/65.md#sym-650892c69f5121d704ef4bb9422e1b1c1ec78ea6)
- [L433–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L433-L442) `SNETPC_SKILLCONSUME_FB () : wTurnNum(0), wNowHP(0), wNowMP(0), wNowSP(0), wNowCP(0) /*combatpoint logic, Juver, 2017/05/28 */` → [`SNETPC_SKILLCONSUME_FB`](../../../symbols/38.md#sym-38a162611a28c2cae9a5eb8bd35a914316f8caee)

### SNETPC_REQ_SKILLQUICK_SET — [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L15-L20)

`SNETPC_REQ_SKILLQUICK_SET () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L18) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_SKILLQUICK_SET)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L18) **sizeof_expression** `sizeof(SNETPC_REQ_SKILLQUICK_SET)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L19) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILLQ_SET`

### SNETPC_REQ_SKILLQUICK_RESET — [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L28-L33)

`SNETPC_REQ_SKILLQUICK_RESET () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L31) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_SKILLQUICK_RESET)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L31) **sizeof_expression** `sizeof(SNETPC_REQ_SKILLQUICK_RESET)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L32) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILLQ_RESET`

### SNETPC_REQ_SKILLQUICK_FB — [L42–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L42-L47)

`SNETPC_REQ_SKILLQUICK_FB () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L45) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_SKILLQUICK_FB)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L45) **sizeof_expression** `sizeof(SNETPC_REQ_SKILLQUICK_FB)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L46) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILLQ_FB`

### SNETPC_REQ_SKILLQUICK_ACTIVE — [L55–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L55-L60)

`SNETPC_REQ_SKILLQUICK_ACTIVE () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L58) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L58) **sizeof_expression** `sizeof(*this)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L59) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILLQ_ACTIVE`

### SNETPC_REQ_ACTIONQUICK_SET — [L69–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L69-L75)

`SNETPC_REQ_ACTIONQUICK_SET () : wSLOT(0), wACT(EMACT_SLOT_DRUG)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L73) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L73) **sizeof_expression** `sizeof(*this)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L74) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_ACTIONQ_SET`

### SNETPC_REQ_ACTIONQUICK_RESET — [L83–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L83-L88)

`SNETPC_REQ_ACTIONQUICK_RESET () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L86) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L86) **sizeof_expression** `sizeof(*this)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L87) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_ACTIONQ_RESET`

### SNETPC_REQ_ACTIONQUICK_FB — [L98–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L98-L103)

`SNETPC_REQ_ACTIONQUICK_FB () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L101) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_ACTIONQUICK_FB)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L101) **sizeof_expression** `sizeof(SNETPC_REQ_ACTIONQUICK_FB)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L102) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_ACTIONQ_FB`

### SNETPC_SKILL_CANCEL — [L111–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L111-L115)

`SNETPC_SKILL_CANCEL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L113) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_SKILL_CANCEL)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L113) **sizeof_expression** `sizeof(SNETPC_SKILL_CANCEL)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L114) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILL_CANCEL`

### SNETPC_SKILL_CANCEL_BRD — [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L121-L125)

`SNETPC_SKILL_CANCEL_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L123) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_SKILL_CANCEL_BRD)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L123) **sizeof_expression** `sizeof(SNETPC_SKILL_CANCEL_BRD)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L124) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILL_CANCEL_BRD`

### SNETPC_REQ_SKILLUP — [L133–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L133-L138)

`SNETPC_REQ_SKILLUP () : skill_id(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L134) **call_expression** `NATIVEID_NULL()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L136) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L136) **sizeof_expression** `sizeof(*this)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L137) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILLUP`

### SNETPC_REQ_SKILLUP_FB — [L148–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L148-L152)

`SNETPC_REQ_SKILLUP_FB ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L150) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L150) **sizeof_expression** `sizeof(*this)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L151) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILLUP_FB`

### SNETPC_REQ_SKILL — [L190–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L190-L221)

`SNETPC_REQ_SKILL () : skill_id(NATIVEID_NULL()) , vTARPOS(0,0,0) , wTARGET_NUM(0) , dwFlags(NULL) , moveVelo(0.0f) , fTarRange(0.0f) , fAttackRange(0.0f) , fApplyRange(0.0f) , skVelo(0.0f) , twVelo(0.0f) , fWalkVelo(0.0f) , fRunVelo(0.0f) , bDefenseSkill(false) , bHover(false) /*skill validity check, Juver, 2017/11/26 */ , wskill_level(0) , wtar_range(0) , wapply_range(0) , wapply_num(0) , wapply_angle(0) , wrange_rhand(0) , wrange_lhand(0) , wapply_tarnum(0) , wIMPACT_SIDE(0) , wIMPACT_TAR(0) , wIMPACT_REALM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L191) **call_expression** `NATIVEID_NULL()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L219) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L219) **sizeof_expression** `sizeof(*this)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L220) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILL`

### CALCSIZE — [L223–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L223-L226)

`void CALCSIZE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L225) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(STARID) * ( EMTARGET_NET - wTARGET_NUM )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L225) **binary_expression** `EMTARGET_NET - wTARGET_NUM`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L225) **binary_expression** `sizeof(*this) - sizeof(STARID) * ( EMTARGET_NET - wTARGET_NUM )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L225) **binary_expression** `sizeof(STARID) * ( EMTARGET_NET - wTARGET_NUM )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L225) **sizeof_expression** `sizeof(*this)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L225) **sizeof_expression** `sizeof(STARID)`

### ADDTARGET — [L228–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L228-L239)

`BOOL ADDTARGET ( EMCROW emCrow, DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L230) **binary_expression** `wTARGET_NUM==EMTARGET_NET`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L230) **if_statement** `if ( wTARGET_NUM==EMTARGET_NET )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L230) **return_statement** `return FALSE;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L232) **assignment_expression** `sTARGET_IDS[wTARGET_NUM].wCrow = static_cast<EMCROW>(emCrow)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L232) **call_expression** `static_cast<EMCROW>(emCrow)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L233) **assignment_expression** `sTARGET_IDS[wTARGET_NUM].wID = static_cast<WORD>(dwID)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L233) **call_expression** `static_cast<WORD>(dwID)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L235) **update_expression** `wTARGET_NUM++`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L236) **call_expression** `CALCSIZE ()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L238) **return_statement** `return TRUE;`

### ADDTARGET — [L241–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L241-L244)

`BOOL ADDTARGET ( const STARID &starget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243) **call_expression** `ADDTARGET(starget.GETCROW(),starget.GETID())`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243) **call_expression** `starget.GETCROW()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243) **call_expression** `starget.GETID()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243) **return_statement** `return ADDTARGET(starget.GETCROW(),starget.GETID());`

### SNETPC_REQ_SKILL_FB — [L253–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L253-L259)

`SNETPC_REQ_SKILL_FB () : emSKILL_FB(EMSKILL_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L256) **call_expression** `ZeroMemory( szName, CHAR_SZNAME )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L257) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L257) **sizeof_expression** `sizeof(*this)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L258) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILL_FB`

### SNET_MSG_REQ_SKILL_REVIVEL_FAILED — [L267–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L267-L272)

`SNET_MSG_REQ_SKILL_REVIVEL_FAILED ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L269) **call_expression** `ZeroMemory( szName, CHAR_SZNAME )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L270) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L270) **sizeof_expression** `sizeof(*this)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L271) **assignment_expression** `nmg.nType = NET_MSG_REQ_SKILL_REVIVEL_FAILED`

### SNETPC_REQ_SKILL_BRD — [L290–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L290-L301)

`SNETPC_REQ_SKILL_BRD () : emCrow(CROW_PC), dwID(0), skill_id(NATIVEID_NULL()), wLEVEL(0), vTARPOS(0,0,0), wTARNUM(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L293) **call_expression** `NATIVEID_NULL()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L299) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L299) **sizeof_expression** `sizeof(*this)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L300) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_REQ_SKILL_BRD`

### CALCSIZE — [L303–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L303-L306)

`void CALCSIZE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L305) **assignment_expression** `nmg.dwSize = sizeof(*this) - sizeof(STARID) * ( EMTARGET_NET - wTARNUM )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L305) **binary_expression** `EMTARGET_NET - wTARNUM`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L305) **binary_expression** `sizeof(*this) - sizeof(STARID) * ( EMTARGET_NET - wTARNUM )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L305) **binary_expression** `sizeof(STARID) * ( EMTARGET_NET - wTARNUM )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L305) **sizeof_expression** `sizeof(*this)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L305) **sizeof_expression** `sizeof(STARID)`

### ADDTARGET — [L308–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L308-L319)

`BOOL ADDTARGET ( EMCROW emCrow, DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L310) **binary_expression** `wTARNUM==EMTARGET_NET`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L310) **if_statement** `if ( wTARNUM==EMTARGET_NET )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L310) **return_statement** `return FALSE;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L312) **assignment_expression** `sTARIDS[wTARNUM].wCrow = static_cast<EMCROW>(emCrow)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L312) **call_expression** `static_cast<EMCROW>(emCrow)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L313) **assignment_expression** `sTARIDS[wTARNUM].wID = static_cast<WORD>(dwID)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L313) **call_expression** `static_cast<WORD>(dwID)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L315) **update_expression** `wTARNUM++`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L316) **call_expression** `CALCSIZE ()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L318) **return_statement** `return TRUE;`

### ADDTARGET — [L320–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L320-L323)

`BOOL ADDTARGET ( const STARID &starget )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322) **call_expression** `ADDTARGET(starget.GETCROW(),starget.GETID())`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322) **call_expression** `starget.GETCROW()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322) **call_expression** `starget.GETID()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322) **return_statement** `return ADDTARGET(starget.GETCROW(),starget.GETID());`

### SNETPC_SKILLFACT_BRD — [L335–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L335-L343)

`SNETPC_SKILLFACT_BRD () : dwDamageFlag( DAMAGE_TYPE_NONE ), nVAR_HP(0), nVAR_MP(0), nVAR_SP(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L341) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L341) **sizeof_expression** `sizeof(*this)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L342) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILLFACT_BRD`

### SNETPC_SKILLHOLD_BRD — [L355–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L355-L364)

`SNETPC_SKILLHOLD_BRD () : skill_id(NATIVEID_NULL()), wLEVEL(0), wSELSLOT(0), wCasterCrow(0), dwCasterID(NATIVEID_NULL().dwID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L356) **call_expression** `NATIVEID_NULL()`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L360) **call_expression** `NATIVEID_NULL()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L362) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L362) **sizeof_expression** `sizeof(*this)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L363) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILLHOLD_BRD`

### SNETPC_SKILLHOLD_RS_BRD — [L371–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L371-L377)

`SNETPC_SKILLHOLD_RS_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L373) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L373) **sizeof_expression** `sizeof(*this)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L374) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILLHOLD_RS_BRD`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L376) **binary_expression** `sizeof(bool)*SKILLFACT_SIZE`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L376) **call_expression** `memset ( bRESET, 0, sizeof(bool)*SKILLFACT_SIZE )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L376) **sizeof_expression** `sizeof(bool)`

### SNETPC_REQ_SKILLHOLDEX_BRD — [L385–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L385-L390)

`SNETPC_REQ_SKILLHOLDEX_BRD () : wSLOT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L388) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L388) **sizeof_expression** `sizeof(*this)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L389) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILLHOLDEX_BRD`

### SNETPC_STATEBLOW_BRD — [L400–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L400-L408)

`SNETPC_STATEBLOW_BRD() : emBLOW(EMBLOW_NONE), fAGE(0), fSTATE_VAR1(0), fSTATE_VAR2(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L406) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L406) **sizeof_expression** `sizeof(*this)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L407) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_STATEBLOW_BRD`

### SNETPC_CURESTATEBLOW_BRD — [L415–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L415-L420)

`SNETPC_CURESTATEBLOW_BRD () : dwCUREFLAG(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L418) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L418) **sizeof_expression** `sizeof(*this)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L419) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CURESTATEBLOW_BRD`

### SNETPC_SKILLCONSUME_FB — [L433–442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L433-L442)

`SNETPC_SKILLCONSUME_FB () : wTurnNum(0), wNowHP(0), wNowMP(0), wNowSP(0), wNowCP(0) /*combatpoint logic, Juver, 2017/05/28 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L440) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L440) **sizeof_expression** `sizeof(*this)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L441) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SKILLCONSUME_FB`

## Call-name cross-reference candidates
- [`ADDTARGET`](../../../symbols/f3.md#sym-f3d17462ce4e5cf7daf1fca181a1cc6f4caf0b44): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322)
- [`CALCSIZE`](../../../symbols/0f.md#sym-0f7b2bbcf20d40204f5dfc8b9a7ba4eaab0b75d2): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L236), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L316)
- [`GETCROW`](../../../symbols/85.md#sym-85025ac0c6cf40f857c0b6226a5aef046746af4b): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322)
- [`GETID`](../../../symbols/ba.md#sym-baccdb5b6cb34e1ba7c309afaeddff1a4468329e): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L243), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L322)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L134), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L191), [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L293), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L356), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L360)
- [`ZeroMemory`](../../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L256), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L269)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L376)
- [`static_cast`](../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L232), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L233), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L312), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSkillMsg.h#L313)
