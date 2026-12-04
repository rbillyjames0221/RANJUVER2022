# RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h

Source: [RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h)

- Encoding: `utf-8-sig`; lines: 131
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L4) `GLActivityData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLActivityData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivityData.h)

## Types, fields, declarations, enumerators and macros
- [L6–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L6-L11) **enum_specifier** `EMFB_CHAR_TITLE`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L8) **enumerator** `EMFB_CHAR_TITLE_FAIL = 0`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L9) **enumerator** `EMFB_CHAR_TITLE_SAME = 1`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L10) **enumerator** `EMFB_CHAR_TITLE_DONE = 2`
- [L17–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L17-L24) **struct_specifier** `SNETPC_ACTIVITY_COMPLETE_BRD`
- [L26–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L26-L36) **struct_specifier** `SNETPC_ACTIVITY_UPDATE`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L28) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L29) **field_declaration** `SACTIVITY_CHAR_DATA sData;`
- [L38–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L38-L48) **struct_specifier** `SNETPC_ACTIVITY_COMPLETE`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L40) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L41) **field_declaration** `SACTIVITY_CHAR_DATA sData;`
- [L51–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L51-L66) **struct_specifier** `SNETPC_ACTIVITY_NOTIFY_AGENT`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L53) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L54) **field_declaration** `char szCharacterName[CHAR_SZNAME];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L55) **field_declaration** `char szActivityTitle[ACTIVITY_TITLE_MSG_SIZE];`
- [L68–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L68-L83) **struct_specifier** `SNETPC_ACTIVITY_NOTIFY_CLIENT`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L70) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L71) **field_declaration** `char szCharacterName[CHAR_SZNAME];`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L72) **field_declaration** `char szActivityTitle[ACTIVITY_TITLE_MSG_SIZE];`
- [L85–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L85-L98) **struct_specifier** `SNETPC_REQ_CHARACTER_BADGE_CHANGE`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L87) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L89) **field_declaration** `DWORD dwBadgeID;`
- [L100–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L100-L114) **struct_specifier** `SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L102) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L103) **field_declaration** `EMFB_CHAR_TITLE emFB;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L104) **field_declaration** `char szBadge[CHAR_SZNAME];`
- [L116–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L116-L127) **struct_specifier** `SNETPC_REQ_CHARACTER_BADGE_CHANGE_BRD`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L118) **field_declaration** `char szBadge[CHAR_SZNAME];`

