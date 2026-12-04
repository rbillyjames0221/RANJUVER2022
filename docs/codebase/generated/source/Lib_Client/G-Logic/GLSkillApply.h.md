# RanSource/Lib_Client/G-Logic/GLSkillApply.h

Source: [RanSource/Lib_Client/G-Logic/GLSkillApply.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h)

- Encoding: `cp949`; lines: 518
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L7) `../../Lib_Engine/Common/BaseStream.h` — relative-casefold: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L9) `../../Lib_Engine/Common/StringFile.h` — relative-exact: [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L10) `../../Lib_Engine/Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L11) `../../Lib_Engine/Common/STRINGUTILS.h` — relative-casefold: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L12) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L13) `./GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L15) `./GLSkillDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSkillDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillDefine.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L2-L3) **preproc_def** `#define GLSKILL_APPLY_H_`
- [L19–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L19-L65) **enum_specifier** `EMTYPES`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L21) **enumerator** `EMFOR_HP = 0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L22) **enumerator** `EMFOR_MP = 1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L23) **enumerator** `EMFOR_SP = 2`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L25) **enumerator** `EMFOR_VARHP = 3`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L26) **enumerator** `EMFOR_VARMP = 4`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L27) **enumerator** `EMFOR_VARSP = 5`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L29) **enumerator** `EMFOR_DEFENSE = 6`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L30) **enumerator** `EMFOR_CURE = 7`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L32) **enumerator** `EMFOR_HITRATE = 8`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L33) **enumerator** `EMFOR_AVOIDRATE = 9`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L35) **enumerator** `EMFOR_VARAP = 10`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L37) **enumerator** `EMFOR_VARDAMAGE = 11`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L38) **enumerator** `EMFOR_VARDEFENSE = 12`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L40) **enumerator** `EMFOR_PA = 13`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L41) **enumerator** `EMFOR_SA = 14`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L42) **enumerator** `EMFOR_MA = 15`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L44) **enumerator** `EMFOR_HP_RATE = 16`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L45) **enumerator** `EMFOR_MP_RATE = 17`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L46) **enumerator** `EMFOR_SP_RATE = 18`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L48) **enumerator** `EMFOR_PET_GETALLITEMS = 19`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L49) **enumerator** `EMFOR_PET_GETRAREITEMS = 20`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L50) **enumerator** `EMFOR_PET_GETPOTIONS = 21`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L51) **enumerator** `EMFOR_PET_GETMONEY = 22`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L52) **enumerator** `EMFOR_PET_GETSTONE = 23`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L53) **enumerator** `EMFOR_PET_HEAL = 24`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L54) **enumerator** `EMFOR_PET_SUPPROT = 25`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L55) **enumerator** `EMFOR_PET_BACKUP_ATK = 26`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L56) **enumerator** `EMFOR_PET_BACKUP_DEF = 27`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L57) **enumerator** `EMFOR_PET_AUTOMEDISON = 28`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L58) **enumerator** `EMFOR_PET_PROTECTITEMS = 29`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L60) **enumerator** `EMFOR_RESIST = 30`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L62) **enumerator** `EMFOR_SUMMONTIME = 31`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L64) **enumerator** `FOR_TYPE_SIZE = 32`
- [L67–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L67-L79) **struct_specifier** `SSTATE_BLOW`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L69) **field_declaration** `float fRATE;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L70) **field_declaration** `float fVAR1;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L71) **field_declaration** `float fVAR2;`
- [L81–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L81-L93) **struct_specifier** `SSPEC_100`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L83) **field_declaration** `float fVAR1;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L84) **field_declaration** `float fVAR2;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L85) **field_declaration** `DWORD dwFLAG;`
- [L95–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L95-L109) **struct_specifier** `SSPEC_108`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L97) **field_declaration** `float fVAR1;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L98) **field_declaration** `float fVAR2;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L99) **field_declaration** `DWORD dwFLAG;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L100) **field_declaration** `SNATIVEID dwNativeID;`
- [L111–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L111-L148) **struct_specifier** `SSPEC`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L113) **field_declaration** `float fVAR1;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L114) **field_declaration** `float fVAR2;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L115) **field_declaration** `float fVAR3;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L116) **field_declaration** `float fVAR4;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L117) **field_declaration** `DWORD dwFLAG;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L118) **field_declaration** `SNATIVEID dwNativeID;`
- [L150–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L150-L166) **struct_specifier** `CDATA_LVL_100`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L152) **field_declaration** `float fDELAYTIME;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L153) **field_declaration** `float fLIFE;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L154) **field_declaration** `WORD wAPPLYRANGE;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L155) **field_declaration** `WORD wAPPLYNUM;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L156) **field_declaration** `WORD wAPPLYANGLE;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L157) **field_declaration** `WORD wPIERCENUM;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L158) **field_declaration** `float fBASIC_VAR;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L159) **field_declaration** `WORD wUSE_ARROWNUM;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L160) **field_declaration** `WORD wUSE_HP;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L161) **field_declaration** `WORD wUSE_MP;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L162) **field_declaration** `WORD wUSE_SP;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L163) **field_declaration** `WORD wUSE_HP_PTY;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L164) **field_declaration** `WORD wUSE_MP_PTY;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L165) **field_declaration** `WORD wUSE_SP_PTY;`
- [L168–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L168-L187) **struct_specifier** `CDATA_LVL_101`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L170) **field_declaration** `float fDELAYTIME;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L171) **field_declaration** `float fLIFE;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L172) **field_declaration** `WORD wAPPLYRANGE;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L173) **field_declaration** `WORD wAPPLYNUM;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L174) **field_declaration** `WORD wAPPLYANGLE;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L175) **field_declaration** `WORD wPIERCENUM;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L176) **field_declaration** `WORD wTARNUM;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L177) **field_declaration** `float fBASIC_VAR;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L178) **field_declaration** `WORD wUSE_ARROWNUM;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L179) **field_declaration** `WORD wUSE_CHARMNUM;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L180) **field_declaration** `WORD wUSE_EXP;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L181) **field_declaration** `WORD wUSE_HP;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L182) **field_declaration** `WORD wUSE_MP;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L183) **field_declaration** `WORD wUSE_SP;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L184) **field_declaration** `WORD wUSE_HP_PTY;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L185) **field_declaration** `WORD wUSE_MP_PTY;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L186) **field_declaration** `WORD wUSE_SP_PTY;`
- [L189–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L189-L210) **struct_specifier** `CDATA_LVL_102`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L191) **field_declaration** `float fDELAYTIME;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L192) **field_declaration** `float fLIFE;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L193) **field_declaration** `WORD wAPPLYRANGE;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L194) **field_declaration** `WORD wAPPLYNUM;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L195) **field_declaration** `WORD wAPPLYANGLE;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L196) **field_declaration** `WORD wPIERCENUM;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L197) **field_declaration** `WORD wTARNUM;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L198) **field_declaration** `float fBASIC_VAR;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L199) **field_declaration** `WORD wUSE_ARROWNUM;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L200) **field_declaration** `WORD wUSE_CHARMNUM;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L201) **field_declaration** `WORD wUSE_BULLETNUM;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L202) **field_declaration** `WORD wUSE_EXP;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L203) **field_declaration** `WORD wUSE_HP;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L204) **field_declaration** `WORD wUSE_MP;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L205) **field_declaration** `WORD wUSE_SP;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L206) **field_declaration** `WORD wUSE_CP;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L207) **field_declaration** `WORD wUSE_HP_PTY;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L208) **field_declaration** `WORD wUSE_MP_PTY;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L209) **field_declaration** `WORD wUSE_SP_PTY;`
- [L213–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L213-L263) **struct_specifier** `CDATA_LVL`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L215) **field_declaration** `float fDELAYTIME;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L216) **field_declaration** `float fLIFE;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L217) **field_declaration** `WORD wAPPLYRANGE;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L218) **field_declaration** `WORD wAPPLYNUM;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L219) **field_declaration** `WORD wAPPLYANGLE;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L220) **field_declaration** `WORD wPIERCENUM;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L221) **field_declaration** `WORD wTARNUM;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L222) **field_declaration** `float fBASIC_VAR;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L223) **field_declaration** `WORD wUSE_ARROWNUM;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L224) **field_declaration** `WORD wUSE_CHARMNUM;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L225) **field_declaration** `WORD wUSE_BULLETNUM;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L226) **field_declaration** `WORD wUSE_EXP;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L227) **field_declaration** `WORD wUSE_HP;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L228) **field_declaration** `WORD wUSE_MP;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L229) **field_declaration** `WORD wUSE_SP;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L230) **field_declaration** `WORD wUSE_CP;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L231) **field_declaration** `DWORD dwDATA;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L232) **field_declaration** `WORD wUSE_HP_PTY;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L233) **field_declaration** `WORD wUSE_MP_PTY;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L234) **field_declaration** `WORD wUSE_SP_PTY;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L236) **field_declaration** `void Assign ( CDATA_LVL_100 &sOldData );`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L237) **field_declaration** `void Assign ( CDATA_LVL_101 &sOldData );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L238) **field_declaration** `void Assign ( CDATA_LVL_102 &sOldData );`
- [L265–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L265-L276) **struct_specifier** `SIMPACTS_108`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L267) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L268) **field_declaration** `float fADDON_VAR[MAX_LEVEL];`
- [L278–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L278-L289) **struct_specifier** `SSPECS_108`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L280) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L281) **field_declaration** `SKILL::SSPEC_108 sSPEC[MAX_LEVEL];`
- [L291–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L291-L317) **struct_specifier** `SIMPACTS`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L293) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L294) **field_declaration** `float fADDON_VAR[MAX_LEVEL];`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L295) **field_declaration** `float fADDON_VAR2[MAX_LEVEL];`
- [L319–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L319-L338) **struct_specifier** `SSPECS`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L321) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L322) **field_declaration** `SKILL::SSPEC sSPEC[MAX_LEVEL];`
- [L341–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L341-L360) **struct_specifier** `SAPPLY_100`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L344) **field_declaration** `SKILL::EMTYPES emBASIC_TYPE;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L345) **field_declaration** `EMELEMENT emELEMENT;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L346) **field_declaration** `DWORD dwCUREFLAG;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L347) **field_declaration** `SKILL::CDATA_LVL_100 sDATA_LVL[MAX_LEVEL];`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L350) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L351) **field_declaration** `float fADDON_VAR[MAX_LEVEL];`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L354) **field_declaration** `EMSTATE_BLOW emSTATE_BLOW;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L355) **field_declaration** `SKILL::SSTATE_BLOW sSTATE_BLOW[MAX_LEVEL];`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L358) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L359) **field_declaration** `SKILL::SSPEC_100 sSPEC[MAX_LEVEL];`
- [L362–381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L362-L381) **struct_specifier** `SAPPLY_101`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L365) **field_declaration** `SKILL::EMTYPES emBASIC_TYPE;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L366) **field_declaration** `EMELEMENT emELEMENT;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L367) **field_declaration** `DWORD dwCUREFLAG;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L368) **field_declaration** `SKILL::CDATA_LVL_101 sDATA_LVL[MAX_LEVEL];`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L371) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L372) **field_declaration** `float fADDON_VAR[MAX_LEVEL];`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L375) **field_declaration** `EMSTATE_BLOW emSTATE_BLOW;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L376) **field_declaration** `SKILL::SSTATE_BLOW sSTATE_BLOW[MAX_LEVEL];`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L379) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L380) **field_declaration** `SKILL::SSPEC_100 sSPEC[MAX_LEVEL];`
- [L383–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L383-L402) **struct_specifier** `SAPPLY_102`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L386) **field_declaration** `SKILL::EMTYPES emBASIC_TYPE;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L387) **field_declaration** `EMELEMENT emELEMENT;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L388) **field_declaration** `DWORD dwCUREFLAG;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L389) **field_declaration** `SKILL::CDATA_LVL_101 sDATA_LVL[MAX_LEVEL];`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L392) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L393) **field_declaration** `float fADDON_VAR[MAX_LEVEL];`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L396) **field_declaration** `EMSTATE_BLOW emSTATE_BLOW;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L397) **field_declaration** `SKILL::SSTATE_BLOW sSTATE_BLOW[MAX_LEVEL];`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L400) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L401) **field_declaration** `SKILL::SSPEC_100 sSPEC[MAX_LEVEL];`
- [L404–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L404-L423) **struct_specifier** `SAPPLY_103`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L407) **field_declaration** `SKILL::EMTYPES emBASIC_TYPE;`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L408) **field_declaration** `EMELEMENT emELEMENT;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L409) **field_declaration** `DWORD dwCUREFLAG;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L410) **field_declaration** `SKILL::CDATA_LVL_101 sDATA_LVL[MAX_LEVEL];`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L413) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L414) **field_declaration** `float fADDON_VAR[MAX_LEVEL];`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L417) **field_declaration** `EMSTATE_BLOW emSTATE_BLOW;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L418) **field_declaration** `SKILL::SSTATE_BLOW sSTATE_BLOW[MAX_LEVEL];`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L421) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L422) **field_declaration** `SKILL::SSPEC_108 sSPEC[MAX_LEVEL];`
- [L425–451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L425-L451) **struct_specifier** `SAPPLY_200`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L428) **field_declaration** `SKILL::EMTYPES emBASIC_TYPE;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L429) **field_declaration** `EMELEMENT emELEMENT;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L430) **field_declaration** `DWORD dwCUREFLAG;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L431) **field_declaration** `SKILL::CDATA_LVL_101 sDATA_LVL[MAX_LEVEL];`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L433) **field_declaration** `EMSTATE_BLOW emSTATE_BLOW;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L434) **field_declaration** `SKILL::SSTATE_BLOW sSTATE_BLOW[MAX_LEVEL];`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L436) **field_declaration** `SKILL::SIMPACTS_108 sImpacts[MAX_IMPACT];`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L437) **field_declaration** `SKILL::SSPECS_108 sSpecs[MAX_SPEC];`
- [L453–508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L453-L508) **struct_specifier** `SAPPLY`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L455) **enumerator** `VERSION = 0x0202`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L458) **field_declaration** `SKILL::EMTYPES emBASIC_TYPE;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L459) **field_declaration** `EMELEMENT emELEMENT;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L460) **field_declaration** `SKILL::CDATA_LVL sDATA_LVL[MAX_LEVEL];`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L461) **field_declaration** `DWORD dwCUREFLAG;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L463) **field_declaration** `EMSTATE_BLOW emSTATE_BLOW;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L464) **field_declaration** `SKILL::SSTATE_BLOW sSTATE_BLOW[MAX_LEVEL];`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L466) **field_declaration** `SKILL::SIMPACTS sImpacts[MAX_IMPACT];`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L467) **field_declaration** `SKILL::SSPECS sSpecs[MAX_SPEC];`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L469) **field_declaration** `DWORD dwUnknownData;`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L485) **field_declaration** `void Assign ( SAPPLY_100 &sOldData );`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L486) **field_declaration** `void Assign ( SAPPLY_101 &sOldData );`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L487) **field_declaration** `void Assign ( SAPPLY_102 &sOldData );`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L488) **field_declaration** `void Assign ( SAPPLY_103 &sOldData );`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L489) **field_declaration** `void Assign ( SAPPLY_200 &sOldData );`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L491) **field_declaration** `BOOL LOAD_0106 ( basestream &SFile );`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L492) **field_declaration** `BOOL LOAD_0107 ( basestream &SFile );`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L493) **field_declaration** `BOOL LOAD_0108 ( basestream &SFile );`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L494) **field_declaration** `BOOL LOAD_0109 ( basestream &SFile );`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L495) **field_declaration** `BOOL LOAD_0110 ( basestream &SFile );`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L497) **field_declaration** `BOOL LOAD_0201 ( basestream &SFile );`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L499) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L500) **field_declaration** `BOOL SAVE ( CSerialFile &SFile );`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L502) **field_declaration** `static VOID SaveCsvHead ( std::fstream &SFile );`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L503) **field_declaration** `VOID SaveCsv ( std::fstream &SFile );`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L504) **field_declaration** `VOID LoadCsv ( CStringArray &StrArray, int &iCsvCur );`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L506) **field_declaration** `BOOL IsImpact( EMIMPACT_ADDON emImpact );`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L507) **field_declaration** `BOOL IsSpec( EMSPEC_ADDON emSpec );`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L513) **declaration** `extern std::string SKILL_TYPES[SKILL::FOR_TYPE_SIZE];`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L514) **declaration** `extern float SKILL_TYPES_SCALE[SKILL::FOR_TYPE_SIZE];`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L1) `#ifndef GLSKILL_APPLY_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L2) `#define GLSKILL_APPLY_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L6) `#endif`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L518) `#endif`

