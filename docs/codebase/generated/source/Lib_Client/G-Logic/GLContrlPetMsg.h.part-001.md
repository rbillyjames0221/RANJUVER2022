# RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h — part 1

[Back to file index](GLContrlPetMsg.h.md)

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L2) `GLContrlBaseMsg.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlBaseMsg.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L4) `GLPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)


## Types, fields, declarations, enumerators and macros
- [L7–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L7-L16) **enum_specifier** `EMPET_USECARD_FB`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L9) **enumerator** `EMPET_USECARD_FB_OK = 0`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L10) **enumerator** `EMPET_USECARD_FB_FAIL = 1`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L11) **enumerator** `EMPET_USECARD_FB_INVALIDCARD = 2`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L12) **enumerator** `EMPET_USECARD_FB_NOITEM = 3`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L13) **enumerator** `EMPET_USECARD_FB_NOTENOUGHFULL = 4`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L14) **enumerator** `EMPET_USECARD_FB_INVALIDZONE = 5`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L15) **enumerator** `EMPET_USECARD_FB_NODATA = 6`
- [L18–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L18-L22) **enum_specifier** `EMPET_REQ_GETRIGHTOFITEM_FB`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L20) **enumerator** `EMPET_REQ_GETRIGHTOFITEM_FB_OK = 0`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L21) **enumerator** `EMPET_REQ_GETRIGHTOFITEM_FB_FAIL = 1`
- [L24–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L24-L30) **enum_specifier** `EMPET_PETSKINPACKOPEN_FB`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L26) **enumerator** `EMPET_PETSKINPACKOPEN_FB_FAIL = 0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L27) **enumerator** `EMPET_PETSKINPACKOPEN_FB_PETCARD_FAIL = 1`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L28) **enumerator** `EMPET_PETSKINPACKOPEN_FB_OK = 2`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L29) **enumerator** `EMPET_PETSKINPACKOPEN_FB_END = 3`
- [L32–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L32-L40) **enum_specifier** `EMPET_REQ_GIVEFOOD_FB`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L34) **enumerator** `EMPET_REQ_GIVEFOOD_FB_OK = 0`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L35) **enumerator** `EMPET_REQ_GIVEFOOD_FB_FAIL = 1`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L36) **enumerator** `EMPET_REQ_GIVEFOOD_FB_INVALIDFOOD = 2`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L37) **enumerator** `EMPET_REQ_GIVEFOOD_FB_INVALIDCARD = 3`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L38) **enumerator** `EMPET_REQ_GETFULL_FROMDB_OK = 4`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L39) **enumerator** `EMPET_REQ_GETFULL_FROMDB_FAIL = 5`
- [L42–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L42-L54) **enum_specifier** `EMPET_REQ_RENAME_FB`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L44) **enumerator** `EMPET_REQ_RENAME_FB_FB_FAIL = 0`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L45) **enumerator** `EMPET_REQ_RENAME_FB_FB_OK = 1`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L46) **enumerator** `EMPET_REQ_RENAME_FB_FB_NOITEM = 2`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L47) **enumerator** `EMPET_REQ_RENAME_FB_FB_BADITEM = 3`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L48) **enumerator** `EMPET_REQ_RENAME_FB_FB_LENGTH = 4`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L49) **enumerator** `EMPET_REQ_RENAME_FB_FROM_DB_OK = 5`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L50) **enumerator** `EMPET_REQ_RENAME_FB_FROM_DB_FAIL = 6`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L51) **enumerator** `EMPET_REQ_RENAME_FB_FB_THAICHAR_ERROR = 7`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L52) **enumerator** `EMPET_REQ_RENAME_FB_FB_VNCHAR_ERROR = 8`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L53) **enumerator** `EMPET_REQ_RENAME_FB_BAD_NAME = 9`
- [L56–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L56-L66) **enum_specifier** `EMPET_REQ_STYLECOLOR_CHANGE_FB`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L58) **enumerator** `EMPET_REQ_STYLECOLOR_CHANGE_FB_FAIL = 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L59) **enumerator** `EMPET_REQ_STYLE_CHANGE_FB_OK = 1`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L60) **enumerator** `EMPET_REQ_COLOR_CHANGE_FB_OK = 2`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L61) **enumerator** `EMPET_REQ_STYLECOLOR_CHANGE_FB_NOITEM = 3`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L62) **enumerator** `EMPET_REQ_STYLECOLOR_CHANGE_FB_BADITEM = 4`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L63) **enumerator** `EMPET_REQ_STYLECOLOR_CHANGE_FB_UNCHANGEABLE = 5`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L64) **enumerator** `EMPET_REQ_STYLECOLOR_CHANGE_FB_COOLTIME = 6`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L65) **enumerator** `EMPET_REQ_STYLECOLOR_CHANGE_FB_SKINPACK = 7`
- [L68–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L68-L74) **enum_specifier** `EMPET_REQ_SLOT_EX_HOLD_FB`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L70) **enumerator** `EMPET_REQ_SLOT_EX_HOLD_FB_FAIL = 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L71) **enumerator** `EMPET_REQ_SLOT_EX_HOLD_FB_OK = 1`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L72) **enumerator** `EMPET_REQ_SLOT_EX_HOLD_FB_NOMATCH = 2`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L73) **enumerator** `EMPET_REQ_SLOT_EX_HOLD_FB_INVALIDITEM = 3`
- [L76–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L76-L81) **enum_specifier** `EMPET_REQ_CHANGESKILL_FB`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L78) **enumerator** `EMPET_REQ_CHANGESKILL_FB_FAIL = 0`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L79) **enumerator** `EMPET_REQ_CHANGESKILL_FB_OK = 1`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L80) **enumerator** `EMPET_REQ_CHANGESKILL_FB_COOLTIME = 2`
- [L83–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L83-L91) **enum_specifier** `EMPET_REQ_LEARNSKILL_FB`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L85) **enumerator** `EMPET_REQ_LEARNSKILL_FB_FAIL = 0`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L86) **enumerator** `EMPET_REQ_LEARNSKILL_FB_OK = 1`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L87) **enumerator** `EMPET_REQ_LEARNSKILL_FB_NOITEM = 2`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L88) **enumerator** `EMPET_REQ_LEARNSKILL_FB_BADITEM = 3`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L89) **enumerator** `EMPET_REQ_LEARNSKILL_FB_ALREADY = 4`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L90) **enumerator** `EMPET_REQ_LEARNSKILL_FB_INVALIDSTORAGE = 5`
- [L93–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L93-L98) **enum_specifier** `EMPET_REQ_REVIVE_FB`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L95) **enumerator** `EMPET_REQ_REVIVE_FB_FAIL = 0`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L96) **enumerator** `EMPET_REQ_REVIVE_FB_OK = 1`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L97) **enumerator** `EMPET_REQ_REVIVE_FB_DBFAIL = 2`
- [L101–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L101-L109) **enum_specifier** `EMPET_REQ_ENABLE_DUAL_SKILL_FB`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L103) **enumerator** `EMPET_REQ_ENABLE_DUAL_SKILL_FB_OK = 0`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L104) **enumerator** `EMPET_REQ_ENABLE_DUAL_SKILL_FB_FAIL = 1`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L105) **enumerator** `EMPET_REQ_ENABLE_DUAL_SKILL_INVALID_ITEM = 2`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L106) **enumerator** `EMPET_REQ_ENABLE_DUAL_SKILL_INVALID_CARD = 3`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L107) **enumerator** `EMPET_REQ_ENABLE_DUAL_SKILL_ALREADY_ENABLED = 4`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L108) **enumerator** `EMPET_REQ_ENABLE_DUAL_SKILL_NOT_ACTIVE = 5`
- [L115–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L115-L135) **struct_specifier** `SNETPET_CREATEPET_FROMDB_FB`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L117) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L119) **field_declaration** `DWORD dwPetID;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L120) **field_declaration** `WORD wPosX;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L121) **field_declaration** `WORD wPosY;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L123) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)*2`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L124) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L137–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L137-L161) **struct_specifier** `SNETPET_GETPET_FROMDB_FB`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L139) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L141) **field_declaration** `PGLPET pPet;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L142) **field_declaration** `DWORD dwPetID;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L143) **field_declaration** `bool bCardInfo;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L144) **field_declaration** `bool bTrade;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L145) **field_declaration** `bool bLMTItemCheck;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L147) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(PGLPET)+sizeof(bool)*3`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L148) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L163–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L163-L185) **struct_specifier** `SNETPET_GETPET_FROMDB_ERROR`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L165) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L167) **field_declaration** `bool bCardInfo;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L168) **field_declaration** `bool bTrade;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L169) **field_declaration** `bool bLMTItemCheck;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L170) **field_declaration** `WORD wPosX;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L171) **field_declaration** `WORD wPosY;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L173) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(bool)*3+sizeof(WORD)+sizeof(WORD)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L174) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L188–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L188-L202) **struct_specifier** `SNETPET_REQ_USEPETCARD`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L190) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L191) **field_declaration** `WORD wPosX;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L192) **field_declaration** `WORD wPosY;`
- [L204–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L204-L268) **struct_specifier** `SNETPET_REQ_USEPETCARD_FB`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L206) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L208) **field_declaration** `char m_szName[PETNAMESIZE+1];`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L209) **field_declaration** `PETTYPE m_emTYPE;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L210) **field_declaration** `DWORD m_dwGUID;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L211) **field_declaration** `SNATIVEID m_sPetID;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L214) **field_declaration** `SNATIVEID m_sActiveSkillID_A;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L215) **field_declaration** `SNATIVEID m_sActiveSkillID_B;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L216) **field_declaration** `BOOL m_bDualSkill;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L218) **field_declaration** `PETSKILL m_Skills[MAX_PETSKILL];`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L219) **field_declaration** `DWORD m_dwOwner;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L220) **field_declaration** `WORD m_wStyle;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L221) **field_declaration** `WORD m_wColor;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L222) **field_declaration** `float m_fWalkSpeed;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L223) **field_declaration** `float m_fRunSpeed;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L224) **field_declaration** `int m_nFull;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L225) **field_declaration** `SITEMCUSTOM m_PutOnItems[PET_ACCETYPE_SIZE];`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L226) **field_declaration** `SNATIVEID m_sMapID;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L227) **field_declaration** `DWORD m_dwCellID;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L228) **field_declaration** `WORD m_wSkillNum;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L229) **field_declaration** `D3DXVECTOR3 m_vPos;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L230) **field_declaration** `D3DXVECTOR3 m_vDir;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L232) **field_declaration** `SPETSKINPACKDATA m_sPetSkinPackData;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L234) **field_declaration** `EMPET_USECARD_FB emFB;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L236) **field_declaration** `DWORD m_dwPetID;`
- [L270–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L270-L285) **struct_specifier** `SNETPET_REQ_UNUSEPETCARD`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L272) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L274) **field_declaration** `DWORD dwGUID;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L275) **field_declaration** `DWORD dwPetID;`
- [L287–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L287-L302) **struct_specifier** `SNETPET_REQ_UNUSEPETCARD_FB`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L289) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L291) **field_declaration** `DWORD dwGUID;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L292) **field_declaration** `bool bMoveMap;`
- [L304–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L304-L317) **struct_specifier** `SNETPET_REQ_PETREVIVEINFO`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L306) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L308) **field_declaration** `DWORD dwCharID;`
- [L319–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L319-L333) **struct_specifier** `SNETPET_REQ_PETREVIVEINFO_FB`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L321) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L323) **field_declaration** `PETREVIVEINFO arryPetReviveInfo[MAXPETREVINFO];`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L324) **field_declaration** `WORD wPetReviveNum;`
- [L335–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L335-L350) **struct_specifier** `SNETPET_REQ_PETCARDINFO`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L337) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L339) **field_declaration** `DWORD dwPetID;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L340) **field_declaration** `bool bTrade;`
- [L352–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L352-L390) **struct_specifier** `SNETPET_REQ_PETCARDINFO_FB`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L354) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L356) **field_declaration** `char szName[PETNAMESIZE+1];`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L357) **field_declaration** `PETTYPE emTYPE;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L358) **field_declaration** `int nFull;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L361) **field_declaration** `SNATIVEID sActiveSkillID_A;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L362) **field_declaration** `SNATIVEID sActiveSkillID_B;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L363) **field_declaration** `BOOL bDualSkill;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L365) **field_declaration** `SITEMCUSTOM PutOnItems[PET_ACCETYPE_SIZE];`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L366) **field_declaration** `PETSKILL Skills[MAX_PETSKILL];`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L367) **field_declaration** `WORD wSkillNum;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L368) **field_declaration** `DWORD dwPetID;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L370) **field_declaration** `bool bTrade;`
- [L392–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L392-L405) **struct_specifier** `SNETPET_REQ_DISAPPEAR`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L394) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L396) **field_declaration** `DWORD dwGUID;`
- [L407–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L407-L419) **struct_specifier** `SNETPET_CREATE_ANYPET`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L409) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L411) **field_declaration** `SDROPPET Data;`
- [L421–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L421-L433) **struct_specifier** `SNETPET_DROP_PET`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L423) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L425) **field_declaration** `SDROPPET Data;`
- [L435–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L435-L447) **struct_specifier** `SNETPET_ATTACK`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L437) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L439) **field_declaration** `STARGETID sTarID;`
- [L449–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L449-L459) **struct_specifier** `SNETPET_SAD`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L451) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L461–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L461-L474) **struct_specifier** `SNETPET_REQ_UPDATE_MOVESTATE`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L463) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L465) **field_declaration** `DWORD dwFlag;`
- [L476–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L476-L489) **struct_specifier** `SNETPET_REQ_UPDATE_MOVESTATE_FB`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L478) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L480) **field_declaration** `DWORD dwFlag;`
- [L491–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L491-L504) **struct_specifier** `SNETPET_UPDATE_CLIENT_PETFULL`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L493) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L495) **field_declaration** `int nFull;`
- [L507–522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L507-L522) **struct_specifier** `SNETPET_REQ_SKILLCHANGE_A`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L509) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L511) **field_declaration** `SNATIVEID sSkillID;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L512) **field_declaration** `BOOL bFromUI;`
- [L525–540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L525-L540) **struct_specifier** `SNETPET_REQ_SKILLCHANGE_A_FB`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L527) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L529) **field_declaration** `SNATIVEID sSkillID;`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L530) **field_declaration** `EMPET_REQ_CHANGESKILL_FB emFB;`
- [L543–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L543-L561) **struct_specifier** `SNETPET_ADD_SKILLFACT_A`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L545) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L547) **field_declaration** `SNATIVEID sNATIVEID;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L548) **field_declaration** `SKILL::EMTYPES emTYPE;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L549) **field_declaration** `float fMVAR;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L550) **field_declaration** `float fAge;`
- [L564–573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L564-L573) **struct_specifier** `SNETPET_REMOVE_SKILLFACT_A`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L566) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L576–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L576-L591) **struct_specifier** `SNETPET_REQ_SKILLCHANGE_B`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L578) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L580) **field_declaration** `SNATIVEID sSkillID;`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L581) **field_declaration** `BOOL bFromUI;`
- [L594–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L594-L609) **struct_specifier** `SNETPET_REQ_SKILLCHANGE_B_FB`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L596) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L598) **field_declaration** `SNATIVEID sSkillID;`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L599) **field_declaration** `EMPET_REQ_CHANGESKILL_FB emFB;`
- [L612–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L612-L630) **struct_specifier** `SNETPET_ADD_SKILLFACT_B`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L614) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L616) **field_declaration** `SNATIVEID sNATIVEID;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L617) **field_declaration** `SKILL::EMTYPES emTYPE;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L618) **field_declaration** `float fMVAR;`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L619) **field_declaration** `float fAge;`
- [L633–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L633-L642) **struct_specifier** `SNETPET_REMOVE_SKILLFACT_B`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L635) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L645–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L645-L664) **struct_specifier** `SNETPET_REQ_GOTO`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L647) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L649) **field_declaration** `DWORD dwGUID;`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L650) **field_declaration** `D3DXVECTOR3 vCurPos;`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L651) **field_declaration** `D3DXVECTOR3 vTarPos;`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L652) **field_declaration** `DWORD dwFlag;`
- [L666–681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L666-L681) **struct_specifier** `SNETPET_REQ_GOTO_FB`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L668) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L670) **field_declaration** `DWORD dwGUID;`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L671) **field_declaration** `D3DXVECTOR3 vPos;`
- [L683–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L683-L702) **struct_specifier** `SNETPET_REQ_STOP`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L685) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L687) **field_declaration** `DWORD dwGUID;`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L688) **field_declaration** `DWORD dwFlag;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L689) **field_declaration** `D3DXVECTOR3 vPos;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L690) **field_declaration** `bool bStopAttack;`
- [L705–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L705-L720) **struct_specifier** `SNETPET_REQ_GETRIGHTOFITEM_A`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L707) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L709) **field_declaration** `DWORD dwGUID;`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L710) **field_declaration** `EMPETGETITEM_SKILL emSkill;`
- [L723–739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L723-L739) **struct_specifier** `SNETPET_REQ_GETRIGHTOFITEM_A_FB`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L725) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L727) **field_declaration** `WORD wSum;`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L728) **field_declaration** `STARGETID DroppedItems[MAXRIGHTOFITEM];`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L729) **field_declaration** `EMPET_REQ_GETRIGHTOFITEM_FB emFB;`
- [L742–757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L742-L757) **struct_specifier** `SNETPET_REQ_GETRIGHTOFITEM_B`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L744) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L746) **field_declaration** `DWORD dwGUID;`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L747) **field_declaration** `EMPETGETITEM_SKILL emSkill;`
- [L760–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L760-L776) **struct_specifier** `SNETPET_REQ_GETRIGHTOFITEM_B_FB`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L762) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L764) **field_declaration** `WORD wSum;`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L765) **field_declaration** `STARGETID DroppedItems[MAXRIGHTOFITEM];`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L766) **field_declaration** `EMPET_REQ_GETRIGHTOFITEM_FB emFB;`
- [L779–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L779-L789) **struct_specifier** `SNETPET_MSG_NOTENOUGHINVEN`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L781) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L791–808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L791-L808) **struct_specifier** `SNETPET_REQ_GIVEFOOD`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L793) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L795) **field_declaration** `WORD wPosX;`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L796) **field_declaration** `WORD wPosY;`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L797) **field_declaration** `PETTYPE emPetTYPE;`
- [L810–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L810-L830) **struct_specifier** `SNETPET_REQ_GIVEFOOD_FB`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L812) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L814) **field_declaration** `DWORD dwPetID;`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L815) **field_declaration** `SNATIVEID sNativeID;`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L816) **field_declaration** `int nFull;`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L818) **field_declaration** `EMPET_REQ_GIVEFOOD_FB emFB;`
- [L832–864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L832-L864) **struct_specifier** `SNETPET_REQ_GETFULL_FROMDB_FB`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L834) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L836) **field_declaration** `DWORD dwPetID;`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L837) **field_declaration** `int nFull;`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L838) **field_declaration** `WORD wPosX;`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L839) **field_declaration** `WORD wPosY;`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L840) **field_declaration** `WORD wCureVolume;`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L841) **field_declaration** `BOOL bRatio;`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L842) **field_declaration** `SNATIVEID sNativeID;`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L843) **field_declaration** `EMPET_REQ_GIVEFOOD_FB emFB;`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L844) **field_declaration** `PETTYPE emType;`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L847) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(DWORD)+sizeof(int)+sizeof(WORD)*3+sizeof(BOOL)+sizeof(SNATIVEID)+sizeof(EMPET_REQ_GIVEFOOD_FB)+sizeof(PETTYPE)`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L848) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L866–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L866-L882) **struct_specifier** `SNETPET_REQ_RENAME`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L868) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L870) **field_declaration** `char szName[PETNAMESIZE+1];`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L871) **field_declaration** `WORD wPosX;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L872) **field_declaration** `WORD wPosY;`
- [L884–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L884-L898) **struct_specifier** `SNETPET_REQ_RENAME_FB`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L886) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L888) **field_declaration** `EMPET_REQ_RENAME_FB emFB;`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L889) **field_declaration** `char szName[PETNAMESIZE+1];`
- [L900–923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L900-L923) **struct_specifier** `SNETPET_REQ_RENAME_FROMDB_FB`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L902) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L904) **field_declaration** `EMPET_REQ_RENAME_FB emFB;`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L905) **field_declaration** `WORD wPosX;`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L906) **field_declaration** `WORD wPosY;`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L907) **field_declaration** `char szName[PETNAMESIZE+1];`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L909) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC)+sizeof(EMPET_REQ_RENAME_FB)+sizeof(WORD)+sizeof(WORD)+sizeof(char)*(PETNAMESIZE+1)`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L910) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L925–941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L925-L941) **struct_specifier** `SNETPET_REQ_CHANGE_COLOR`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L927) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L929) **field_declaration** `WORD wColor;`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L930) **field_declaration** `WORD wPosX;`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L931) **field_declaration** `WORD wPosY;`
- [L943–958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L943-L958) **struct_specifier** `SNETPET_REQ_CHANGE_COLOR_FB`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L945) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L947) **field_declaration** `WORD wColor;`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L948) **field_declaration** `EMPET_REQ_STYLECOLOR_CHANGE_FB emFB;`
- [L960–976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L960-L976) **struct_specifier** `SNETPET_REQ_CHANGE_STYLE`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L962) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L964) **field_declaration** `WORD wStyle;`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L965) **field_declaration** `WORD wPosX;`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L966) **field_declaration** `WORD wPosY;`
- [L978–995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L978-L995) **struct_specifier** `SNETPET_REQ_CHANGE_STYLE_FB`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L980) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L982) **field_declaration** `WORD wStyle;`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L983) **field_declaration** `WORD wColor;`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L984) **field_declaration** `EMPET_REQ_STYLECOLOR_CHANGE_FB emFB;`
- [L997–1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L997-L1009) **struct_specifier** `SNETPET_REQ_SLOT_EX_HOLD`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L999) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1001) **field_declaration** `EMSUIT emSuit;`
- [L1011–1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1011-L1026) **struct_specifier** `SNETPET_REQ_SLOT_EX_HOLD_FB`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1013) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1015) **field_declaration** `EMPET_REQ_SLOT_EX_HOLD_FB emFB;`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1016) **field_declaration** `SITEMCUSTOM sItemCustom;`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1017) **field_declaration** `EMSUIT emSuit;`
- [L1028–1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1028-L1040) **struct_specifier** `SNETPET_REQ_HOLD_TO_SLOT`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1030) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1032) **field_declaration** `EMSUIT emSuit;`
- [L1042–1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1042-L1057) **struct_specifier** `SNETPET_REQ_HOLD_TO_SLOT_FB`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1044) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1046) **field_declaration** `EMPET_REQ_SLOT_EX_HOLD_FB emFB;`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1047) **field_declaration** `SITEMCUSTOM sItemCustom;`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1048) **field_declaration** `EMSUIT emSuit;`
- [L1059–1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1059-L1071) **struct_specifier** `SNETPET_REQ_SLOT_TO_HOLD`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1061) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1063) **field_declaration** `EMSUIT emSuit;`
- [L1073–1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1073-L1088) **struct_specifier** `SNETPET_REQ_SLOT_TO_HOLD_FB`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1075) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1077) **field_declaration** `EMPET_REQ_SLOT_EX_HOLD_FB emFB;`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1078) **field_declaration** `SITEMCUSTOM sItemCustom;`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1079) **field_declaration** `EMSUIT emSuit;`
- [L1090–1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1090-L1102) **struct_specifier** `SNETPET_REQ_REMOVE_SLOTITEM`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1092) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1094) **field_declaration** `EMSUIT emSuit;`
- [L1104–1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1104-L1116) **struct_specifier** `SNETPET_REQ_REMOVE_SLOTITEM_FB`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1106) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1108) **field_declaration** `EMSUIT emSuit;`
- [L1118–1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1118-L1136) **struct_specifier** `SNETPET_REQ_LEARNSKILL`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1120) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1122) **field_declaration** `WORD wPosX;`
- [L1123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1123) **field_declaration** `WORD wPosY;`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1124) **field_declaration** `bool bStorage;`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1125) **field_declaration** `DWORD dwChannel;`
- [L1138–1154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1138-L1154) **struct_specifier** `SNETPET_REQ_LEARNSKILL_FB`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1140) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1142) **field_declaration** `EMPET_REQ_LEARNSKILL_FB emFB;`
- [L1143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1143) **field_declaration** `WORD wPosX;`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1144) **field_declaration** `WORD wPosY;`
- [L1156–1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1156-L1168) **struct_specifier** `SNETPET_REQ_FUNNY`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1158) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1160) **field_declaration** `WORD wFunny;`
- [L1170–1186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1170-L1186) **struct_specifier** `SNETPET_REQ_REVIVE`
- [L1172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1172) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1174) **field_declaration** `DWORD dwPetID;`
- [L1175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1175) **field_declaration** `WORD wPosX;`
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1176) **field_declaration** `WORD wPosY;`
- [L1188–1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1188-L1202) **struct_specifier** `SNETPET_REQ_REVIVE_FB`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1190) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1192) **field_declaration** `DWORD dwPetID;`
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1193) **field_declaration** `EMPET_REQ_REVIVE_FB emFB;`
- [L1204–1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1204-L1226) **struct_specifier** `SNETPET_REQ_REVIVE_FROMDB_FB`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1206) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1208) **field_declaration** `WORD wPosX;`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1209) **field_declaration** `WORD wPosY;`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1210) **field_declaration** `DWORD dwPetID;`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1212) **field_declaration** `EMPET_REQ_REVIVE_FB emFB;`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1214) **enumerator** `EMMSG_SIZE = sizeof(NET_MSG_GENERIC) + sizeof(DWORD)*2+ sizeof(EMPET_REQ_REVIVE_FB)`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1215) **field_declaration** `char m_cBUFFER[NET_DATA_BUFSIZE-EMMSG_SIZE];`
- [L1228–1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1228-L1240) **struct_specifier** `SNETPET_ACCESSORY_DELETE`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1230) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1232) **field_declaration** `PET_ACCESSORY_TYPE accetype;`
- [L1242–1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1242-L1259) **struct_specifier** `SNETPET_SKINPACKOPEN`
- [L1244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1244) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1246) **field_declaration** `WORD wPosX;`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1247) **field_declaration** `WORD wPosY;`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1248) **field_declaration** `SNATIVEID sItemId;`
- [L1261–1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1261-L1277) **struct_specifier** `SNETPET_SKINPACKOPEN_FB`
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1263) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1265) **field_declaration** `EMPET_PETSKINPACKOPEN_FB emFB;`
- [L1266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1266) **field_declaration** `SPETSKINPACKDATA sPetSkinPackData;`
- [L1279–1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1279-L1291) **struct_specifier** `SNETPET_SKINPACKOPEN_BRD`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1281) **field_declaration** `SPETSKINPACKDATA sPetSkinPackData;`
- [L1295–1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1295-L1310) **struct_specifier** `SNETPET_GOTO_BRD`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1297) **field_declaration** `D3DXVECTOR3 vCurPos;`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1298) **field_declaration** `D3DXVECTOR3 vTarPos;`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1299) **field_declaration** `DWORD dwFlag;`
- [L1312–1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1312-L1327) **struct_specifier** `SNETPET_STOP_BRD`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1314) **field_declaration** `D3DXVECTOR3 vPos;`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1315) **field_declaration** `DWORD dwFlag;`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1316) **field_declaration** `bool bStopAttack;`
- [L1330–1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1330-L1343) **struct_specifier** `SNETPET_REQ_SKILLCHANGE_A_BRD`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1332) **field_declaration** `SNATIVEID sSkillID;`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1333) **field_declaration** `DWORD dwTarID;`
- [L1346–1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1346-L1359) **struct_specifier** `SNETPET_REQ_SKILLCHANGE_B_BRD`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1348) **field_declaration** `SNATIVEID sSkillID;`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1349) **field_declaration** `DWORD dwTarID;`
- [L1361–1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1361-L1372) **struct_specifier** `SNETPET_REQ_UPDATE_MOVESTATE_BRD`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1363) **field_declaration** `DWORD dwFlag;`
- [L1374–1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1374-L1384) **struct_specifier** `SNETPET_ATTACK_BRD`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1376) **field_declaration** `STARGETID sTarID;`
- [L1386–1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1386-L1397) **struct_specifier** `SNETPET_SAD_BRD`
- [L1388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1388) **field_declaration** `DWORD dwOwner;`
- [L1399–1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1399-L1409) **struct_specifier** `SNETPET_REQ_RENAME_BRD`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1401) **field_declaration** `char szName[PETNAMESIZE+1];`
- [L1411–1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1411-L1421) **struct_specifier** `SNETPET_REQ_CHANGE_COLOR_BRD`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1413) **field_declaration** `WORD wColor;`
- [L1423–1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1423-L1435) **struct_specifier** `SNETPET_REQ_CHANGE_STYLE_BRD`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1425) **field_declaration** `WORD wStyle;`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1426) **field_declaration** `WORD wColor;`
- [L1437–1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1437-L1448) **struct_specifier** `SNETPET_REQ_SLOT_EX_HOLD_BRD`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1439) **field_declaration** `SITEMCUSTOM sItemCustom;`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1440) **field_declaration** `EMSUIT emSuit;`
- [L1450–1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1450-L1457) **struct_specifier** `SNETPET_REQ_LEARNSKILL_BRD`
- [L1459–1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1459-L1469) **struct_specifier** `SNETPET_REQ_FUNNY_BRD`
- [L1461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1461) **field_declaration** `WORD wFunny;`
- [L1471–1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1471-L1481) **struct_specifier** `SNETPET_REQ_REMOVE_SLOTITEM_BRD`
- [L1473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1473) **field_declaration** `EMSUIT emSuit;`
- [L1483–1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1483-L1493) **struct_specifier** `SNETPET_ACCESSORY_DELETE_BRD`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1485) **field_declaration** `PET_ACCESSORY_TYPE accetype;`
- [L1497–1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1497-L1514) **struct_specifier** `SNETPET_REQ_ENABLE_DUAL_SKILL`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1499) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1501) **field_declaration** `WORD wPosX;`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1502) **field_declaration** `WORD wPosY;`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1503) **field_declaration** `PETTYPE emPetTYPE;`
- [L1517–1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1517-L1537) **struct_specifier** `SNETPET_REQ_ENABLE_DUAL_SKILL_FB`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1519) **field_declaration** `NET_MSG_GENERIC nmg;`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1521) **field_declaration** `DWORD dwPetID;`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1522) **field_declaration** `SNATIVEID sNativeID;`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1523) **field_declaration** `BOOL bDualSkill;`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1525) **field_declaration** `EMPET_REQ_ENABLE_DUAL_SKILL_FB emFB;`


## Function list
- [L126–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L126-L134) `SNETPET_CREATEPET_FROMDB_FB () : dwPetID(-1), wPosX(0), wPosY(0)` → [`SNETPET_CREATEPET_FROMDB_FB`](../../../symbols/cb.md#sym-cbdf9cd0ebd95d2c415ef2947236a8f9feaccb33)
- [L150–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L150-L160) `SNETPET_GETPET_FROMDB_FB () : pPet(NULL), dwPetID(0), bCardInfo(false), bTrade(false), bLMTItemCheck(false)` → [`SNETPET_GETPET_FROMDB_FB`](../../../symbols/6c.md#sym-6cda71f5e8e27f4a5f9bbc8c802de0043a286211)
- [L176–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L176-L184) `SNETPET_GETPET_FROMDB_ERROR () : bCardInfo(false), bTrade(false), bLMTItemCheck(false)` → [`SNETPET_GETPET_FROMDB_ERROR`](../../../symbols/e9.md#sym-e9b5fd2921d43334dbf8b8e70ced7affe365c273)
- [L194–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L194-L201) `SNETPET_REQ_USEPETCARD () : wPosX(0), wPosY(0)` → [`SNETPET_REQ_USEPETCARD`](../../../symbols/31.md#sym-31aa8f31ba76264781409099a8ab1d1322de94c1)
- [L238–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L238-L267) `SNETPET_REQ_USEPETCARD_FB () : m_emTYPE(PET_TYPE_NONE), m_dwGUID(UINT_MAX), m_sPetID(NATIVEID_NULL()), /*dual pet skill, Juver, 2017/12/27 */ m_sActiveSkillID_A(NATIVEID_NULL()), m_sActiveSkillID_B(NATIVEID_NULL()), m_bDualSkill(FALSE), m_dwOwner(0), m_wStyle(0), m_wColor(0), m_fWalkSpeed(0.0f), m_fRunSpeed(0.0f), m_nFull(0), m_wSkillNum(0), m_sMapID(NATIVEID_NULL()), m_dwCellID(0), m_vPos(0,0,0), m_vDir(0,0,0), emFB(EMPET_USECARD_FB_FAIL), m_dwPetID(0)` → [`SNETPET_REQ_USEPETCARD_FB`](../../../symbols/e6.md#sym-e6f206b94ae66f82bfff5964a6590ab3786134fe)
- [L277–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L277-L284) `SNETPET_REQ_UNUSEPETCARD () : dwGUID(UINT_MAX), dwPetID(0)` → [`SNETPET_REQ_UNUSEPETCARD`](../../../symbols/11.md#sym-1147a387f4338cf01db3a54c5c05d815a3995d1b)
- [L294–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L294-L301) `SNETPET_REQ_UNUSEPETCARD_FB () : dwGUID(UINT_MAX), bMoveMap(false)` → [`SNETPET_REQ_UNUSEPETCARD_FB`](../../../symbols/37.md#sym-37bcef8738f58bd35837b13621596141c9481a62)
- [L310–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L310-L316) `SNETPET_REQ_PETREVIVEINFO () : dwCharID(0)` → [`SNETPET_REQ_PETREVIVEINFO`](../../../symbols/8d.md#sym-8d88989f38f50ce543443272e4fd43a1a429dd51)
- [L326–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L326-L332) `SNETPET_REQ_PETREVIVEINFO_FB () : wPetReviveNum(0)` → [`SNETPET_REQ_PETREVIVEINFO_FB`](../../../symbols/57.md#sym-575003b4429fdca23868e86f03831c017429c403)
- [L342–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L342-L349) `SNETPET_REQ_PETCARDINFO () : dwPetID(0), bTrade(false)` → [`SNETPET_REQ_PETCARDINFO`](../../../symbols/f6.md#sym-f62509642d5b285ee574cd153d855b7f75f5396e)
- [L372–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L372-L389) `SNETPET_REQ_PETCARDINFO_FB () : emTYPE(PET_TYPE_NONE), nFull(0), /*dual pet skill, Juver, 2017/12/27 */ sActiveSkillID_A(NATIVEID_NULL()), sActiveSkillID_B(NATIVEID_NULL()), bDualSkill(FALSE), wSkillNum(0), dwPetID(0), bTrade(false)` → [`SNETPET_REQ_PETCARDINFO_FB`](../../../symbols/fe.md#sym-fe665026005a1f1b129e563931ebb7345830549d)
- [L398–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L398-L404) `SNETPET_REQ_DISAPPEAR () : dwGUID(UINT_MAX)` → [`SNETPET_REQ_DISAPPEAR`](../../../symbols/0b.md#sym-0bcbf9d01cb1a2ed742eeb6040c506ac0012dc0f)
- [L413–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L413-L418) `SNETPET_CREATE_ANYPET ()` → [`SNETPET_CREATE_ANYPET`](../../../symbols/b7.md#sym-b7b315f8ba7e3767bd073e9956762199dddec2c7)
- [L427–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L427-L432) `SNETPET_DROP_PET ()` → [`SNETPET_DROP_PET`](../../../symbols/83.md#sym-83c7506b80a5063dc77f59350762b3e0239f7961)
- [L441–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L441-L446) `SNETPET_ATTACK ()` → [`SNETPET_ATTACK`](../../../symbols/73.md#sym-73a27f431cbb9c568d2ee9d59f840b916f188c26)
- [L453–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L453-L458) `SNETPET_SAD ()` → [`SNETPET_SAD`](../../../symbols/f3.md#sym-f36cca8f3f501f025d39543c84c92b94da4c653b)
- [L467–473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L467-L473) `SNETPET_REQ_UPDATE_MOVESTATE () : dwFlag(0)` → [`SNETPET_REQ_UPDATE_MOVESTATE`](../../../symbols/cc.md#sym-cc8560ff3dd81748f5eacfe653e803f745bdb79a)
- [L482–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L482-L488) `SNETPET_REQ_UPDATE_MOVESTATE_FB () : dwFlag(0)` → [`SNETPET_REQ_UPDATE_MOVESTATE_FB`](../../../symbols/12.md#sym-12a2072a86933f1da8c2f38df631ddf0d743a0cc)
- [L497–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L497-L503) `SNETPET_UPDATE_CLIENT_PETFULL () : nFull(0)` → [`SNETPET_UPDATE_CLIENT_PETFULL`](../../../symbols/93.md#sym-93d14d140a9e132488e0addd1a28f8bc77d2b4af)
- [L514–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L514-L521) `SNETPET_REQ_SKILLCHANGE_A () : sSkillID(NATIVEID_NULL()) , bFromUI(FALSE) /* pet skill bug Juver 2017/06/27 */` → [`SNETPET_REQ_SKILLCHANGE_A`](../../../symbols/a7.md#sym-a7579b49383ef900fdf0fc31c1547f861706fff6)
- [L532–539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L532-L539) `SNETPET_REQ_SKILLCHANGE_A_FB () : emFB(EMPET_REQ_CHANGESKILL_FB_FAIL), sSkillID(NATIVEID_NULL())` → [`SNETPET_REQ_SKILLCHANGE_A_FB`](../../../symbols/33.md#sym-337382336f225c4387520279209319b49cb75e14)
- [L552–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L552-L560) `SNETPET_ADD_SKILLFACT_A () : sNATIVEID(NATIVEID_NULL()), emTYPE(SKILL::FOR_TYPE_SIZE), fMVAR(0.0f), fAge(0.0f)` → [`SNETPET_ADD_SKILLFACT_A`](../../../symbols/1e.md#sym-1e88bd29eba1814f6453d1f790bef4f04005c05c)
- [L568–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L568-L572) `SNETPET_REMOVE_SKILLFACT_A ()` → [`SNETPET_REMOVE_SKILLFACT_A`](../../../symbols/66.md#sym-66bd090ec8ef73ba3c14f0fdf13dd944a17af53d)
- [L583–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L583-L590) `SNETPET_REQ_SKILLCHANGE_B () : sSkillID(NATIVEID_NULL()) , bFromUI(FALSE) /* pet skill bug Juver 2017/06/27 */` → [`SNETPET_REQ_SKILLCHANGE_B`](../../../symbols/71.md#sym-71290c89ec568fbd9dcd981dadada9347da10a8b)
- [L601–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L601-L608) `SNETPET_REQ_SKILLCHANGE_B_FB () : emFB(EMPET_REQ_CHANGESKILL_FB_FAIL), sSkillID(NATIVEID_NULL())` → [`SNETPET_REQ_SKILLCHANGE_B_FB`](../../../symbols/7a.md#sym-7ab3905b18b0bf19abe96fa96755e5e17b302774)
- [L621–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L621-L629) `SNETPET_ADD_SKILLFACT_B () : sNATIVEID(NATIVEID_NULL()), emTYPE(SKILL::FOR_TYPE_SIZE), fMVAR(0.0f), fAge(0.0f)` → [`SNETPET_ADD_SKILLFACT_B`](../../../symbols/8c.md#sym-8c98d3262130af01a854e80e1b367405cb1f1bd2)
- [L637–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L637-L641) `SNETPET_REMOVE_SKILLFACT_B ()` → [`SNETPET_REMOVE_SKILLFACT_B`](../../../symbols/35.md#sym-35a97d137e31b3c9c71a4ff1bbd986aed19382f9)
- [L654–663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L654-L663) `SNETPET_REQ_GOTO () : dwGUID(UINT_MAX), vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(0)` → [`SNETPET_REQ_GOTO`](../../../symbols/34.md#sym-3438d47e7585ead1a3129429040309df0fc187b0)
- [L673–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L673-L680) `SNETPET_REQ_GOTO_FB () : dwGUID(UINT_MAX), vPos(0,0,0)` → [`SNETPET_REQ_GOTO_FB`](../../../symbols/8b.md#sym-8bb8cb4a1b9328f9f64780e94c2cb8056c09e21b)
- [L692–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L692-L701) `SNETPET_REQ_STOP () : dwGUID(UINT_MAX), dwFlag(0), vPos(0,0,0), bStopAttack(false)` → [`SNETPET_REQ_STOP`](../../../symbols/bb.md#sym-bb7c19fab28c203ecc8e89b31f1dff2b2e71abf7)
- [L712–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L712-L719) `SNETPET_REQ_GETRIGHTOFITEM_A () : dwGUID(UINT_MAX), emSkill(EMPETSKILL_NONE)` → [`SNETPET_REQ_GETRIGHTOFITEM_A`](../../../symbols/9e.md#sym-9e4ae444cb17e740b67b87c2176f32d92e695a37)
- [L731–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L731-L738) `SNETPET_REQ_GETRIGHTOFITEM_A_FB () : wSum(0), emFB(EMPET_REQ_GETRIGHTOFITEM_FB_OK)` → [`SNETPET_REQ_GETRIGHTOFITEM_A_FB`](../../../symbols/4e.md#sym-4e8329b61afab7203120f5fde2fc2c438d7483de)
- [L749–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L749-L756) `SNETPET_REQ_GETRIGHTOFITEM_B () : dwGUID(UINT_MAX), emSkill(EMPETSKILL_NONE)` → [`SNETPET_REQ_GETRIGHTOFITEM_B`](../../../symbols/ca.md#sym-ca8bda4eac46411aae8063f1d6145b0c80c94380)
- [L768–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L768-L775) `SNETPET_REQ_GETRIGHTOFITEM_B_FB () : wSum(0), emFB(EMPET_REQ_GETRIGHTOFITEM_FB_OK)` → [`SNETPET_REQ_GETRIGHTOFITEM_B_FB`](../../../symbols/83.md#sym-83e0b1e3ca989e914f4e2393d168600c63a1791a)
- [L783–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L783-L788) `SNETPET_MSG_NOTENOUGHINVEN ()` → [`SNETPET_MSG_NOTENOUGHINVEN`](../../../symbols/28.md#sym-285c573ac1547685b354a1c28d205656f3f6156d)
- [L799–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L799-L807) `SNETPET_REQ_GIVEFOOD () : wPosX(0), wPosY(0), emPetTYPE(PET_TYPE_NONE)` → [`SNETPET_REQ_GIVEFOOD`](../../../symbols/63.md#sym-63eebbed6dc20a9030676c90afd3a37cd57f5b9d)
- [L820–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L820-L829) `SNETPET_REQ_GIVEFOOD_FB () : dwPetID(0), sNativeID(NATIVEID_NULL()), nFull(0), emFB(EMPET_REQ_GIVEFOOD_FB_FAIL)` → [`SNETPET_REQ_GIVEFOOD_FB`](../../../symbols/79.md#sym-79bb744e0a70a050bcceb6bcfb05577c4a4df0ed)
- [L850–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L850-L863) `SNETPET_REQ_GETFULL_FROMDB_FB () : dwPetID(0), nFull(0), wPosX(0), wPosY(0), wCureVolume(0), bRatio(false), sNativeID(NATIVEID_NULL()), emFB(EMPET_REQ_GETFULL_FROMDB_FAIL), emType(PET_TYPE_NONE)` → [`SNETPET_REQ_GETFULL_FROMDB_FB`](../../../symbols/35.md#sym-351681cf1f8ff8d5aabb64cf369af52b3671eaef)
- [L874–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L874-L881) `SNETPET_REQ_RENAME () : wPosX(0), wPosY(0)` → [`SNETPET_REQ_RENAME`](../../../symbols/87.md#sym-87d0c1b48f6fd0f32adad3748ef158ec12873f98)
- [L891–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L891-L897) `SNETPET_REQ_RENAME_FB () : emFB(EMPET_REQ_RENAME_FB_FB_FAIL)` → [`SNETPET_REQ_RENAME_FB`](../../../symbols/e7.md#sym-e72837f3850daf1f0794bb277b121f20d6a3fec8)
- [L912–922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L912-L922) `SNETPET_REQ_RENAME_FROMDB_FB () : emFB(EMPET_REQ_RENAME_FB_FB_FAIL), wPosX(0), wPosY(0)` → [`SNETPET_REQ_RENAME_FROMDB_FB`](../../../symbols/71.md#sym-71f54e67ca0a892138cb88bc749d1331e0f23c3b)
- [L933–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L933-L940) `SNETPET_REQ_CHANGE_COLOR () : wPosX(0), wPosY(0), wColor(-1)` → [`SNETPET_REQ_CHANGE_COLOR`](../../../symbols/d1.md#sym-d1f9c7f574cf746b6e6486bffc94acf7f2f2b894)
- [L951–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L951-L957) `SNETPET_REQ_CHANGE_COLOR_FB () : wColor(-1), emFB(EMPET_REQ_STYLECOLOR_CHANGE_FB_FAIL)` → [`SNETPET_REQ_CHANGE_COLOR_FB`](../../../symbols/08.md#sym-08ccdd255977664854e8362ace4ae45da78250ef)
- [L968–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L968-L975) `SNETPET_REQ_CHANGE_STYLE () : wPosX(0), wPosY(0), wStyle(-1)` → [`SNETPET_REQ_CHANGE_STYLE`](../../../symbols/67.md#sym-679e62705307327096a0696016868d476643d3d1)
- [L987–994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L987-L994) `SNETPET_REQ_CHANGE_STYLE_FB () : wStyle(-1), wColor(0), emFB(EMPET_REQ_STYLECOLOR_CHANGE_FB_FAIL)` → [`SNETPET_REQ_CHANGE_STYLE_FB`](../../../symbols/53.md#sym-53fc15ebc0e6742addefafc653a92f5911545be5)
- [L1003–1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1003-L1008) `SNETPET_REQ_SLOT_EX_HOLD () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_SLOT_EX_HOLD`](../../../symbols/8a.md#sym-8aa620c7f157874ab547dc3c889664765002c1d4)
- [L1019–1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1019-L1025) `SNETPET_REQ_SLOT_EX_HOLD_FB () : emSuit(SUIT_NSIZE) , emFB(EMPET_REQ_SLOT_EX_HOLD_FB_FAIL)` → [`SNETPET_REQ_SLOT_EX_HOLD_FB`](../../../symbols/7d.md#sym-7d00fe024401208025908279dccb51df7cd43861)
- [L1034–1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1034-L1039) `SNETPET_REQ_HOLD_TO_SLOT () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_HOLD_TO_SLOT`](../../../symbols/54.md#sym-54ba7404a109452120a3fd4b98aee3285f8242d5)
- [L1050–1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1050-L1056) `SNETPET_REQ_HOLD_TO_SLOT_FB () : emSuit(SUIT_NSIZE) , emFB(EMPET_REQ_SLOT_EX_HOLD_FB_FAIL)` → [`SNETPET_REQ_HOLD_TO_SLOT_FB`](../../../symbols/20.md#sym-206097efce1e039ceced2c7bf4a7c4e47552b75e)
- [L1065–1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1065-L1070) `SNETPET_REQ_SLOT_TO_HOLD () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_SLOT_TO_HOLD`](../../../symbols/4c.md#sym-4cc1863c44c54aae6e0208d1f8286b85e7e47c37)
- [L1081–1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1081-L1087) `SNETPET_REQ_SLOT_TO_HOLD_FB () : emSuit(SUIT_NSIZE) , emFB(EMPET_REQ_SLOT_EX_HOLD_FB_FAIL)` → [`SNETPET_REQ_SLOT_TO_HOLD_FB`](../../../symbols/80.md#sym-804af640a466f8294cdcbecee40e4e0c63a63ce2)
- [L1096–1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1096-L1101) `SNETPET_REQ_REMOVE_SLOTITEM () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_REMOVE_SLOTITEM`](../../../symbols/bb.md#sym-bbe4086c6c20debd245dc2d85a5459f6d21bcadf)
- [L1110–1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1110-L1115) `SNETPET_REQ_REMOVE_SLOTITEM_FB () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_REMOVE_SLOTITEM_FB`](../../../symbols/70.md#sym-704b46762155ee05c3316ba6606f86ce84a0771c)
- [L1127–1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1127-L1135) `SNETPET_REQ_LEARNSKILL () : wPosX(0) , wPosY(0) , bStorage(false) , dwChannel(0)` → [`SNETPET_REQ_LEARNSKILL`](../../../symbols/db.md#sym-db4174557218ddc6a51b6960a9cff9981bda429a)
- [L1146–1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1146-L1153) `SNETPET_REQ_LEARNSKILL_FB () : emFB(EMPET_REQ_LEARNSKILL_FB_FAIL) , wPosX(0) , wPosY(0)` → [`SNETPET_REQ_LEARNSKILL_FB`](../../../symbols/cd.md#sym-cde6c9521cb81d912637a88b0f71368b764727d6)
- [L1162–1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1162-L1167) `SNETPET_REQ_FUNNY () : wFunny(1)` → [`SNETPET_REQ_FUNNY`](../../../symbols/94.md#sym-9416c3fc3e03da2e87840d8db098d78d3cf727c5)
- [L1178–1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1178-L1185) `SNETPET_REQ_REVIVE () : dwPetID(0) , wPosX(0) , wPosY(0)` → [`SNETPET_REQ_REVIVE`](../../../symbols/df.md#sym-df2110249f8eed36cc5c5afc4cf6f511552554b3)
- [L1195–1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1195-L1201) `SNETPET_REQ_REVIVE_FB () : dwPetID(0), emFB(EMPET_REQ_REVIVE_FB_FAIL)` → [`SNETPET_REQ_REVIVE_FB`](../../../symbols/7b.md#sym-7b9720e5e868d954aec291ce75c95060f07ddd17)
- [L1217–1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1217-L1225) `SNETPET_REQ_REVIVE_FROMDB_FB () : wPosX(0) , wPosY(0) , dwPetID(0) , emFB(EMPET_REQ_REVIVE_FB_FAIL)` → [`SNETPET_REQ_REVIVE_FROMDB_FB`](../../../symbols/e2.md#sym-e27b0cc955db468c0cf922a1baf52d4522333c38)
- [L1234–1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1234-L1239) `SNETPET_ACCESSORY_DELETE () : accetype(PET_ACCETYPE_SIZE)` → [`SNETPET_ACCESSORY_DELETE`](../../../symbols/5b.md#sym-5b8f59cc2ce1bc2f651e55d9235d84e19cfb2fbf)
- [L1250–1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1250-L1258) `SNETPET_SKINPACKOPEN () : wPosX(0) , wPosY(0) , sItemId ( NATIVEID_NULL () )` → [`SNETPET_SKINPACKOPEN`](../../../symbols/f7.md#sym-f7505e74fca949efca90c4272a54d02331475e21)
- [L1268–1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1268-L1276) `SNETPET_SKINPACKOPEN_FB () : emFB(EMPET_PETSKINPACKOPEN_FB_FAIL)` → [`SNETPET_SKINPACKOPEN_FB`](../../../symbols/43.md#sym-43d5c4514b868890665516e18dc2babf6f34a0ce)
- [L1283–1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1283-L1290) `SNETPET_SKINPACKOPEN_BRD ()` → [`SNETPET_SKINPACKOPEN_BRD`](../../../symbols/ae.md#sym-aed22c4e45419dd97a065ddcd3328e217fc17b9e)
- [L1301–1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1301-L1309) `SNETPET_GOTO_BRD () : vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(false)` → [`SNETPET_GOTO_BRD`](../../../symbols/1d.md#sym-1da135217535401405720140898c83ccd3294be2)
- [L1318–1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1318-L1326) `SNETPET_STOP_BRD () : dwFlag(0), vPos(0,0,0), bStopAttack(false)` → [`SNETPET_STOP_BRD`](../../../symbols/85.md#sym-853002783baaeaaf168c2f7a00f05849fc13a05c)
- [L1335–1342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1335-L1342) `SNETPET_REQ_SKILLCHANGE_A_BRD () : sSkillID ( NATIVEID_NULL () ), dwTarID(0)` → [`SNETPET_REQ_SKILLCHANGE_A_BRD`](../../../symbols/7a.md#sym-7a577bc38cc7ab261b373871c5cb1934738d04f3)
- [L1351–1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1351-L1358) `SNETPET_REQ_SKILLCHANGE_B_BRD () : sSkillID ( NATIVEID_NULL () ), dwTarID(0)` → [`SNETPET_REQ_SKILLCHANGE_B_BRD`](../../../symbols/1a.md#sym-1af9ca9ae0819fb19eae8a76ef3eecc7050239a9)
- [L1365–1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1365-L1371) `SNETPET_REQ_UPDATE_MOVESTATE_BRD () : dwFlag(0)` → [`SNETPET_REQ_UPDATE_MOVESTATE_BRD`](../../../symbols/1d.md#sym-1d326925464b81722f25b45ef8ec1cd5f3217a3e)
- [L1378–1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1378-L1383) `SNETPET_ATTACK_BRD ()` → [`SNETPET_ATTACK_BRD`](../../../symbols/a1.md#sym-a14bf4c4465dc0f8148a07c2e1fb30d3980e767c)
- [L1390–1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1390-L1396) `SNETPET_SAD_BRD () : dwOwner(UINT_MAX)` → [`SNETPET_SAD_BRD`](../../../symbols/4e.md#sym-4ee72587eaaae280d7b371c9a0e0e910b61b13ba)
- [L1403–1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1403-L1408) `SNETPET_REQ_RENAME_BRD ()` → [`SNETPET_REQ_RENAME_BRD`](../../../symbols/20.md#sym-20b2d4fa360a6067a65be3a134f522ffbb3dc828)
- [L1415–1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1415-L1420) `SNETPET_REQ_CHANGE_COLOR_BRD () : wColor(-1)` → [`SNETPET_REQ_CHANGE_COLOR_BRD`](../../../symbols/d9.md#sym-d90babbe74b382ec8840bca8284aa34484e71300)
- [L1428–1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1428-L1434) `SNETPET_REQ_CHANGE_STYLE_BRD () : wStyle(-1), wColor(0)` → [`SNETPET_REQ_CHANGE_STYLE_BRD`](../../../symbols/91.md#sym-91653a2ff513e83922d2fe156ce7e431be71268c)
- [L1442–1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1442-L1447) `SNETPET_REQ_SLOT_EX_HOLD_BRD () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_SLOT_EX_HOLD_BRD`](../../../symbols/b9.md#sym-b9c7443b9148612e6369d8077cb2704fa92ed440)
- [L1452–1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1452-L1456) `SNETPET_REQ_LEARNSKILL_BRD ()` → [`SNETPET_REQ_LEARNSKILL_BRD`](../../../symbols/57.md#sym-57368b7e0b0e7bce67374ed33f8e2ed783169bfe)
- [L1463–1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1463-L1468) `SNETPET_REQ_FUNNY_BRD () : wFunny(1)` → [`SNETPET_REQ_FUNNY_BRD`](../../../symbols/26.md#sym-263648441545a518312ae9a758faab54d851e5f8)
- [L1475–1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1475-L1480) `SNETPET_REQ_REMOVE_SLOTITEM_BRD () : emSuit(SUIT_NSIZE)` → [`SNETPET_REQ_REMOVE_SLOTITEM_BRD`](../../../symbols/ca.md#sym-ca064711f157602e36c8d63a3d5fb7e4cf270344)
- [L1487–1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1487-L1492) `SNETPET_ACCESSORY_DELETE_BRD () : accetype(PET_ACCETYPE_SIZE)` → [`SNETPET_ACCESSORY_DELETE_BRD`](../../../symbols/a0.md#sym-a0b256eaa733ab5955311e2087b17815d808108a)
- [L1505–1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1505-L1513) `SNETPET_REQ_ENABLE_DUAL_SKILL () : wPosX(0), wPosY(0), emPetTYPE(PET_TYPE_NONE)` → [`SNETPET_REQ_ENABLE_DUAL_SKILL`](../../../symbols/44.md#sym-44955fd6e88c71841919e4229f9833d2a83ab996)
- [L1527–1536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L1527-L1536) `SNETPET_REQ_ENABLE_DUAL_SKILL_FB () : dwPetID(0), sNativeID(NATIVEID_NULL()), bDualSkill(FALSE), emFB(EMPET_REQ_ENABLE_DUAL_SKILL_FB_FAIL)` → [`SNETPET_REQ_ENABLE_DUAL_SKILL_FB`](../../../symbols/f3.md#sym-f32cb8fa4d51be84beea2c0b77a16203accab501)


### SNETPET_CREATEPET_FROMDB_FB — [L126–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L126-L134)

`SNETPET_CREATEPET_FROMDB_FB () : dwPetID(-1), wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L131) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L131) **sizeof_expression** `sizeof(*this)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L132) **assignment_expression** `nmg.nType = NET_MSG_CREATE_PET_FROMDB_FB`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L133) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L133) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_GETPET_FROMDB_FB — [L150–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L150-L160)

`SNETPET_GETPET_FROMDB_FB () : pPet(NULL), dwPetID(0), bCardInfo(false), bTrade(false), bLMTItemCheck(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L157) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L157) **sizeof_expression** `sizeof(*this)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L158) **assignment_expression** `nmg.nType = NET_MSG_GET_PET_FROMDB_FB`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L159) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L159) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_GETPET_FROMDB_ERROR — [L176–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L176-L184)

`SNETPET_GETPET_FROMDB_ERROR () : bCardInfo(false), bTrade(false), bLMTItemCheck(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L181) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L181) **sizeof_expression** `sizeof(*this)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L182) **assignment_expression** `nmg.nType = NET_MSG_GET_PET_FROMDB_ERROR`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L183) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L183) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_USEPETCARD — [L194–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L194-L201)

`SNETPET_REQ_USEPETCARD () : wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L198) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L198) **sizeof_expression** `sizeof(*this)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L199) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_USECARD`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L200) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L200) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_USEPETCARD_FB — [L238–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L238-L267)

