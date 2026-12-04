# RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h)

- Encoding: `utf-8-sig`; lines: 538
- Parsed function definitions: 31; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L4) `GLContrlPcMsgEnum.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlPcMsgEnum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsgEnum.h)

## Types, fields, declarations, enumerators and macros
- [L12–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L12-L27) **struct_specifier** `SNETPC_UPDATE_PK_SCORE`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L14) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L15) **field_declaration** `DWORD dwVal;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L16) **field_declaration** `char szName[CHAR_SZNAME];`
- [L30–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L30-L45) **struct_specifier** `SNETPC_UPDATE_PK_DEATH`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L32) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L33) **field_declaration** `DWORD dwVal;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L34) **field_declaration** `char szName[CHAR_SZNAME];`
- [L49–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L49-L60) **struct_specifier** `SNETPC_INVEN_SCALE_CHANGE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L51) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L52) **field_declaration** `float fScale;`
- [L63–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L63-L77) **struct_specifier** `SNETPC_INVEN_SCALE_CHANGE_FB`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L65) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L67) **field_declaration** `EMFB_CHANGE_SCALE emFB;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L68) **field_declaration** `float fScale;`
- [L80–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L80-L90) **struct_specifier** `SNETPC_INVENSCALE_CHANGE_BRD`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L82) **field_declaration** `float fScale;`
- [L93–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L93-L109) **struct_specifier** `SNETPC_INVEN_ITEMCOLOR_CHANGE`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L95) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L97) **field_declaration** `EMSLOT emSlot;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L98) **field_declaration** `WORD wColor1;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L99) **field_declaration** `WORD wColor2;`
- [L112–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L112-L129) **struct_specifier** `SNETPC_INVEN_ITEMCOLOR_CHANGE_FB`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L114) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L115) **field_declaration** `EMFB_ITEM_COLOR_CHANGE emFB;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L116) **field_declaration** `EMSLOT emSlot;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L117) **field_declaration** `WORD wColor1;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L118) **field_declaration** `WORD wColor2;`
- [L132–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L132-L146) **struct_specifier** `SNETPC_INVEN_ITEMCOLOR_CHANGE_BRD`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L134) **field_declaration** `EMSLOT emSlot;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L135) **field_declaration** `WORD wColor1;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L136) **field_declaration** `WORD wColor2;`
- [L149–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L149-L162) **struct_specifier** `SNETPC_INVEN_WRAP`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L151) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L152) **field_declaration** `WORD wPosX;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L153) **field_declaration** `WORD wPosY;`
- [L165–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L165-L176) **struct_specifier** `SNETPC_INVEN_WRAP_FB`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L167) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L168) **field_declaration** `EMFB_ITEM_WRAP emFB;`
- [L179–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L179-L192) **struct_specifier** `SNETPC_INVEN_UNWRAP`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L181) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L182) **field_declaration** `WORD wPosX;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L183) **field_declaration** `WORD wPosY;`
- [L195–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L195-L206) **struct_specifier** `SNETPC_INVEN_UNWRAP_FB`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L197) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L198) **field_declaration** `EMFB_ITEM_UNWRAP emFB;`
- [L209–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L209-L220) **struct_specifier** `SNETPC_INVEN_CHANGE_SCHOOL`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L211) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L212) **field_declaration** `WORD wSchool;`
- [L223–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L223-L234) **struct_specifier** `SNETPC_INVEN_CHANGE_SCHOOL_FB`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L225) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L226) **field_declaration** `EMFB_CHANGE_SCHOOL emFB;`
- [L237–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L237-L252) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L239) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L240) **field_declaration** `char szPin1[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L241) **field_declaration** `char szPin2[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L255–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L255-L269) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FB`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L257) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L258) **field_declaration** `EMFB_EQUIPMENT_LOCK_ENABLE emFB;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L259) **field_declaration** `BOOL bEquipmentLockEnable;`
- [L272–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L272-L290) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L274) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L275) **field_declaration** `EMFB_EQUIPMENT_LOCK_ENABLE emFB;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L276) **field_declaration** `char szName[CHAR_SZNAME+1];`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L277) **field_declaration** `char szPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L280) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L293–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L293-L306) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_INPUT`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L295) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L296) **field_declaration** `char szPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L309–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L309-L323) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FB`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L311) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L312) **field_declaration** `EMFB_EQUIPMENT_LOCK_INPUT emFB;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L313) **field_declaration** `BOOL bEquipmentLockStatus;`
- [L326–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L326-L344) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L328) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L329) **field_declaration** `EMFB_EQUIPMENT_LOCK_INPUT emFB;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L330) **field_declaration** `char szName[CHAR_SZNAME+1];`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L331) **field_declaration** `char szPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L334) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L347–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L347-L356) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L349) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L359–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L359-L376) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FB`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L361) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L362) **field_declaration** `EMFB_EQUIPMENT_LOCK_RECOVER emFB;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L363) **field_declaration** `char szName[CHAR_SZNAME+1];`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L364) **field_declaration** `char szPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L379–397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L379-L397) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L381) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L382) **field_declaration** `EMFB_EQUIPMENT_LOCK_RECOVER emFB;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L383) **field_declaration** `char szName[CHAR_SZNAME+1];`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L384) **field_declaration** `char szPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L387) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L400–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L400-L415) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L402) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L403) **field_declaration** `char szPin1[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L404) **field_declaration** `char szPin2[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L418–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L418-L430) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FB`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L420) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L421) **field_declaration** `EMFB_EQUIPMENT_LOCK_RECOVER_CHANGE emFB;`
- [L433–451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L433-L451) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L435) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L436) **field_declaration** `EMFB_EQUIPMENT_LOCK_RECOVER_CHANGE emFB;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L437) **field_declaration** `char szName[CHAR_SZNAME+1];`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L438) **field_declaration** `char szPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L441) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L454–464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L454-L464) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L456) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L467–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L467-L483) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FB`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L469) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L470) **field_declaration** `EMFB_EQUIPMENT_LOCK_RECOVER_DELETE emFB;`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L471) **field_declaration** `BOOL bEquipmentLockEnable;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L472) **field_declaration** `BOOL bEquipmentLockStatus;`
- [L486–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L486-L502) **struct_specifier** `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L488) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L489) **field_declaration** `EMFB_EQUIPMENT_LOCK_RECOVER_DELETE emFB;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L490) **field_declaration** `char szName[CHAR_SZNAME+1];`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L492) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L493) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L506–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L506-L518) **struct_specifier** `SNETPC_INVEN_TRANSFER_STATS`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L508) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L509) **field_declaration** `SINVEN_POS sInvenPosOLD;`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L510) **field_declaration** `SINVEN_POS sInvenPosNEW;`
- [L521–533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L521-L533) **struct_specifier** `SNETPC_INVEN_TRANSFER_STATS_FB`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L523) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L524) **field_declaration** `EMFB_ITEM_TRANSFER emFB;`