## Function list
- [L73–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L73-L78) `SSTATE_BLOW () : fRATE(0.0f), fVAR1(0.0f), fVAR2(0.0f)` → [`SSTATE_BLOW`](../../../symbols/03.md#sym-03b3ad4d78e69152208106cc04b1fc2d8a01db75)
- [L87–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L87-L92) `SSPEC_100 () : fVAR1(0.0f), fVAR2(0.0f), dwFLAG(NULL)` → [`SSPEC_100`](../../../symbols/5f.md#sym-5f892435de032b83bd927b13a33e6f9b52b5fe63)
- [L102–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L102-L108) `SSPEC_108 () : fVAR1(0.0f), fVAR2(0.0f), dwFLAG(NULL), dwNativeID(NATIVEID_NULL())` → [`SSPEC_108`](../../../symbols/45.md#sym-45fad09f1313413ef36211fbb4c52a5e4a279aed)
- [L120–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L120-L128) `SSPEC () : fVAR1(0.0f), fVAR2(0.0f), fVAR3(1.0f), fVAR4(1.0f), dwFLAG(NULL), dwNativeID(NATIVEID_NULL())` → [`SSPEC`](../../../symbols/15.md#sym-153940514e4ea7e2e6e07a29a761c7736a5641b6)
- [L130–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L130-L137) `void Assign( SSPEC_100 &sOldData )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L139–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L139-L147) `void Assign( SSPEC_108 &sOldData )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L240–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L240-L262) `CDATA_LVL (void) : fDELAYTIME(0.0f), fLIFE(0.0f), wAPPLYRANGE(0), wAPPLYNUM(1), wAPPLYANGLE(0), wPIERCENUM(1), wTARNUM(1), fBASIC_VAR(0.0f), wUSE_ARROWNUM(0), wUSE_CHARMNUM(0), wUSE_BULLETNUM(0), wUSE_EXP(0), wUSE_HP(0), wUSE_MP(0), wUSE_SP(0), wUSE_CP(0), dwDATA(0), wUSE_HP_PTY(0), wUSE_MP_PTY(0), wUSE_SP_PTY(0)` → [`CDATA_LVL`](../../../symbols/bf.md#sym-bf30c811691bb9c728836eb3e558d1b2dac2dc07)
- [L270–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L270-L275) `SIMPACTS_108() : emADDON(EMIMPACTA_NONE)` → [`SIMPACTS_108`](../../../symbols/d4.md#sym-d43e3c790cb7de92b2befe4c9ee28aa3ae37a12e)
- [L283–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L283-L288) `SSPECS_108() : emSPEC(EMSPECA_NULL)` → [`SSPECS_108`](../../../symbols/13.md#sym-1381e14d902f9c3a4784d996c09bee4245a2a23e)
- [L297–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L297-L305) `SIMPACTS() : emADDON(EMIMPACTA_NONE)` → [`SIMPACTS`](../../../symbols/bb.md#sym-bb58dd5a5d2302cc0f6faa612af2eec035cd6c00)
- [L307–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L307-L316) `void Assign ( SIMPACTS_108 &sOldData )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L324–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L324-L329) `SSPECS() : emSPEC(EMSPECA_NULL)` → [`SSPECS`](../../../symbols/ea.md#sym-eae2a1f286105a1a4283137d4bb75db18fc511db)
- [L331–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L331-L337) `void Assign ( SSPECS_108 &sOldData )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L439–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L439-L450) `SAPPLY_200 (void) : emBASIC_TYPE(EMFOR_HP), emELEMENT(EMELEMENT_SPIRIT), dwCUREFLAG(NULL), emSTATE_BLOW(EMBLOW_NONE)` → [`SAPPLY_200`](../../../symbols/bb.md#sym-bbf84598017cb19be921cff62756b790427cad16)
- [L471–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L471-L483) `SAPPLY (void) : emBASIC_TYPE(EMFOR_HP), emELEMENT(EMELEMENT_SPIRIT), dwCUREFLAG(NULL), emSTATE_BLOW(EMBLOW_NONE), dwUnknownData(0)` → [`SAPPLY`](../../../symbols/3b.md#sym-3bc7ca1ef05c644c4aa1ab180b33457f0aa3d549)
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L515) `inline bool IsSKILL_PER ( SKILL::EMTYPES emTYPE )` → [`IsSKILL_PER`](../../../symbols/5c.md#sym-5c0816faca776b52e362eca0729e20632e15a72d)

### SSTATE_BLOW — [L73–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L73-L78)

`SSTATE_BLOW () : fRATE(0.0f), fVAR1(0.0f), fVAR2(0.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SSPEC_100 — [L87–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L87-L92)

`SSPEC_100 () : fVAR1(0.0f), fVAR2(0.0f), dwFLAG(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SSPEC_108 — [L102–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L102-L108)

`SSPEC_108 () : fVAR1(0.0f), fVAR2(0.0f), dwFLAG(NULL), dwNativeID(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L106) **call_expression** `NATIVEID_NULL()`

### SSPEC — [L120–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L120-L128)

`SSPEC () : fVAR1(0.0f), fVAR2(0.0f), fVAR3(1.0f), fVAR4(1.0f), dwFLAG(NULL), dwNativeID(NATIVEID_NULL())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L126) **call_expression** `NATIVEID_NULL()`

### Assign — [L130–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L130-L137)

`void Assign( SSPEC_100 &sOldData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L132) **assignment_expression** `fVAR1 = sOldData.fVAR1`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L133) **assignment_expression** `fVAR2 = sOldData.fVAR2`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L134) **assignment_expression** `fVAR3 = 1.0f`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L135) **assignment_expression** `fVAR4 = 1.0f`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L136) **assignment_expression** `dwFLAG = sOldData.dwFLAG`

### Assign — [L139–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L139-L147)

`void Assign( SSPEC_108 &sOldData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L141) **assignment_expression** `fVAR1 = sOldData.fVAR1`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L142) **assignment_expression** `fVAR2 = sOldData.fVAR2`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L143) **assignment_expression** `fVAR3 = 1.0f`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L144) **assignment_expression** `fVAR4 = 1.0f`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L145) **assignment_expression** `dwFLAG = sOldData.dwFLAG`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L146) **assignment_expression** `dwNativeID = sOldData.dwNativeID`

### CDATA_LVL — [L240–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L240-L262)

`CDATA_LVL (void) : fDELAYTIME(0.0f), fLIFE(0.0f), wAPPLYRANGE(0), wAPPLYNUM(1), wAPPLYANGLE(0), wPIERCENUM(1), wTARNUM(1), fBASIC_VAR(0.0f), wUSE_ARROWNUM(0), wUSE_CHARMNUM(0), wUSE_BULLETNUM(0), wUSE_EXP(0), wUSE_HP(0), wUSE_MP(0), wUSE_SP(0), wUSE_CP(0), dwDATA(0), wUSE_HP_PTY(0), wUSE_MP_PTY(0), wUSE_SP_PTY(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SIMPACTS_108 — [L270–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L270-L275)

`SIMPACTS_108() : emADDON(EMIMPACTA_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L273) **binary_expression** `i<MAX_LEVEL`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L273) **for_statement** `for ( int i=0; i<MAX_LEVEL; ++i )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L273) **init_declarator** `i=0`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L273) **update_expression** `++i`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L274) **assignment_expression** `fADDON_VAR[i] = 0`

### SSPECS_108 — [L283–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L283-L288)

`SSPECS_108() : emSPEC(EMSPECA_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L286) **binary_expression** `i<MAX_LEVEL`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L286) **for_statement** `for ( int i=0; i<MAX_LEVEL; ++i )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L286) **init_declarator** `i=0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L286) **update_expression** `++i`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L287) **assignment_expression** `sSPEC[i] = SKILL::SSPEC_108()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L287) **call_expression** `SKILL::SSPEC_108()`

### SIMPACTS — [L297–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L297-L305)

`SIMPACTS() : emADDON(EMIMPACTA_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L300) **binary_expression** `i<MAX_LEVEL`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L300) **for_statement** `for ( int i=0; i<MAX_LEVEL; ++i )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L300) **init_declarator** `i=0`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L300) **update_expression** `++i`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L302) **assignment_expression** `fADDON_VAR[i] = 0.0f`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L303) **assignment_expression** `fADDON_VAR2[i] = 1.0f`

### Assign — [L307–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L307-L316)

`void Assign ( SIMPACTS_108 &sOldData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L309) **assignment_expression** `emADDON = sOldData.emADDON`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L311) **binary_expression** `i<MAX_LEVEL`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L311) **for_statement** `for ( int i=0; i<MAX_LEVEL; ++i )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L311) **init_declarator** `i=0`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L311) **update_expression** `++i`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L313) **assignment_expression** `fADDON_VAR[i] = sOldData.fADDON_VAR[i]`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L314) **assignment_expression** `fADDON_VAR2[i] = 1.0f`

### SSPECS — [L324–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L324-L329)

`SSPECS() : emSPEC(EMSPECA_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L327) **binary_expression** `i<MAX_LEVEL`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L327) **for_statement** `for ( int i=0; i<MAX_LEVEL; ++i )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L327) **init_declarator** `i=0`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L327) **update_expression** `++i`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L328) **assignment_expression** `sSPEC[i] = SKILL::SSPEC()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L328) **call_expression** `SKILL::SSPEC()`