`SNETPET_REQ_USEPETCARD_FB () : m_emTYPE(PET_TYPE_NONE), m_dwGUID(UINT_MAX), m_sPetID(NATIVEID_NULL()), /*dual pet skill, Juver, 2017/12/27 */ m_sActiveSkillID_A(NATIVEID_NULL()), m_sActiveSkillID_B(NATIVEID_NULL()), m_bDualSkill(FALSE), m_dwOwner(0), m_wStyle(0), m_wColor(0), m_fWalkSpeed(0.0f), m_fRunSpeed(0.0f), m_nFull(0), m_wSkillNum(0), m_sMapID(NATIVEID_NULL()), m_dwCellID(0), m_vPos(0,0,0), m_vDir(0,0,0), emFB(EMPET_USECARD_FB_FAIL), m_dwPetID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L241) **call_expression** `NATIVEID_NULL()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L244) **call_expression** `NATIVEID_NULL()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L245) **call_expression** `NATIVEID_NULL()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L255) **call_expression** `NATIVEID_NULL()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L262) **call_expression** `m_sPetSkinPackData.Init()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L263) **binary_expression** `PETNAMESIZE+1`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L263) **call_expression** `memset ( m_szName, 0, PETNAMESIZE+1 )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L264) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L264) **sizeof_expression** `sizeof(*this)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L265) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_USECARD_FB`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L266) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L266) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_UNUSEPETCARD — [L277–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L277-L284)

`SNETPET_REQ_UNUSEPETCARD () : dwGUID(UINT_MAX), dwPetID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L281) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L281) **sizeof_expression** `sizeof(*this)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L282) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_UNUSECARD`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L283) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L283) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_UNUSEPETCARD_FB — [L294–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L294-L301)