## Function list
- [L18–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L18-L26) `SNETPC_UPDATE_PK_SCORE () : dwVal(0)` → [`SNETPC_UPDATE_PK_SCORE`](../../../symbols/56.md#sym-56b0be4fc5e6aa92fc845fde00a327600c609f3f)
- [L36–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L36-L44) `SNETPC_UPDATE_PK_DEATH () : dwVal(0)` → [`SNETPC_UPDATE_PK_DEATH`](../../../symbols/61.md#sym-61161cf85ebc6ccf71c1e004123f0beb75cd7a07)
- [L54–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L54-L59) `SNETPC_INVEN_SCALE_CHANGE () : fScale(1.0f)` → [`SNETPC_INVEN_SCALE_CHANGE`](../../../symbols/58.md#sym-58c35c2a209e9b4867253a3f29c8640257f93d92)
- [L70–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L70-L76) `SNETPC_INVEN_SCALE_CHANGE_FB () : emFB(EMFB_CHANGE_SCALE_FAIL) , fScale(1.0f)` → [`SNETPC_INVEN_SCALE_CHANGE_FB`](../../../symbols/df.md#sym-dfb08440b0be9f1b489099913184e9b39d3caece)
- [L84–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L84-L89) `SNETPC_INVENSCALE_CHANGE_BRD () : fScale(1.0f)` → [`SNETPC_INVENSCALE_CHANGE_BRD`](../../../symbols/7e.md#sym-7ee75baad10d75d0414938f6e881ee5a415c3428)
- [L101–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L101-L108) `SNETPC_INVEN_ITEMCOLOR_CHANGE () : emSlot(SLOT_TSIZE) , wColor1(0) , wColor2(0)` → [`SNETPC_INVEN_ITEMCOLOR_CHANGE`](../../../symbols/f4.md#sym-f464281d151087f528a617c3f648e10fed677004)
- [L120–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L120-L128) `SNETPC_INVEN_ITEMCOLOR_CHANGE_FB () : emFB(EMFB_ITEM_COLOR_CHANGE_FAILED) , emSlot(SLOT_TSIZE) , wColor1(0) , wColor2(0)` → [`SNETPC_INVEN_ITEMCOLOR_CHANGE_FB`](../../../symbols/88.md#sym-88859de074c3fa153183fec6e4a4950e08612b0f)
- [L138–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L138-L145) `SNETPC_INVEN_ITEMCOLOR_CHANGE_BRD () : emSlot(SLOT_TSIZE) , wColor1(0) , wColor2(0)` → [`SNETPC_INVEN_ITEMCOLOR_CHANGE_BRD`](../../../symbols/47.md#sym-477d0fe824d57e2bdca4b424fa6028af2c4b4ed0)
- [L155–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L155-L161) `SNETPC_INVEN_WRAP () : wPosX(0) , wPosY(0)` → [`SNETPC_INVEN_WRAP`](../../../symbols/88.md#sym-88b7a7737229553a81f161ccccfa2eae60bd1faa)
- [L170–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L170-L175) `SNETPC_INVEN_WRAP_FB () : emFB(EMFB_ITEM_WRAP_FAILED)` → [`SNETPC_INVEN_WRAP_FB`](../../../symbols/8a.md#sym-8a428511a87979a7cfac98fd21219f7a5c01cd86)
- [L185–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L185-L191) `SNETPC_INVEN_UNWRAP () : wPosX(0) , wPosY(0)` → [`SNETPC_INVEN_UNWRAP`](../../../symbols/18.md#sym-1833947f45693ac6e547d35332b1ffa9b3ee041e)
- [L200–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L200-L205) `SNETPC_INVEN_UNWRAP_FB () : emFB(EMFB_ITEM_UNWRAP_FAILED)` → [`SNETPC_INVEN_UNWRAP_FB`](../../../symbols/e9.md#sym-e9664be4f7aa4e5b1f3303a1b10366f309b047f2)
- [L214–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L214-L219) `SNETPC_INVEN_CHANGE_SCHOOL () : wSchool(0)` → [`SNETPC_INVEN_CHANGE_SCHOOL`](../../../symbols/8c.md#sym-8ced415ad7a21fd11a6ce6dba7deb02b90002c07)
- [L228–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L228-L233) `SNETPC_INVEN_CHANGE_SCHOOL_FB () : emFB(EMFB_CHANGE_SCHOOL_FAILED)` → [`SNETPC_INVEN_CHANGE_SCHOOL_FB`](../../../symbols/51.md#sym-51b6e429fcc0849133d81d2779ed2d1396116422)
- [L243–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L243-L251) `SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE ()` → [`SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE`](../../../symbols/c7.md#sym-c755fe305211fbf9d4b1e70fc24d38971560b1d1)
- [L261–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L261-L268) `SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FB () : emFB(EMFB_EQUIPMENT_LOCK_ENABLE_FAILED) , bEquipmentLockEnable(FALSE)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FB`](../../../symbols/34.md#sym-34ba6d5f0c20d18dc9b540df286164c3aa567d99)
- [L282–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L282-L289) `SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_ENABLE_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB`](../../../symbols/05.md#sym-055ad4b237eade763a360c65e41efb3dd9cf71f1)
- [L298–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L298-L305) `SNETPC_INVEN_EQUIPMENT_LOCK_INPUT ()` → [`SNETPC_INVEN_EQUIPMENT_LOCK_INPUT`](../../../symbols/35.md#sym-35dd77fc8c0d1d2dc98609da248274173edcd130)
- [L315–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L315-L322) `SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FB () : emFB(EMFB_EQUIPMENT_LOCK_INPUT_FAILED) , bEquipmentLockStatus(FALSE)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FB`](../../../symbols/6b.md#sym-6befdd86f81c5b4da55a41adb112031636ad6bed)
- [L336–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L336-L343) `SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_INPUT_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB`](../../../symbols/39.md#sym-39d10d8613022dceaf04784e3f395ba467ad7055)
- [L350–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L350-L355) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER ()` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER`](../../../symbols/e1.md#sym-e1cef7adf6e0dd42a6310c050b0b90752efd36f8)
- [L366–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L366-L375) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FB`](../../../symbols/dc.md#sym-dcecc3eefce788a5669bb837ee0abbcdf9d85fe8)
- [L389–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L389-L396) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB`](../../../symbols/a6.md#sym-a6d4dfd22620dea6a1e157ddb249dd37d2e43f1a)
- [L406–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L406-L414) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE ()` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE`](../../../symbols/f3.md#sym-f395b9fbcbd7cd34c4db6d1ece9dfb64d28fa54b)
- [L423–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L423-L429) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_CHANGE_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FB`](../../../symbols/15.md#sym-15d9e573d485ddae81fe7070b8edb0d28d778528)
- [L443–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L443-L450) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_CHANGE_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB`](../../../symbols/be.md#sym-be470d2009d4500010d5a8709e70c81fcf091b61)
- [L458–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L458-L463) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE ()` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE`](../../../symbols/c3.md#sym-c3f6a588b71fe8807574cf86d33f95d185f9bf1a)
- [L474–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L474-L482) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_DELETE_FAILED) , bEquipmentLockEnable(FALSE) , bEquipmentLockStatus(FALSE)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FB`](../../../symbols/22.md#sym-22cb1443ae649c6e684f4480a34bfe407d44d6fb)
- [L495–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L495-L501) `SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_DELETE_FAILED)` → [`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB`](../../../symbols/93.md#sym-93cadeaae9b2d7ec0d4420e838e20957894a8f70)
- [L512–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L512-L517) `SNETPC_INVEN_TRANSFER_STATS ()` → [`SNETPC_INVEN_TRANSFER_STATS`](../../../symbols/b1.md#sym-b1fca0d24d517fa5a110ad3cc37c3892887e547d)
- [L526–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L526-L532) `SNETPC_INVEN_TRANSFER_STATS_FB () : emFB(EMFB_ITEM_TRANSFER_FAILED)` → [`SNETPC_INVEN_TRANSFER_STATS_FB`](../../../symbols/81.md#sym-81058efcc38cc15a70d6bdc70f98f6d3a21b3aee)

### SNETPC_UPDATE_PK_SCORE — [L18–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L18-L26)

`SNETPC_UPDATE_PK_SCORE () : dwVal(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L21) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L21) **call_expression** `memset (szName, 0, sizeof(char) * CHAR_SZNAME)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L21) **sizeof_expression** `sizeof(char)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L23) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L23) **sizeof_expression** `sizeof(*this)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L24) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_PK_SCORE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L25) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L25) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_UPDATE_PK_DEATH — [L36–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L36-L44)

`SNETPC_UPDATE_PK_DEATH () : dwVal(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L39) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L39) **call_expression** `memset (szName, 0, sizeof(char) * CHAR_SZNAME)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L39) **sizeof_expression** `sizeof(char)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L41) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L41) **sizeof_expression** `sizeof(*this)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L42) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_UPDATE_PK_DEATH`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L43) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L43) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_SCALE_CHANGE — [L54–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L54-L59)

`SNETPC_INVEN_SCALE_CHANGE () : fScale(1.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L57) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L57) **sizeof_expression** `sizeof(*this)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L58) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_SCALE_CHANGE`

### SNETPC_INVEN_SCALE_CHANGE_FB — [L70–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L70-L76)

`SNETPC_INVEN_SCALE_CHANGE_FB () : emFB(EMFB_CHANGE_SCALE_FAIL) , fScale(1.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L74) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L74) **sizeof_expression** `sizeof(*this)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L75) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_SCALE_CHANGE_FB`

### SNETPC_INVENSCALE_CHANGE_BRD — [L84–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L84-L89)

`SNETPC_INVENSCALE_CHANGE_BRD () : fScale(1.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L87) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L87) **sizeof_expression** `sizeof(*this)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L88) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_SCALE_CHANGE_BRD`

### SNETPC_INVEN_ITEMCOLOR_CHANGE — [L101–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L101-L108)

`SNETPC_INVEN_ITEMCOLOR_CHANGE () : emSlot(SLOT_TSIZE) , wColor1(0) , wColor2(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L106) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(*this)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L106) **cast_expression** `(DWORD) sizeof(*this)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L106) **sizeof_expression** `sizeof(*this)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L107) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEMCOLOR_CHANGE`

### SNETPC_INVEN_ITEMCOLOR_CHANGE_FB — [L120–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L120-L128)

`SNETPC_INVEN_ITEMCOLOR_CHANGE_FB () : emFB(EMFB_ITEM_COLOR_CHANGE_FAILED) , emSlot(SLOT_TSIZE) , wColor1(0) , wColor2(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L126) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L126) **sizeof_expression** `sizeof(*this)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L127) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEMCOLOR_CHANGE_FB`