### Assign — [L331–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L331-L337)

`void Assign ( SSPECS_108 &sOldData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L333) **assignment_expression** `emSPEC = sOldData.emSPEC`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L335) **binary_expression** `i<MAX_LEVEL`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L335) **for_statement** `for ( int i=0; i<MAX_LEVEL; ++i )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L335) **init_declarator** `i=0`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L335) **update_expression** `++i`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L336) **call_expression** `sSPEC[i].Assign( sOldData.sSPEC[i] )`

### SAPPLY_200 — [L439–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L439-L450)

`SAPPLY_200 (void) : emBASIC_TYPE(EMFOR_HP), emELEMENT(EMELEMENT_SPIRIT), dwCUREFLAG(NULL), emSTATE_BLOW(EMBLOW_NONE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L445) **binary_expression** `i<MAX_IMPACT`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L445) **for_statement** `for ( int i=0; i<MAX_IMPACT; ++i )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L445) **init_declarator** `i=0`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L445) **update_expression** `++i`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L446) **assignment_expression** `sImpacts[i] = SKILL::SIMPACTS_108()`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L446) **call_expression** `SKILL::SIMPACTS_108()`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L448) **binary_expression** `i<MAX_SPEC`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L448) **for_statement** `for ( int i=0; i<MAX_SPEC; ++i )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L448) **init_declarator** `i=0`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L448) **update_expression** `++i`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L449) **assignment_expression** `sSpecs[i] = SKILL::SSPECS_108()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L449) **call_expression** `SKILL::SSPECS_108()`

