# RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h)

- Encoding: `cp949`; lines: 427
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)

## Types, fields, declarations, enumerators and macros
- [L5–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L5-L17) **enum_specifier** `EMUSE_SUMMON_FB`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L7) **enumerator** `EMUSE_SUMMON_FB_OK = 0`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L8) **enumerator** `EMUSE_SUMMON_FB_FAIL = 1`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L9) **enumerator** `EMUSE_SUMMON_FB_FAIL_INVALIDZONE = 2`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L10) **enumerator** `EMUSE_SUMMON_FB_FAIL_VEHICLE = 3`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L11) **enumerator** `EMUSE_SUMMON_FB_FAIL_CONFRONT = 4`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L12) **enumerator** `EMUSE_SUMMON_FB_FAIL_NODATA = 5`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L15) **enumerator** `EMUSE_SUMMON_FB_FAIL_MAX = 6`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L16) **enumerator** `EMUSE_SUMMON_FB_FAIL_MAX_SKILL = 7`
- [L19–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L19-L25) **enum_specifier** `EMSUMMON_REQ_SLOT_EX_HOLD_FB`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L21) **enumerator** `EMSUMMON_REQ_SLOT_EX_HOLD_FB_FAIL = 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L22) **enumerator** `EMSUMMON_REQ_SLOT_EX_HOLD_FB_OK = 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L23) **enumerator** `EMSUMMON_REQ_SLOT_EX_HOLD_FB_NOMATCH = 2`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L24) **enumerator** `EMSUMMON_REQ_SLOT_EX_HOLD_FB_INVALIDITEM = 3`
- [L48–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L48-L87) **struct_specifier** `SNETPC_REQ_USE_SUMMON_FB`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L50) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L52) **field_declaration** `SUMMON_TYPE emTYPE;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L53) **field_declaration** `DWORD dwGUID;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L54) **field_declaration** `SNATIVEID sSummonID;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L55) **field_declaration** `DWORD dwOwner;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L56) **field_declaration** `SNATIVEID sMapID;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L57) **field_declaration** `DWORD dwCellID;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L58) **field_declaration** `EMUSE_SUMMON_FB emFB;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L59) **field_declaration** `D3DXVECTOR3 vPos;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L60) **field_declaration** `D3DXVECTOR3 vDir;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L62) **field_declaration** `DWORD dwNowHP;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L63) **field_declaration** `WORD wNowMP;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L66) **field_declaration** `WORD wIndex;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L67) **field_declaration** `SUMMON_DATA_SKILL sSummon;`
- [L89–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L89-L102) **struct_specifier** `SNETPC_REQ_USE_SUMMON_DEL`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L91) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L93) **field_declaration** `DWORD dwGUID;`
- [L104–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L104-L123) **struct_specifier** `SNET_SUMMON_REQ_GOTO`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L106) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L108) **field_declaration** `DWORD dwGUID;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L109) **field_declaration** `D3DXVECTOR3 vCurPos;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L110) **field_declaration** `D3DXVECTOR3 vTarPos;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L111) **field_declaration** `DWORD dwFlag;`
- [L126–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L126-L135) **struct_specifier** `SNET_SUMMON_BROAD`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L128) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L129) **field_declaration** `DWORD dwGUID;`
- [L137–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L137-L156) **struct_specifier** `SNET_SUMMON_REQ_STOP`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L139) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L141) **field_declaration** `DWORD dwGUID;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L142) **field_declaration** `DWORD dwFlag;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L143) **field_declaration** `D3DXVECTOR3 vPos;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L144) **field_declaration** `bool bStopAttack;`
- [L158–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L158-L170) **struct_specifier** `SNET_SUMMON_CREATE_ANYSUMMON`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L160) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L162) **field_declaration** `SDROPSUMMON Data;`
- [L172–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L172-L184) **struct_specifier** `SNET_SUMMON_DROP_SUMMON`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L174) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L176) **field_declaration** `SDROPSUMMON Data;`
- [L187–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L187-L211) **struct_specifier** `SNET_SUMMON_ATTACK`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L189) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L190) **field_declaration** `DWORD dwGUID;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L191) **field_declaration** `STARGETID sTarID;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L192) **field_declaration** `DWORD dwAType;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L194) **field_declaration** `SNATIVEID sidSkill;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L195) **field_declaration** `WORD wSkillLevel;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L196) **field_declaration** `D3DXVECTOR3 vTARPOS;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L197) **field_declaration** `WORD wTARNUM;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L198) **field_declaration** `STARID sTARIDS[EMTARGET_NET];`
- [L213–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L213-L234) **struct_specifier** `SNET_SUMMON_ATTACK_BRD`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L215) **field_declaration** `STARGETID sTarID;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L216) **field_declaration** `DWORD dwAType;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L218) **field_declaration** `SNATIVEID sidSkill;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L219) **field_declaration** `WORD wSkillLevel;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L220) **field_declaration** `D3DXVECTOR3 vTARPOS;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L221) **field_declaration** `WORD wTARNUM;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L222) **field_declaration** `STARID sTARIDS[EMTARGET_NET];`
- [L237–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L237-L252) **struct_specifier** `SNET_SUMMON_GOTO_BRD`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L239) **field_declaration** `D3DXVECTOR3 vCurPos;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L240) **field_declaration** `D3DXVECTOR3 vTarPos;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L241) **field_declaration** `DWORD dwFlag;`
- [L254–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L254-L269) **struct_specifier** `SNET_SUMMON_STOP_BRD`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L256) **field_declaration** `D3DXVECTOR3 vPos;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L257) **field_declaration** `DWORD dwFlag;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L258) **field_declaration** `bool bStopAttack;`
- [L271–282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L271-L282) **struct_specifier** `SNET_SUMMON_REQ_UPDATE_MOVESTATE_BRD`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L273) **field_declaration** `DWORD dwFlag;`
- [L284–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L284-L298) **struct_specifier** `SNET_SUMMON_REQ_UPDATE_MOVESTATE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L286) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L287) **field_declaration** `DWORD dwGUID;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L288) **field_declaration** `DWORD dwFlag;`
- [L301–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L301-L316) **struct_specifier** `SNET_SUMMON_ATTACK_AVOID`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L303) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L305) **field_declaration** `EMCROW emTarCrow;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L306) **field_declaration** `DWORD dwTarID;`
- [L319–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L319-L338) **struct_specifier** `SNET_SUMMON_ATTACK_DAMAGE`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L321) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L323) **field_declaration** `EMCROW emTarCrow;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L324) **field_declaration** `DWORD dwTarID;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L325) **field_declaration** `int nDamage;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L326) **field_declaration** `DWORD dwDamageFlag;`
- [L342–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L342-L354) **struct_specifier** `SNET_SUMMON_END_REST`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L344) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L345) **field_declaration** `DWORD dwGUID;`
- [L357–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L357-L367) **struct_specifier** `SNET_SUMMON_END_REST_BRD`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L359) **field_declaration** `STARGETID sTarID;`
- [L370–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L370-L382) **struct_specifier** `SNET_SUMMON_END_LIFE`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L372) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L373) **field_declaration** `DWORD dwGUID;`
- [L385–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L385-L395) **struct_specifier** `SNET_SUMMON_END_LIFE_BRD`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L387) **field_declaration** `STARGETID sTarID;`
- [L398–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L398-L410) **struct_specifier** `SNET_SUMMON_RESET_TARGET`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L400) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L401) **field_declaration** `DWORD dwGUID;`
- [L413–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L413-L423) **struct_specifier** `SNET_SUMMON_RESET_TARGET_BRD`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L415) **field_declaration** `STARGETID sTarID;`

## Function list
- [L69–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L69-L86) `SNETPC_REQ_USE_SUMMON_FB () : emTYPE(SUMMON_TYPE_NONE) , dwGUID(UINT_MAX) , sSummonID(NATIVEID_NULL()) , dwOwner(0) , sMapID(NATIVEID_NULL()) , dwCellID(0) , vPos(0,0,0) , vDir(0,0,0) , emFB(EMUSE_SUMMON_FB_FAIL) , dwNowHP(0) , wNowMP(0) , wIndex(0) /*skill summon, Juver, 2017/10/09 */` → [`SNETPC_REQ_USE_SUMMON_FB`](../../../symbols/85.md#sym-8561725ba286025c0326bd7724ad1c616f4ee97a)
- [L95–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L95-L101) `SNETPC_REQ_USE_SUMMON_DEL () : dwGUID(UINT_MAX)` → [`SNETPC_REQ_USE_SUMMON_DEL`](../../../symbols/de.md#sym-defca7d6afcf482ec35c88b0cff7eb01989cf6c4)
- [L113–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L113-L122) `SNET_SUMMON_REQ_GOTO () : dwGUID(UINT_MAX), vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(0)` → [`SNET_SUMMON_REQ_GOTO`](../../../symbols/ce.md#sym-ce482b8c32c65ec6b615b9cbeae0381792fb6728)
- [L131–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L131-L134) `SNET_SUMMON_BROAD () : dwGUID(UINT_MAX)` → [`SNET_SUMMON_BROAD`](../../../symbols/a1.md#sym-a136e9b9273dcb0fb3515ac042c07f130c0e5c0b)
- [L146–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L146-L155) `SNET_SUMMON_REQ_STOP () : dwGUID(UINT_MAX), dwFlag(0), vPos(0,0,0), bStopAttack(false)` → [`SNET_SUMMON_REQ_STOP`](../../../symbols/05.md#sym-056bd89e4ac82b8eafaeb0c792ac947ab0062c8a)
- [L164–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L164-L169) `SNET_SUMMON_CREATE_ANYSUMMON ()` → [`SNET_SUMMON_CREATE_ANYSUMMON`](../../../symbols/90.md#sym-90d653ac50e7b12c6dd0c3ca553f3b4dd24e7885)
- [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L178-L183) `SNET_SUMMON_DROP_SUMMON ()` → [`SNET_SUMMON_DROP_SUMMON`](../../../symbols/f0.md#sym-f05fce33b843cf347712f7d17f4b46df57c6c979)
- [L200–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L200-L210) `SNET_SUMMON_ATTACK () : dwGUID(UINT_MAX), dwAType(0), sidSkill(NATIVEID_NULL()), wSkillLevel(0), vTARPOS(0,0,0)` → [`SNET_SUMMON_ATTACK`](../../../symbols/b3.md#sym-b3a1540189c3f29fcb2d7a813744053c7bc1e6b6)
- [L224–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L224-L233) `SNET_SUMMON_ATTACK_BRD () : dwAType(0), sidSkill(NATIVEID_NULL()), wSkillLevel(0), vTARPOS(0,0,0)` → [`SNET_SUMMON_ATTACK_BRD`](../../../symbols/ad.md#sym-adf9439a52be00749f8d282727ae77f0dae081cd)
- [L243–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L243-L251) `SNET_SUMMON_GOTO_BRD () : vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(false)` → [`SNET_SUMMON_GOTO_BRD`](../../../symbols/69.md#sym-69d82ef883f93defb7e45cd8e0f1ff8da7cc13fc)
- [L260–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L260-L268) `SNET_SUMMON_STOP_BRD () : dwFlag(0), vPos(0,0,0), bStopAttack(false)` → [`SNET_SUMMON_STOP_BRD`](../../../symbols/9f.md#sym-9fcb8ef60a87434bab508524db7377eb4f9978d8)
- [L275–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L275-L281) `SNET_SUMMON_REQ_UPDATE_MOVESTATE_BRD () : dwFlag(0)` → [`SNET_SUMMON_REQ_UPDATE_MOVESTATE_BRD`](../../../symbols/80.md#sym-800dc80a8b71e245714b6d1b9d49e1308247e5eb)
- [L290–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L290-L297) `SNET_SUMMON_REQ_UPDATE_MOVESTATE () : dwGUID(UINT_MAX) , dwFlag(0)` → [`SNET_SUMMON_REQ_UPDATE_MOVESTATE`](../../../symbols/cc.md#sym-cc08f10dbffb53551575bd8e6979b3f923472b75)
- [L308–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L308-L315) `SNET_SUMMON_ATTACK_AVOID () : emTarCrow(CROW_MOB), dwTarID(0)` → [`SNET_SUMMON_ATTACK_AVOID`](../../../symbols/69.md#sym-69dba67feaf7f0bb39e0e39d690158e7173e4720)
- [L328–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L328-L337) `SNET_SUMMON_ATTACK_DAMAGE () : emTarCrow(CROW_MOB), dwTarID(0), nDamage(0), dwDamageFlag( DAMAGE_TYPE_NONE )` → [`SNET_SUMMON_ATTACK_DAMAGE`](../../../symbols/08.md#sym-08c4cb0b8b7c2849a48f2ba87e3d52b3281aad48)
- [L347–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L347-L353) `SNET_SUMMON_END_REST () : dwGUID(UINT_MAX)` → [`SNET_SUMMON_END_REST`](../../../symbols/14.md#sym-14473c912ba80b94b51c77477ec76cdf438e4a1a)
- [L361–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L361-L366) `SNET_SUMMON_END_REST_BRD ()` → [`SNET_SUMMON_END_REST_BRD`](../../../symbols/7e.md#sym-7e4ab1948b67cfa69c427d40c61118cd1c7183e5)
- [L375–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L375-L381) `SNET_SUMMON_END_LIFE () : dwGUID(UINT_MAX)` → [`SNET_SUMMON_END_LIFE`](../../../symbols/f0.md#sym-f027e3b1ba76e35b11771b34d2d0eea37cd07666)
- [L389–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L389-L394) `SNET_SUMMON_END_LIFE_BRD ()` → [`SNET_SUMMON_END_LIFE_BRD`](../../../symbols/cb.md#sym-cba57f3a83890ef2a550e311591f99a577e49913)
- [L403–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L403-L409) `SNET_SUMMON_RESET_TARGET () : dwGUID(UINT_MAX)` → [`SNET_SUMMON_RESET_TARGET`](../../../symbols/88.md#sym-888950d0ffd490db67f4d36dcee0f53638579cca)
- [L417–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L417-L422) `SNET_SUMMON_RESET_TARGET_BRD ()` → [`SNET_SUMMON_RESET_TARGET_BRD`](../../../symbols/15.md#sym-156ea00b17f7f41adc609622168f1f4f53846e3a)

### SNETPC_REQ_USE_SUMMON_FB — [L69–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L69-L86)

`SNETPC_REQ_USE_SUMMON_FB () : emTYPE(SUMMON_TYPE_NONE) , dwGUID(UINT_MAX) , sSummonID(NATIVEID_NULL()) , dwOwner(0) , sMapID(NATIVEID_NULL()) , dwCellID(0) , vPos(0,0,0) , vDir(0,0,0) , emFB(EMUSE_SUMMON_FB_FAIL) , dwNowHP(0) , wNowMP(0) , wIndex(0) /*skill summon, Juver, 2017/10/09 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L72) **call_expression** `NATIVEID_NULL()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L74) **call_expression** `NATIVEID_NULL()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L83) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L83) **sizeof_expression** `sizeof(*this)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L84) **assignment_expression** `nmg.nType = NET_MSG_REQ_USE_SUMMON_FB`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L85) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L85) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_USE_SUMMON_DEL — [L95–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L95-L101)

`SNETPC_REQ_USE_SUMMON_DEL () : dwGUID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L98) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L98) **sizeof_expression** `sizeof(*this)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L99) **assignment_expression** `nmg.nType = NET_MSG_REQ_USE_SUMMON_DEL`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L100) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L100) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_REQ_GOTO — [L113–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L113-L122)

`SNET_SUMMON_REQ_GOTO () : dwGUID(UINT_MAX), vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L119) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L119) **sizeof_expression** `sizeof(*this)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L120) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_REQ_GOTO`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L121) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L121) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_BROAD — [L131–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L131-L134)

`SNET_SUMMON_BROAD () : dwGUID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SNET_SUMMON_REQ_STOP — [L146–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L146-L155)

`SNET_SUMMON_REQ_STOP () : dwGUID(UINT_MAX), dwFlag(0), vPos(0,0,0), bStopAttack(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L152) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L152) **sizeof_expression** `sizeof(*this)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L153) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_REQ_STOP`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L154) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L154) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_CREATE_ANYSUMMON — [L164–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L164-L169)

`SNET_SUMMON_CREATE_ANYSUMMON ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L166) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L166) **sizeof_expression** `sizeof(*this)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L167) **assignment_expression** `nmg.nType = NET_MSG_CREATE_ANYSUMMON`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L168) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L168) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_DROP_SUMMON — [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L178-L183)

`SNET_SUMMON_DROP_SUMMON ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L180) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L180) **sizeof_expression** `sizeof(*this)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L181) **assignment_expression** `nmg.nType = NET_MSG_DROP_ANYSUMMON`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L182) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L182) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_ATTACK — [L200–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L200-L210)

`SNET_SUMMON_ATTACK () : dwGUID(UINT_MAX), dwAType(0), sidSkill(NATIVEID_NULL()), wSkillLevel(0), vTARPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L203) **call_expression** `NATIVEID_NULL()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L207) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L207) **sizeof_expression** `sizeof(*this)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L208) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_ATTACK`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L209) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L209) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_ATTACK_BRD — [L224–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L224-L233)

`SNET_SUMMON_ATTACK_BRD () : dwAType(0), sidSkill(NATIVEID_NULL()), wSkillLevel(0), vTARPOS(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L226) **call_expression** `NATIVEID_NULL()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L230) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L230) **sizeof_expression** `sizeof(*this)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L231) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_ATTACK_BRD`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L232) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L232) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_GOTO_BRD — [L243–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L243-L251)

`SNET_SUMMON_GOTO_BRD () : vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L248) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L248) **sizeof_expression** `sizeof(*this)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L249) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_GOTO_BRD`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L250) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L250) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_STOP_BRD — [L260–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L260-L268)

`SNET_SUMMON_STOP_BRD () : dwFlag(0), vPos(0,0,0), bStopAttack(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L265) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L265) **sizeof_expression** `sizeof(*this)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L266) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_REQ_STOP_BRD`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L267) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L267) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_REQ_UPDATE_MOVESTATE_BRD — [L275–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L275-L281)

`SNET_SUMMON_REQ_UPDATE_MOVESTATE_BRD () : dwFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L278) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L278) **sizeof_expression** `sizeof(*this)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L279) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_REQ_UPDATE_MOVE_STATE_BRD`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L280) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L280) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_REQ_UPDATE_MOVESTATE — [L290–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L290-L297)

`SNET_SUMMON_REQ_UPDATE_MOVESTATE () : dwGUID(UINT_MAX) , dwFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L294) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L294) **sizeof_expression** `sizeof(*this)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L295) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_REQ_UPDATE_MOVE_STATE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L296) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L296) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_ATTACK_AVOID — [L308–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L308-L315)

`SNET_SUMMON_ATTACK_AVOID () : emTarCrow(CROW_MOB), dwTarID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L312) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L312) **sizeof_expression** `sizeof(*this)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L313) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SUMMON_ATTACK_AVOID`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L314) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L314) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_ATTACK_DAMAGE — [L328–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L328-L337)

`SNET_SUMMON_ATTACK_DAMAGE () : emTarCrow(CROW_MOB), dwTarID(0), nDamage(0), dwDamageFlag( DAMAGE_TYPE_NONE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L334) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L334) **sizeof_expression** `sizeof(*this)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L335) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_SUMMON_ATTACK_DAMAGE`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L336) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L336) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_END_REST — [L347–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L347-L353)

`SNET_SUMMON_END_REST () : dwGUID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L350) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L350) **sizeof_expression** `sizeof(*this)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L351) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_END_REST`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L352) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L352) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_END_REST_BRD — [L361–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L361-L366)

`SNET_SUMMON_END_REST_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L363) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L363) **sizeof_expression** `sizeof(*this)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L364) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_END_REST_BRD`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L365) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L365) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_END_LIFE — [L375–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L375-L381)

`SNET_SUMMON_END_LIFE () : dwGUID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L378) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L378) **sizeof_expression** `sizeof(*this)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L379) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_END_LIFE`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L380) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L380) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_END_LIFE_BRD — [L389–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L389-L394)

`SNET_SUMMON_END_LIFE_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L391) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L391) **sizeof_expression** `sizeof(*this)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L392) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_END_LIFE_BRD`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L393) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L393) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_RESET_TARGET — [L403–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L403-L409)

`SNET_SUMMON_RESET_TARGET () : dwGUID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L406) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L406) **sizeof_expression** `sizeof(*this)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L407) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_RESET_TARGET`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L408) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L408) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNET_SUMMON_RESET_TARGET_BRD — [L417–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L417-L422)

`SNET_SUMMON_RESET_TARGET_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L419) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L419) **sizeof_expression** `sizeof(*this)`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L420) **assignment_expression** `nmg.nType = NET_MSG_SUMMON_RESET_TARGET_BRD`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L421) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L421) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L85), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L100), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L121), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L154), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L168), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L182), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L209), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L232), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L250), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L267), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L280), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L296), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L314), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L336), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L352), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L365), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L380), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L393), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L408), [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L421)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L72), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L74), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L203), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L226)

## Lexical fallback (review macro or parser coverage)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L7) `EMUSE_SUMMON_FB_OK = 0,`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L8) `EMUSE_SUMMON_FB_FAIL = 1,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L9) `EMUSE_SUMMON_FB_FAIL_INVALIDZONE = 2,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L10) `EMUSE_SUMMON_FB_FAIL_VEHICLE = 3,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L11) `EMUSE_SUMMON_FB_FAIL_CONFRONT = 4,`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L12) `EMUSE_SUMMON_FB_FAIL_NODATA = 5,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L15) `EMUSE_SUMMON_FB_FAIL_MAX = 6,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L16) `EMUSE_SUMMON_FB_FAIL_MAX_SKILL = 7,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L21) `EMSUMMON_REQ_SLOT_EX_HOLD_FB_FAIL = 0,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L22) `EMSUMMON_REQ_SLOT_EX_HOLD_FB_OK = 1,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L23) `EMSUMMON_REQ_SLOT_EX_HOLD_FB_NOMATCH = 2,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlSummonMsg.h#L24) `EMSUMMON_REQ_SLOT_EX_HOLD_FB_INVALIDITEM = 3,`