### SNETPC_INVEN_ITEMCOLOR_CHANGE_BRD — [L138–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L138-L145)

`SNETPC_INVEN_ITEMCOLOR_CHANGE_BRD () : emSlot(SLOT_TSIZE) , wColor1(0) , wColor2(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L143) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L143) **sizeof_expression** `sizeof(*this)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L144) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEMCOLOR_CHANGE_BRD`

### SNETPC_INVEN_WRAP — [L155–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L155-L161)

`SNETPC_INVEN_WRAP () : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L159) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(*this)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L159) **cast_expression** `(DWORD) sizeof(*this)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L159) **sizeof_expression** `sizeof(*this)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L160) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_WRAP`

### SNETPC_INVEN_WRAP_FB — [L170–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L170-L175)

`SNETPC_INVEN_WRAP_FB () : emFB(EMFB_ITEM_WRAP_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L173) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L173) **sizeof_expression** `sizeof(*this)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L174) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_WRAP_FB`

### SNETPC_INVEN_UNWRAP — [L185–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L185-L191)

`SNETPC_INVEN_UNWRAP () : wPosX(0) , wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L189) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(*this)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L189) **cast_expression** `(DWORD) sizeof(*this)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L189) **sizeof_expression** `sizeof(*this)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L190) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_UNWRAP`