## Function list
- [L19–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L19-L23) `SNETPC_ACTIVITY_COMPLETE_BRD ()` → [`SNETPC_ACTIVITY_COMPLETE_BRD`](../../../symbols/1e.md#sym-1ef7ddd0c0de136fb7284e74020e0f88ca29af33)
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L31-L35) `SNETPC_ACTIVITY_UPDATE ()` → [`SNETPC_ACTIVITY_UPDATE`](../../../symbols/36.md#sym-362f10f0820c75a4b70fd7083ebcf021b7384811)
- [L43–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L43-L47) `SNETPC_ACTIVITY_COMPLETE ()` → [`SNETPC_ACTIVITY_COMPLETE`](../../../symbols/24.md#sym-2461d9ab3ae8e6d70b597a0bf19c984e881cbc3f)
- [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L57-L65) `SNETPC_ACTIVITY_NOTIFY_AGENT ()` → [`SNETPC_ACTIVITY_NOTIFY_AGENT`](../../../symbols/08.md#sym-08643a4214ead738c2c47328baf3d32625566cf2)
- [L74–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L74-L82) `SNETPC_ACTIVITY_NOTIFY_CLIENT ()` → [`SNETPC_ACTIVITY_NOTIFY_CLIENT`](../../../symbols/b1.md#sym-b1cace71c383e8abf8d1268f58b68178b735bfc2)
- [L91–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L91-L97) `SNETPC_REQ_CHARACTER_BADGE_CHANGE () : dwBadgeID(UINT_MAX)` → [`SNETPC_REQ_CHARACTER_BADGE_CHANGE`](../../../symbols/6f.md#sym-6f374010944c01d5965defc65c17dbf06d607258)
- [L106–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L106-L113) `SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB() : emFB(EMFB_CHAR_TITLE_FAIL)` → [`SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB`](../../../symbols/52.md#sym-528bd75127600ffc6d4cedf149a9b7236f08d754)
- [L120–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L120-L126) `SNETPC_REQ_CHARACTER_BADGE_CHANGE_BRD ()` → [`SNETPC_REQ_CHARACTER_BADGE_CHANGE_BRD`](../../../symbols/1b.md#sym-1b7d7cbe836a8b766805d6102884560d60d4e006)

### SNETPC_ACTIVITY_COMPLETE_BRD — [L19–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L19-L23)

`SNETPC_ACTIVITY_COMPLETE_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L21) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L21) **sizeof_expression** `sizeof(*this)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L22) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTIVITY_COMPLETE_BRD`

### SNETPC_ACTIVITY_UPDATE — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L31-L35)

`SNETPC_ACTIVITY_UPDATE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L33) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L33) **sizeof_expression** `sizeof(*this)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L34) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTIVITY_UPDATE`

### SNETPC_ACTIVITY_COMPLETE — [L43–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L43-L47)

`SNETPC_ACTIVITY_COMPLETE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L45) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L45) **sizeof_expression** `sizeof(*this)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L46) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTIVITY_COMPLETE`

### SNETPC_ACTIVITY_NOTIFY_AGENT — [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L57-L65)

`SNETPC_ACTIVITY_NOTIFY_AGENT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L59) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L59) **call_expression** `memset (szCharacterName, 0, sizeof(char) * CHAR_SZNAME)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L59) **sizeof_expression** `sizeof(char)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L60) **binary_expression** `sizeof(char) * ACTIVITY_TITLE_MSG_SIZE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L60) **call_expression** `memset (szActivityTitle, 0, sizeof(char) * ACTIVITY_TITLE_MSG_SIZE )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L60) **sizeof_expression** `sizeof(char)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L62) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L62) **sizeof_expression** `sizeof(*this)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L63) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTIVITY_NOTIFY_AGENT`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L64) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L64) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_ACTIVITY_NOTIFY_CLIENT — [L74–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L74-L82)

`SNETPC_ACTIVITY_NOTIFY_CLIENT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L76) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L76) **call_expression** `memset (szCharacterName, 0, sizeof(char) * CHAR_SZNAME)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L76) **sizeof_expression** `sizeof(char)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L77) **binary_expression** `sizeof(char) * ACTIVITY_TITLE_MSG_SIZE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L77) **call_expression** `memset (szActivityTitle, 0, sizeof(char) * ACTIVITY_TITLE_MSG_SIZE)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L77) **sizeof_expression** `sizeof(char)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L79) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L79) **sizeof_expression** `sizeof(*this)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L80) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_ACTIVITY_NOTIFY_CLIENT`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L81) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L81) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CHARACTER_BADGE_CHANGE — [L91–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L91-L97)

`SNETPC_REQ_CHARACTER_BADGE_CHANGE () : dwBadgeID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L94) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CHARACTER_BADGE_CHANGE)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L94) **sizeof_expression** `sizeof(SNETPC_REQ_CHARACTER_BADGE_CHANGE)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L95) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CHARACTER_BADGE_CHANGE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L96) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L96) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

### SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB — [L106–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L106-L113)

`SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB() : emFB(EMFB_CHAR_TITLE_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L109) **assignment_expression** `nmg.dwSize = sizeof(SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L109) **sizeof_expression** `sizeof(SNETPC_REQ_CHARACTER_BADGE_CHANGE_FB)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L110) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CHARACTER_BADGE_CHANGE_FB`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L111) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L111) **call_expression** `memset (szBadge, 0, sizeof(char) * CHAR_SZNAME)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L111) **sizeof_expression** `sizeof(char)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L112) **binary_expression** `nmg.dwSize <= NET_DATA_BUFSIZE`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L112) **call_expression** `GASSERT( nmg.dwSize <= NET_DATA_BUFSIZE )`

### SNETPC_REQ_CHARACTER_BADGE_CHANGE_BRD — [L120–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L120-L126)

`SNETPC_REQ_CHARACTER_BADGE_CHANGE_BRD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L122) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L122) **sizeof_expression** `sizeof(*this)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L123) **assignment_expression** `nmg.nType = NET_MSG_GCTRL_CHARACTER_BADGE_CHANGE_BRD`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L124) **binary_expression** `sizeof(char) * CHAR_SZNAME`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L124) **call_expression** `memset (szBadge, 0, sizeof(char) * CHAR_SZNAME)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L124) **sizeof_expression** `sizeof(char)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L125) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L125) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L64), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L81), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L96), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L112), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L125)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L60), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L77), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L111), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L124)

## Lexical fallback (review macro or parser coverage)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L8) `EMFB_CHAR_TITLE_FAIL = 0,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L9) `EMFB_CHAR_TITLE_SAME = 1,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlActivityMsg.h#L10) `EMFB_CHAR_TITLE_DONE = 2,`