`SNETPET_REQ_UNUSEPETCARD_FB () : dwGUID(UINT_MAX), bMoveMap(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L298) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L298) **sizeof_expression** `sizeof(*this)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L299) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_UNUSECARD_FB`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L300) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L300) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_PETREVIVEINFO — [L310–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L310-L316)

`SNETPET_REQ_PETREVIVEINFO () : dwCharID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L313) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L313) **sizeof_expression** `sizeof(*this)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L314) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_PETREVIVEINFO`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L315) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L315) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_PETREVIVEINFO_FB — [L326–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L326-L332)

`SNETPET_REQ_PETREVIVEINFO_FB () : wPetReviveNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L329) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L329) **sizeof_expression** `sizeof(*this)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L330) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_PETREVIVEINFO_FB`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L331) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L331) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_PETCARDINFO — [L342–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L342-L349)

`SNETPET_REQ_PETCARDINFO () : dwPetID(0), bTrade(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L346) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L346) **sizeof_expression** `sizeof(*this)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L347) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_PETCARDINFO`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L348) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L348) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_PETCARDINFO_FB — [L372–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L372-L389)

`SNETPET_REQ_PETCARDINFO_FB () : emTYPE(PET_TYPE_NONE), nFull(0), /*dual pet skill, Juver, 2017/12/27 */ sActiveSkillID_A(NATIVEID_NULL()), sActiveSkillID_B(NATIVEID_NULL()), bDualSkill(FALSE), wSkillNum(0), dwPetID(0), bTrade(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L377) **call_expression** `NATIVEID_NULL()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L378) **call_expression** `NATIVEID_NULL()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L385) **binary_expression** `PETNAMESIZE+1`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L385) **call_expression** `memset ( szName, 0, PETNAMESIZE+1 )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L386) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L386) **sizeof_expression** `sizeof(*this)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L387) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_PETCARDINFO_FB`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L388) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L388) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_DISAPPEAR — [L398–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L398-L404)