### SNETPC_INVEN_UNWRAP_FB — [L200–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L200-L205)

`SNETPC_INVEN_UNWRAP_FB () : emFB(EMFB_ITEM_UNWRAP_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L203) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L203) **sizeof_expression** `sizeof(*this)`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L204) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_UNWRAP_FB`

### SNETPC_INVEN_CHANGE_SCHOOL — [L214–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L214-L219)

`SNETPC_INVEN_CHANGE_SCHOOL () : wSchool(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L217) **assignment_expression** `nmg.dwSize = (DWORD) sizeof(*this)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L217) **cast_expression** `(DWORD) sizeof(*this)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L217) **sizeof_expression** `sizeof(*this)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L218) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_CHANGE_SCHOOL`

### SNETPC_INVEN_CHANGE_SCHOOL_FB — [L228–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L228-L233)

`SNETPC_INVEN_CHANGE_SCHOOL_FB () : emFB(EMFB_CHANGE_SCHOOL_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L231) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L231) **sizeof_expression** `sizeof(*this)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L232) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_CHANGE_SCHOOL_FB`

### SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE — [L243–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L243-L251)

`SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L245) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L245) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L245) **call_expression** `memset (szPin1, 0, sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L245) **sizeof_expression** `sizeof(char)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L246) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L246) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L246) **call_expression** `memset (szPin2, 0, sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L246) **sizeof_expression** `sizeof(char)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L248) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L248) **sizeof_expression** `sizeof(*this)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L249) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_ENABLE`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L250) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L250) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FB — [L261–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L261-L268)

`SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FB () : emFB(EMFB_EQUIPMENT_LOCK_ENABLE_FAILED) , bEquipmentLockEnable(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L265) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L265) **sizeof_expression** `sizeof(*this)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L266) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_ENABLE_FB`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L267) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L267) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB — [L282–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L282-L289)