### SAPPLY — [L471–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L471-L483)

`SAPPLY (void) : emBASIC_TYPE(EMFOR_HP), emELEMENT(EMELEMENT_SPIRIT), dwCUREFLAG(NULL), emSTATE_BLOW(EMBLOW_NONE), dwUnknownData(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L478) **binary_expression** `i<MAX_IMPACT`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L478) **for_statement** `for ( int i=0; i<MAX_IMPACT; ++i )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L478) **init_declarator** `i=0`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L478) **update_expression** `++i`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L479) **assignment_expression** `sImpacts[i] = SKILL::SIMPACTS()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L479) **call_expression** `SKILL::SIMPACTS()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L481) **binary_expression** `i<MAX_SPEC`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L481) **for_statement** `for ( int i=0; i<MAX_SPEC; ++i )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L481) **init_declarator** `i=0`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L481) **update_expression** `++i`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L482) **assignment_expression** `sSpecs[i] = SKILL::SSPECS()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L482) **call_expression** `SKILL::SSPECS()`

### IsSKILL_PER — [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L515)

`inline bool IsSKILL_PER ( SKILL::EMTYPES emTYPE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L515) **binary_expression** `SKILL_TYPES_SCALE[emTYPE]==100.0f`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L515) **return_statement** `return SKILL_TYPES_SCALE[emTYPE]==100.0f;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L336)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L106), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L126)
- [`SIMPACTS`](../../../symbols/bb.md#sym-bb58dd5a5d2302cc0f6faa612af2eec035cd6c00): [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L479)
- [`SIMPACTS_108`](../../../symbols/d4.md#sym-d43e3c790cb7de92b2befe4c9ee28aa3ae37a12e): [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L446)
- [`SSPEC`](../../../symbols/15.md#sym-153940514e4ea7e2e6e07a29a761c7736a5641b6): [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L328)
- [`SSPECS`](../../../symbols/ea.md#sym-eae2a1f286105a1a4283137d4bb75db18fc511db): [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L482)
- [`SSPECS_108`](../../../symbols/13.md#sym-1381e14d902f9c3a4784d996c09bee4245a2a23e): [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L449)
- [`SSPEC_108`](../../../symbols/45.md#sym-45fad09f1313413ef36211fbb4c52a5e4a279aed): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L287)

## Lexical fallback (review macro or parser coverage)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L21) `EMFOR_HP = 0,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L22) `EMFOR_MP = 1,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L23) `EMFOR_SP = 2,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L25) `EMFOR_VARHP = 3,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L26) `EMFOR_VARMP = 4,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L27) `EMFOR_VARSP = 5,`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L29) `EMFOR_DEFENSE = 6,`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L30) `EMFOR_CURE = 7,`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L32) `EMFOR_HITRATE = 8,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L33) `EMFOR_AVOIDRATE = 9,`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L35) `EMFOR_VARAP = 10,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L37) `EMFOR_VARDAMAGE = 11,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L38) `EMFOR_VARDEFENSE = 12,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L40) `EMFOR_PA = 13,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L41) `EMFOR_SA = 14,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L42) `EMFOR_MA = 15,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L44) `EMFOR_HP_RATE = 16,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L45) `EMFOR_MP_RATE = 17,`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L46) `EMFOR_SP_RATE = 18,`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L48) `EMFOR_PET_GETALLITEMS = 19,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L49) `EMFOR_PET_GETRAREITEMS = 20,`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L50) `EMFOR_PET_GETPOTIONS = 21,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L51) `EMFOR_PET_GETMONEY = 22,`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L52) `EMFOR_PET_GETSTONE = 23,`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L53) `EMFOR_PET_HEAL = 24,`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L54) `EMFOR_PET_SUPPROT = 25,`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L55) `EMFOR_PET_BACKUP_ATK = 26,`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L56) `EMFOR_PET_BACKUP_DEF = 27,`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L57) `EMFOR_PET_AUTOMEDISON = 28,`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L58) `EMFOR_PET_PROTECTITEMS = 29,`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L60) `EMFOR_RESIST = 30,`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L62) `EMFOR_SUMMONTIME = 31,`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L64) `FOR_TYPE_SIZE = 32`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillApply.h#L455) `enum { VERSION = 0x0202, };`