`SNETPET_REQ_DISAPPEAR () : dwGUID(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L401) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L401) **sizeof_expression** `sizeof(*this)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L402) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_DISAPPEAR`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L403) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L403) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_CREATE_ANYPET — [L413–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L413-L418)

`SNETPET_CREATE_ANYPET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L415) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L415) **sizeof_expression** `sizeof(*this)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L416) **assignment_expression** `nmg.nType = NET_MSG_CREATE_ANYPET`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L417) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L417) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_DROP_PET — [L427–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L427-L432)

`SNETPET_DROP_PET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L429) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L429) **sizeof_expression** `sizeof(*this)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L430) **assignment_expression** `nmg.nType = NET_MSG_PET_DROPPET`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L431) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L431) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_ATTACK — [L441–446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L441-L446)

`SNETPET_ATTACK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L443) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L443) **sizeof_expression** `sizeof(*this)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L444) **assignment_expression** `nmg.nType = NET_MSG_PET_ATTACK`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L445) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L445) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_SAD — [L453–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L453-L458)

`SNETPET_SAD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L455) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L455) **sizeof_expression** `sizeof(*this)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L456) **assignment_expression** `nmg.nType = NET_MSG_PET_SAD`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L457) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L457) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_UPDATE_MOVESTATE — [L467–473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L467-L473)

`SNETPET_REQ_UPDATE_MOVESTATE () : dwFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L470) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L470) **sizeof_expression** `sizeof(*this)`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L471) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_UPDATE_MOVE_STATE`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L472) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L472) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_UPDATE_MOVESTATE_FB — [L482–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L482-L488)

`SNETPET_REQ_UPDATE_MOVESTATE_FB () : dwFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L485) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L485) **sizeof_expression** `sizeof(*this)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L486) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_UPDATE_MOVE_STATE_FB`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L487) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L487) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_UPDATE_CLIENT_PETFULL — [L497–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L497-L503)