`SNETPC_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_ENABLE_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L285) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L285) **sizeof_expression** `sizeof(*this)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L286) **binary_expression** `sizeof(char)*CHAR_SZNAME`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L286) **binary_expression** `sizeof(char)*CHAR_SZNAME+1`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L286) **call_expression** `memset ( szName, 0, sizeof(char)*CHAR_SZNAME+1 )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L286) **sizeof_expression** `sizeof(char)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L287) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L287) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L287) **call_expression** `memset ( szPin, 0, sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1 )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L287) **sizeof_expression** `sizeof(char)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L288) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_ENABLE_FROM_DB`

### SNETPC_INVEN_EQUIPMENT_LOCK_INPUT — [L298–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L298-L305)

`SNETPC_INVEN_EQUIPMENT_LOCK_INPUT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L300) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L300) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L300) **call_expression** `memset (szPin, 0, sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L300) **sizeof_expression** `sizeof(char)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L302) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L302) **sizeof_expression** `sizeof(*this)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L303) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_INPUT`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L304) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L304) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FB — [L315–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L315-L322)

`SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FB () : emFB(EMFB_EQUIPMENT_LOCK_INPUT_FAILED) , bEquipmentLockStatus(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L319) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L319) **sizeof_expression** `sizeof(*this)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L320) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_INPUT_FB`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L321) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L321) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB — [L336–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L336-L343)

`SNETPC_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_INPUT_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L339) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L339) **sizeof_expression** `sizeof(*this)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L340) **binary_expression** `sizeof(char)*CHAR_SZNAME`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L340) **binary_expression** `sizeof(char)*CHAR_SZNAME+1`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L340) **call_expression** `memset ( szName, 0, sizeof(char)*CHAR_SZNAME+1 )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L340) **sizeof_expression** `sizeof(char)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L341) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L341) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L341) **call_expression** `memset ( szPin, 0, sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1 )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L341) **sizeof_expression** `sizeof(char)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L342) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_INPUT_FROM_DB`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER — [L350–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L350-L355)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L352) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L352) **sizeof_expression** `sizeof(*this)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L353) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L354) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L354) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FB — [L366–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L366-L375)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L369) **binary_expression** `sizeof(char)*CHAR_SZNAME`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L369) **binary_expression** `sizeof(char)*CHAR_SZNAME+1`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L369) **call_expression** `memset ( szName, 0, sizeof(char)*CHAR_SZNAME+1 )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L369) **sizeof_expression** `sizeof(char)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L370) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L370) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L370) **call_expression** `memset ( szPin, 0, sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1 )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L370) **sizeof_expression** `sizeof(char)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L372) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L372) **sizeof_expression** `sizeof(*this)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L373) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_FB`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L374) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L374) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB — [L389–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L389-L396)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L392) **binary_expression** `sizeof(char)*CHAR_SZNAME`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L392) **binary_expression** `sizeof(char)*CHAR_SZNAME+1`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L392) **call_expression** `memset ( szName, 0, sizeof(char)*CHAR_SZNAME+1 )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L392) **sizeof_expression** `sizeof(char)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L393) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L393) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L393) **call_expression** `memset ( szPin, 0, sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1 )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L393) **sizeof_expression** `sizeof(char)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L394) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L394) **sizeof_expression** `sizeof(*this)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L395) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_FROM_DB`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE — [L406–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L406-L414)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L408) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L408) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L408) **call_expression** `memset (szPin1, 0, sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L408) **sizeof_expression** `sizeof(char)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L409) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L409) **binary_expression** `sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L409) **call_expression** `memset (szPin2, 0, sizeof(char) * CHAR_EQUIPMENT_LOCK_PASS_SIZE+1)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L409) **sizeof_expression** `sizeof(char)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L411) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L411) **sizeof_expression** `sizeof(*this)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L412) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L413) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L413) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FB — [L423–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L423-L429)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_CHANGE_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L426) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L426) **sizeof_expression** `sizeof(*this)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L427) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FB`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L428) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L428) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB — [L443–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L443-L450)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_CHANGE_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L446) **binary_expression** `sizeof(char)*CHAR_SZNAME`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L446) **binary_expression** `sizeof(char)*CHAR_SZNAME+1`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L446) **call_expression** `memset ( szName, 0, sizeof(char)*CHAR_SZNAME+1 )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L446) **sizeof_expression** `sizeof(char)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L447) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L447) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L447) **call_expression** `memset ( szPin, 0, sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1 )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L447) **sizeof_expression** `sizeof(char)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L448) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L448) **sizeof_expression** `sizeof(*this)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L449) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_CHANGE_FROM_DB`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE — [L458–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L458-L463)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L460) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L460) **sizeof_expression** `sizeof(*this)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L461) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L462) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L462) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FB — [L474–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L474-L482)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_DELETE_FAILED) , bEquipmentLockEnable(FALSE) , bEquipmentLockStatus(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L479) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L479) **sizeof_expression** `sizeof(*this)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L480) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FB`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L481) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L481) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB — [L495–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L495-L501)