`SNETPET_UPDATE_CLIENT_PETFULL () : nFull(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L500) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L500) **sizeof_expression** `sizeof(*this)`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L501) **assignment_expression** `nmg.nType = NET_MSG_PET_UPDATECLIENT_FULL`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L502) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L502) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_SKILLCHANGE_A — [L514–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L514-L521)

`SNETPET_REQ_SKILLCHANGE_A () : sSkillID(NATIVEID_NULL()) , bFromUI(FALSE) /* pet skill bug Juver 2017/06/27 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L515) **call_expression** `NATIVEID_NULL()`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L518) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L518) **sizeof_expression** `sizeof(*this)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L519) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_SKILLCHANGE_A`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L520) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L520) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_SKILLCHANGE_A_FB — [L532–539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L532-L539)

`SNETPET_REQ_SKILLCHANGE_A_FB () : emFB(EMPET_REQ_CHANGESKILL_FB_FAIL), sSkillID(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L534) **call_expression** `NATIVEID_NULL()`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L536) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L536) **sizeof_expression** `sizeof(*this)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L537) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_SKILLCHANGE_A_FB`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L538) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L538) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_ADD_SKILLFACT_A — [L552–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L552-L560)

`SNETPET_ADD_SKILLFACT_A () : sNATIVEID(NATIVEID_NULL()), emTYPE(SKILL::FOR_TYPE_SIZE), fMVAR(0.0f), fAge(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L553) **call_expression** `NATIVEID_NULL()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L558) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L558) **sizeof_expression** `sizeof(*this)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L559) **assignment_expression** `nmg.nType = NET_MSG_PET_ADD_SKILLFACT_A`


### SNETPET_REMOVE_SKILLFACT_A — [L568–572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L568-L572)

`SNETPET_REMOVE_SKILLFACT_A ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L570) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L570) **sizeof_expression** `sizeof(*this)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L571) **assignment_expression** `nmg.nType = NET_MSG_PET_REMOVE_SKILLFACT_A`


### SNETPET_REQ_SKILLCHANGE_B — [L583–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L583-L590)

`SNETPET_REQ_SKILLCHANGE_B () : sSkillID(NATIVEID_NULL()) , bFromUI(FALSE) /* pet skill bug Juver 2017/06/27 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L584) **call_expression** `NATIVEID_NULL()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L587) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L587) **sizeof_expression** `sizeof(*this)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L588) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_SKILLCHANGE_B`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L589) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L589) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_SKILLCHANGE_B_FB — [L601–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L601-L608)

`SNETPET_REQ_SKILLCHANGE_B_FB () : emFB(EMPET_REQ_CHANGESKILL_FB_FAIL), sSkillID(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L603) **call_expression** `NATIVEID_NULL()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L605) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L605) **sizeof_expression** `sizeof(*this)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L606) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_SKILLCHANGE_B_FB`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L607) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L607) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_ADD_SKILLFACT_B — [L621–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L621-L629)

`SNETPET_ADD_SKILLFACT_B () : sNATIVEID(NATIVEID_NULL()), emTYPE(SKILL::FOR_TYPE_SIZE), fMVAR(0.0f), fAge(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L622) **call_expression** `NATIVEID_NULL()`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L627) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L627) **sizeof_expression** `sizeof(*this)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L628) **assignment_expression** `nmg.nType = NET_MSG_PET_ADD_SKILLFACT_B`


### SNETPET_REMOVE_SKILLFACT_B — [L637–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L637-L641)

`SNETPET_REMOVE_SKILLFACT_B ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L639) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L639) **sizeof_expression** `sizeof(*this)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L640) **assignment_expression** `nmg.nType = NET_MSG_PET_REMOVE_SKILLFACT_B`


### SNETPET_REQ_GOTO — [L654–663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L654-L663)

`SNETPET_REQ_GOTO () : dwGUID(UINT_MAX), vCurPos(0,0,0), vTarPos(0,0,0), dwFlag(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L660) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L660) **sizeof_expression** `sizeof(*this)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L661) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_GOTO`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L662) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L662) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GOTO_FB — [L673–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L673-L680)

`SNETPET_REQ_GOTO_FB () : dwGUID(UINT_MAX), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L677) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L677) **sizeof_expression** `sizeof(*this)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L678) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_GOTO_FB`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L679) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L679) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_STOP — [L692–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L692-L701)

`SNETPET_REQ_STOP () : dwGUID(UINT_MAX), dwFlag(0), vPos(0,0,0), bStopAttack(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L698) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L698) **sizeof_expression** `sizeof(*this)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L699) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_STOP`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L700) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L700) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GETRIGHTOFITEM_A — [L712–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L712-L719)

`SNETPET_REQ_GETRIGHTOFITEM_A () : dwGUID(UINT_MAX), emSkill(EMPETSKILL_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L716) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L716) **sizeof_expression** `sizeof(*this)`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L717) **assignment_expression** `nmg.nType = NET_MSG_PET_GETRIGHTOFITEM_A`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L718) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L718) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GETRIGHTOFITEM_A_FB — [L731–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L731-L738)

`SNETPET_REQ_GETRIGHTOFITEM_A_FB () : wSum(0), emFB(EMPET_REQ_GETRIGHTOFITEM_FB_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L735) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L735) **sizeof_expression** `sizeof(*this)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L736) **assignment_expression** `nmg.nType = NET_MSG_PET_GETRIGHTOFITEM_A_FB`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L737) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L737) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GETRIGHTOFITEM_B — [L749–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L749-L756)

`SNETPET_REQ_GETRIGHTOFITEM_B () : dwGUID(UINT_MAX), emSkill(EMPETSKILL_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L753) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L753) **sizeof_expression** `sizeof(*this)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L754) **assignment_expression** `nmg.nType = NET_MSG_PET_GETRIGHTOFITEM_B`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L755) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L755) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GETRIGHTOFITEM_B_FB — [L768–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L768-L775)

`SNETPET_REQ_GETRIGHTOFITEM_B_FB () : wSum(0), emFB(EMPET_REQ_GETRIGHTOFITEM_FB_OK)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L772) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L772) **sizeof_expression** `sizeof(*this)`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L773) **assignment_expression** `nmg.nType = NET_MSG_PET_GETRIGHTOFITEM_B_FB`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L774) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L774) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_MSG_NOTENOUGHINVEN — [L783–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L783-L788)

`SNETPET_MSG_NOTENOUGHINVEN ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L785) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L785) **sizeof_expression** `sizeof(*this)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L786) **assignment_expression** `nmg.nType = NET_MSG_PET_NOTENOUGHINVEN`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L787) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L787) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GIVEFOOD — [L799–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L799-L807)

`SNETPET_REQ_GIVEFOOD () : wPosX(0), wPosY(0), emPetTYPE(PET_TYPE_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L804) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L804) **sizeof_expression** `sizeof(*this)`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L805) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_GIVEFOOD`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L806) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L806) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GIVEFOOD_FB — [L820–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L820-L829)

`SNETPET_REQ_GIVEFOOD_FB () : dwPetID(0), sNativeID(NATIVEID_NULL()), nFull(0), emFB(EMPET_REQ_GIVEFOOD_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L822) **call_expression** `NATIVEID_NULL()`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L826) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L826) **sizeof_expression** `sizeof(*this)`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L827) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_GIVEFOOD_FB`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L828) **binary_expression** `nmg.dwSize<=NET_DATA_BUFSIZE`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L828) **call_expression** `GASSERT(nmg.dwSize<=NET_DATA_BUFSIZE)`


### SNETPET_REQ_GETFULL_FROMDB_FB — [L850–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L850-L863)

`SNETPET_REQ_GETFULL_FROMDB_FB () : dwPetID(0), nFull(0), wPosX(0), wPosY(0), wCureVolume(0), bRatio(false), sNativeID(NATIVEID_NULL()), emFB(EMPET_REQ_GETFULL_FROMDB_FAIL), emType(PET_TYPE_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L857) **call_expression** `NATIVEID_NULL()`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L861) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L861) **sizeof_expression** `sizeof(*this)`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L862) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_GETFULL_FROMDB_FB`


### SNETPET_REQ_RENAME — [L874–881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L874-L881)

`SNETPET_REQ_RENAME () : wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L878) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L878) **sizeof_expression** `sizeof(*this)`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L879) **binary_expression** `PETNAMESIZE+1`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L879) **binary_expression** `sizeof(char)*(PETNAMESIZE+1)`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L879) **call_expression** `memset ( szName, 0, sizeof(char)*(PETNAMESIZE+1) )`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L879) **sizeof_expression** `sizeof(char)`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L880) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_RENAME`


### SNETPET_REQ_RENAME_FB — [L891–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L891-L897)

`SNETPET_REQ_RENAME_FB () : emFB(EMPET_REQ_RENAME_FB_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L894) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L894) **sizeof_expression** `sizeof(*this)`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L895) **binary_expression** `PETNAMESIZE+1`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L895) **binary_expression** `sizeof(char)*(PETNAMESIZE+1)`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L895) **call_expression** `memset ( szName, 0, sizeof(char)*(PETNAMESIZE+1) )`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L895) **sizeof_expression** `sizeof(char)`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L896) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_RENAME_FB`


### SNETPET_REQ_RENAME_FROMDB_FB — [L912–922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L912-L922)

`SNETPET_REQ_RENAME_FROMDB_FB () : emFB(EMPET_REQ_RENAME_FB_FB_FAIL), wPosX(0), wPosY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L917) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L917) **sizeof_expression** `sizeof(*this)`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L918) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_RENAME_FROMDB_FB`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L920) **binary_expression** `PETNAMESIZE+1`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L920) **binary_expression** `sizeof(char)*(PETNAMESIZE+1)`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L920) **call_expression** `memset( szName, 0, sizeof(char)*(PETNAMESIZE+1) )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L920) **sizeof_expression** `sizeof(char)`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L921) **binary_expression** `NET_DATA_BUFSIZE-EMMSG_SIZE`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L921) **call_expression** `memset( m_cBUFFER, 0, NET_DATA_BUFSIZE-EMMSG_SIZE )`


### SNETPET_REQ_CHANGE_COLOR — [L933–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L933-L940)

`SNETPET_REQ_CHANGE_COLOR () : wPosX(0), wPosY(0), wColor(-1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L938) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L938) **sizeof_expression** `sizeof(*this)`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L939) **assignment_expression** `nmg.nType = NET_MSG_PET_REQ_CHANGE_COLOR`


### SNETPET_REQ_CHANGE_COLOR_FB — [L951–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L951-L957)

`SNETPET_REQ_CHANGE_COLOR_FB () : wColor(-1), emFB(EMPET_REQ_STYLECOLOR_CHANGE_FB_FAIL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L955) **assignment_expression** `nmg.dwSize = sizeof(*this)`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLContrlPetMsg.h#L955) **sizeof_expression** `sizeof(*this)`