`SNETPC_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB () : emFB(EMFB_EQUIPMENT_LOCK_RECOVER_DELETE_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L498) **binary_expression** `sizeof(char)*CHAR_SZNAME`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L498) **binary_expression** `sizeof(char)*CHAR_SZNAME+1`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L498) **call_expression** `memset ( szName, 0, sizeof(char)*CHAR_SZNAME+1 )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L498) **sizeof_expression** `sizeof(char)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L499) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L499) **sizeof_expression** `sizeof(*this)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L500) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_EQUIPMENT_LOCK_RECOVER_DELETE_FROM_DB`

### SNETPC_INVEN_TRANSFER_STATS — [L512–517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L512-L517)

`SNETPC_INVEN_TRANSFER_STATS ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L514) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L514) **sizeof_expression** `sizeof(*this)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L515) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEM_TRANSFER`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L516) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L516) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_INVEN_TRANSFER_STATS_FB — [L526–532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L526-L532)

`SNETPC_INVEN_TRANSFER_STATS_FB () : emFB(EMFB_ITEM_TRANSFER_FAILED)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L529) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L529) **sizeof_expression** `sizeof(*this)`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L530) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_INVEN_ITEM_TRANSFER_FB`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L531) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L531) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Global, member initializer and inline expression evidence
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L240) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L241) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L276) **binary_expression** `CHAR_SZNAME+1`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L277) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **sizeof_expression** `sizeof(DWORD)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L279) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L280) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L296) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L330) **binary_expression** `CHAR_SZNAME+1`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L331) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **sizeof_expression** `sizeof(DWORD)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L333) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L334) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L363) **binary_expression** `CHAR_SZNAME+1`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L364) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L383) **binary_expression** `CHAR_SZNAME+1`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L384) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **sizeof_expression** `sizeof(DWORD)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L386) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L387) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L403) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L404) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L437) **binary_expression** `CHAR_SZNAME+1`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L438) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1+CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **sizeof_expression** `sizeof(DWORD)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L440) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L441) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L490) **binary_expression** `CHAR_SZNAME+1`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L492) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L492) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L492) **binary_expression** `sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+CHAR_SZNAME+1`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L492) **sizeof_expression** `sizeof(DWORD)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L492) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L493) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L25), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L43), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L250), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L267), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L304), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L321), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L354), [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L374), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L413), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L428), [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L462), [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L481), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L516), [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L531)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L21), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L39), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L245), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L246), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L286), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L287), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L300), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L340), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L341), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L369), [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L370), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L392), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L393), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L408), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L409), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L446), [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L447), [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPcMsg2.h#L498)
