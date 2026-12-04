# RanSource/Lib_Client/G-Logic/GLSkillExData.h

Source: [RanSource/Lib_Client/G-Logic/GLSkillExData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h)

- Encoding: `cp949`; lines: 626
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L7) `../../Lib_Engine/Common/BaseStream.h` — relative-casefold: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L9) `../../Lib_Engine/Common/StringFile.h` — relative-exact: [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L10) `../../Lib_Engine/Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L11) `../../Lib_Engine/Common/STRINGUTILS.h` — relative-casefold: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L12) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L13) `../../Lib_Engine/Meshs/DxAniKeys.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxAniKeys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniKeys.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L15) `./GLSkillDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSkillDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillDefine.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L16) `./GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L2-L3) **preproc_def** `#define GLSKILL_EXDATA_H_`
- [L20–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L20-L29) **enum_specifier** `EMEFFECTIME`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L22) **enumerator** `EMTIME_FIRST = 0`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L23) **enumerator** `EMTIME_IMPACT = 1`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L24) **enumerator** `EMTIME_TARG_OVR = 2`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L25) **enumerator** `EMTIME_PASSIVE = 3`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L26) **enumerator** `EMTIME_REV01 = 4`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L27) **enumerator** `EMTIME_EFFECT_ACTIVATED = 5`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L28) **enumerator** `EMTIME_NSIZE = 6`
- [L31–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L31-L37) **enum_specifier** `EMEFFECTPOS`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L33) **enumerator** `EMPOS_GROUND = 0`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L34) **enumerator** `EMPOS_STRIKE = 1`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L36) **enumerator** `EMPOS_NSIZE = 2`
- [L39–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L39-L66) **struct_specifier** `SEXT_DATA_100`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L41) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L42) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L44) **field_declaration** `EMEFFECTIME emTARG;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L45) **field_declaration** `char szTARG[MAX_SZFILE];`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L47) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L48) **field_declaration** `char szSELFZONE01[MAX_SZFILE];`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L50) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L51) **field_declaration** `char szTARGZONE01[MAX_SZFILE];`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L52) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L53) **field_declaration** `char szTARGZONE02[MAX_SZFILE];`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L55) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L56) **field_declaration** `char szSELFBODY[MAX_SZFILE];`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L57) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L58) **field_declaration** `char szTARGBODY01[MAX_SZFILE];`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L59) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L60) **field_declaration** `char szTARGBODY02[MAX_SZFILE];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L62) **field_declaration** `SNATIVEID sICONINDEX;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L63) **field_declaration** `char szICONFILE[MAX_SZFILE];`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L65) **field_declaration** `char szCOMMENTS[MAX_SZCOMMENT];`
- [L68–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L68-L99) **struct_specifier** `SEXT_DATA_101`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L70) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L71) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L73) **field_declaration** `EMEFFECTIME emTARG;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L74) **field_declaration** `char szTARG[MAX_SZFILE];`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L76) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L77) **field_declaration** `char szSELFZONE01[MAX_SZFILE];`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L79) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L80) **field_declaration** `char szSELFZONE02[MAX_SZFILE];`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L82) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L83) **field_declaration** `char szTARGZONE01[MAX_SZFILE];`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L85) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L86) **field_declaration** `char szTARGZONE02[MAX_SZFILE];`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L88) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L89) **field_declaration** `char szSELFBODY[MAX_SZFILE];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L90) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L91) **field_declaration** `char szTARGBODY01[MAX_SZFILE];`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L92) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L93) **field_declaration** `char szTARGBODY02[MAX_SZFILE];`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L95) **field_declaration** `SNATIVEID sICONINDEX;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L96) **field_declaration** `char szICONFILE[MAX_SZFILE];`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L98) **field_declaration** `char szCOMMENTS[MAX_SZCOMMENT];`
- [L101–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L101-L138) **struct_specifier** `SEXT_DATA_102`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L103) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L104) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L106) **field_declaration** `EMEFFECTIME emTARG;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L107) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L108) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L109) **field_declaration** `char szTARG[MAX_SZFILE];`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L111) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L112) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L113) **field_declaration** `char szSELFZONE01[MAX_SZFILE];`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L115) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L116) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L117) **field_declaration** `char szSELFZONE02[MAX_SZFILE];`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L119) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L120) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L121) **field_declaration** `char szTARGZONE01[MAX_SZFILE];`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L123) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L124) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L125) **field_declaration** `char szTARGZONE02[MAX_SZFILE];`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L127) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L128) **field_declaration** `char szSELFBODY[MAX_SZFILE];`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L129) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L130) **field_declaration** `char szTARGBODY01[MAX_SZFILE];`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L131) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L132) **field_declaration** `char szTARGBODY02[MAX_SZFILE];`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L134) **field_declaration** `SNATIVEID sICONINDEX;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L135) **field_declaration** `char szICONFILE[MAX_SZFILE];`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L137) **field_declaration** `char szCOMMENTS[MAX_SZCOMMENT];`
- [L140–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L140-L183) **struct_specifier** `SEXT_DATA_103`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L142) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L143) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L145) **field_declaration** `EMEFFECTIME emTARG;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L146) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L147) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L148) **field_declaration** `std::string strTARG[EMELEMENT_OLDMAX];`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L150) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L151) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L152) **field_declaration** `std::string strSELFZONE01[EMELEMENT_OLDMAX];`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L154) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L155) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L156) **field_declaration** `std::string strSELFZONE02[EMELEMENT_OLDMAX];`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L158) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L159) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L160) **field_declaration** `std::string strTARGZONE01[EMELEMENT_OLDMAX];`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L162) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L163) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L164) **field_declaration** `std::string strTARGZONE02[EMELEMENT_OLDMAX];`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L166) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L167) **field_declaration** `std::string strSELFBODY[EMELEMENT_OLDMAX];`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L169) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L170) **field_declaration** `std::string strTARGBODY01[EMELEMENT_OLDMAX];`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L172) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L173) **field_declaration** `std::string strTARGBODY02[EMELEMENT_OLDMAX];`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L175) **field_declaration** `std::string strHOLDOUT;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L177) **field_declaration** `SNATIVEID sICONINDEX;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L178) **field_declaration** `std::string strICONFILE;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L180) **field_declaration** `std::string strCOMMENTS;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L182) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L185–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L185-L229) **struct_specifier** `SEXT_DATA_104`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L187) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L188) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L190) **field_declaration** `float fDELAY4DAMAGE;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L191) **field_declaration** `EMEFFECTIME emTARG;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L192) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L193) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L194) **field_declaration** `std::string strTARG[EMELEMENT_OLDMAX];`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L196) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L197) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L198) **field_declaration** `std::string strSELFZONE01[EMELEMENT_OLDMAX];`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L200) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L201) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L202) **field_declaration** `std::string strSELFZONE02[EMELEMENT_OLDMAX];`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L204) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L205) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L206) **field_declaration** `std::string strTARGZONE01[EMELEMENT_OLDMAX];`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L208) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L209) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L210) **field_declaration** `std::string strTARGZONE02[EMELEMENT_OLDMAX];`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L212) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L213) **field_declaration** `std::string strSELFBODY[EMELEMENT_OLDMAX];`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L215) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L216) **field_declaration** `std::string strTARGBODY01[EMELEMENT_OLDMAX];`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L218) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L219) **field_declaration** `std::string strTARGBODY02[EMELEMENT_OLDMAX];`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L221) **field_declaration** `std::string strHOLDOUT;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L223) **field_declaration** `SNATIVEID sICONINDEX;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L224) **field_declaration** `std::string strICONFILE;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L226) **field_declaration** `std::string strCOMMENTS;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L228) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L231–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L231-L277) **struct_specifier** `SEXT_DATA_105`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L233) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L234) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L236) **field_declaration** `float fDELAY4DAMAGE;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L237) **field_declaration** `EMEFFECTIME emTARG;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L238) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L239) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L240) **field_declaration** `bool bTARG_ONE;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L241) **field_declaration** `std::string strTARG[EMELEMENT_OLDMAX];`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L243) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L244) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L245) **field_declaration** `std::string strSELFZONE01[EMELEMENT_OLDMAX];`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L247) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L248) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L249) **field_declaration** `std::string strSELFZONE02[EMELEMENT_OLDMAX];`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L251) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L252) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L253) **field_declaration** `std::string strTARGZONE01[EMELEMENT_OLDMAX];`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L255) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L256) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L257) **field_declaration** `std::string strTARGZONE02[EMELEMENT_OLDMAX];`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L259) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L260) **field_declaration** `std::string strSELFBODY[EMELEMENT_OLDMAX];`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L262) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L263) **field_declaration** `std::string strTARGBODY01[EMELEMENT_OLDMAX];`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L265) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L266) **field_declaration** `std::string strTARGBODY02[EMELEMENT_OLDMAX];`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L268) **field_declaration** `std::string strHOLDOUT;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L270) **field_declaration** `SNATIVEID sICONINDEX;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L271) **field_declaration** `std::string strICONFILE;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L273) **field_declaration** `std::string strCOMMENTS;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L275) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L279–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L279-L324) **struct_specifier** `SEXT_DATA_106`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L281) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L282) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L284) **field_declaration** `float fDELAY4DAMAGE;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L285) **field_declaration** `EMEFFECTIME emTARG;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L286) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L287) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L288) **field_declaration** `bool bTARG_ONE;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L289) **field_declaration** `std::string strTARG[EMELEMENT_MAXNUM];`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L291) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L292) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L293) **field_declaration** `std::string strSELFZONE01[EMELEMENT_MAXNUM];`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L295) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L296) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L297) **field_declaration** `std::string strSELFZONE02[EMELEMENT_MAXNUM];`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L299) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L300) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L301) **field_declaration** `std::string strTARGZONE01[EMELEMENT_MAXNUM];`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L303) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L304) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L305) **field_declaration** `std::string strTARGZONE02[EMELEMENT_MAXNUM];`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L307) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L308) **field_declaration** `std::string strSELFBODY[EMELEMENT_MAXNUM];`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L310) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L311) **field_declaration** `std::string strTARGBODY01[EMELEMENT_MAXNUM];`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L313) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L314) **field_declaration** `std::string strTARGBODY02[EMELEMENT_MAXNUM];`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L316) **field_declaration** `std::string strHOLDOUT;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L318) **field_declaration** `SNATIVEID sICONINDEX;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L319) **field_declaration** `std::string strICONFILE;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L321) **field_declaration** `std::string strCOMMENTS;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L323) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L326–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L326-L373) **struct_specifier** `SEXT_DATA_107`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L328) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L329) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L331) **field_declaration** `SNATIVEID sICONINDEX;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L332) **field_declaration** `std::string strICONFILE;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L334) **field_declaration** `std::string strCOMMENTS;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L336) **field_declaration** `EMEFFECTIME emTARG;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L337) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L338) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L340) **field_declaration** `float fDELAY4DAMAGE;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L342) **field_declaration** `std::string strHOLDOUT;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L344) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L345) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L346) **field_declaration** `std::string strSELFZONE01[EMELEMENT_MAXNUM];`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L348) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L349) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L350) **field_declaration** `std::string strSELFZONE02[EMELEMENT_MAXNUM];`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L352) **field_declaration** `bool bTARG_ONE;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L353) **field_declaration** `std::string strTARG[EMELEMENT_MAXNUM];`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L355) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L356) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L357) **field_declaration** `std::string strTARGZONE01[EMELEMENT_MAXNUM];`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L359) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L360) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L361) **field_declaration** `std::string strTARGZONE02[EMELEMENT_MAXNUM];`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L363) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L364) **field_declaration** `std::string strTARGBODY01[EMELEMENT_MAXNUM];`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L366) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L367) **field_declaration** `std::string strTARGBODY02[EMELEMENT_MAXNUM];`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L369) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L370) **field_declaration** `std::string strSELFBODY[EMELEMENT_MAXNUM];`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L372) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L375–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L375-L423) **struct_specifier** `SEXT_DATA_108`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L377) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L378) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L379) **field_declaration** `DWORD dwVal;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L381) **field_declaration** `SNATIVEID sICONINDEX;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L382) **field_declaration** `std::string strICONFILE;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L384) **field_declaration** `std::string strCOMMENTS;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L386) **field_declaration** `EMEFFECTIME emTARG;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L387) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L388) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L390) **field_declaration** `float fDELAY4DAMAGE;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L392) **field_declaration** `std::string strHOLDOUT;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L394) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L395) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L396) **field_declaration** `std::string strSELFZONE01[EMELEMENT_MAXNUM];`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L398) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L399) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L400) **field_declaration** `std::string strSELFZONE02[EMELEMENT_MAXNUM];`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L402) **field_declaration** `bool bTARG_ONE;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L403) **field_declaration** `std::string strTARG[EMELEMENT_MAXNUM];`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L405) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L406) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L407) **field_declaration** `std::string strTARGZONE01[EMELEMENT_MAXNUM];`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L409) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L410) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L411) **field_declaration** `std::string strTARGZONE02[EMELEMENT_MAXNUM];`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L413) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L414) **field_declaration** `std::string strTARGBODY01[EMELEMENT_MAXNUM];`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L416) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L417) **field_declaration** `std::string strTARGBODY02[EMELEMENT_MAXNUM];`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L419) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L420) **field_declaration** `std::string strSELFBODY[EMELEMENT_MAXNUM];`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L422) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L425–484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L425-L484) **struct_specifier** `SEXT_DATA_109`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L427) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L428) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L429) **field_declaration** `DWORD dwVal;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L431) **field_declaration** `SNATIVEID sICONINDEX;`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L432) **field_declaration** `std::string strICONFILE;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L434) **field_declaration** `std::string strCOMMENTS;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L436) **field_declaration** `EMEFFECTIME emTARG;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L437) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L438) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L440) **field_declaration** `float fDELAY4DAMAGE;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L442) **field_declaration** `std::string strHOLDOUT;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L444) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L445) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L446) **field_declaration** `std::string strSELFZONE01[EMELEMENT_MAXNUM];`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L448) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L449) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L450) **field_declaration** `std::string strSELFZONE02[EMELEMENT_MAXNUM];`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L452) **field_declaration** `EMEFFECTIME emSELFZONE03;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L453) **field_declaration** `EMEFFECTPOS emSELFZONE03_POS;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L454) **field_declaration** `std::string strSELFZONE03[EMELEMENT_MAXNUM];`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L456) **field_declaration** `bool bTARG_ONE;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L457) **field_declaration** `std::string strTARG[EMELEMENT_MAXNUM];`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L459) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L460) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L461) **field_declaration** `std::string strTARGZONE01[EMELEMENT_MAXNUM];`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L463) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L464) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L465) **field_declaration** `std::string strTARGZONE02[EMELEMENT_MAXNUM];`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L467) **field_declaration** `EMEFFECTIME emTARGZONE03;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L468) **field_declaration** `EMEFFECTPOS emTARGZONE03_POS;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L469) **field_declaration** `std::string strTARGZONE03[EMELEMENT_MAXNUM];`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L471) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L472) **field_declaration** `std::string strTARGBODY01[EMELEMENT_MAXNUM];`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L474) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L475) **field_declaration** `std::string strTARGBODY02[EMELEMENT_MAXNUM];`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L477) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L478) **field_declaration** `std::string strSELFBODY[EMELEMENT_MAXNUM];`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L480) **field_declaration** `SNATIVEID sADDSKILL;`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L481) **field_declaration** `DWORD dwADDSKILLLEVEL;`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L483) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L486–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L486-L617) **struct_specifier** `SEXT_DATA`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L488) **enumerator** `VERSION = 0x0110`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L490) **field_declaration** `EMANI_MAINTYPE emANIMTYPE;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L491) **field_declaration** `EMANI_SUBTYPE emANISTYPE;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L492) **field_declaration** `DWORD dwVal;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L494) **field_declaration** `SNATIVEID sICONINDEX;`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L495) **field_declaration** `std::string strICONFILE;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L497) **field_declaration** `std::string strCOMMENTS;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L499) **field_declaration** `EMEFFECTIME emTARG;`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L500) **field_declaration** `EMEFFECTPOS emTARG_POSA;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L501) **field_declaration** `EMEFFECTPOS emTARG_POSB;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L503) **field_declaration** `float fDELAY4DAMAGE;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L505) **field_declaration** `std::string strHOLDOUT;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L507) **field_declaration** `EMEFFECTIME emSELFZONE01;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L508) **field_declaration** `EMEFFECTPOS emSELFZONE01_POS;`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L509) **field_declaration** `std::string strSELFZONE01[EMELEMENT_MAXNUM];`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L511) **field_declaration** `EMEFFECTIME emSELFZONE02;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L512) **field_declaration** `EMEFFECTPOS emSELFZONE02_POS;`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L513) **field_declaration** `std::string strSELFZONE02[EMELEMENT_MAXNUM];`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L515) **field_declaration** `EMEFFECTIME emSELFZONE03;`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L516) **field_declaration** `EMEFFECTPOS emSELFZONE03_POS;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L517) **field_declaration** `std::string strSELFZONE03[EMELEMENT_MAXNUM];`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L519) **field_declaration** `bool bTARG_ONE;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L520) **field_declaration** `std::string strTARG[EMELEMENT_MAXNUM];`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L522) **field_declaration** `EMEFFECTIME emTARGZONE01;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L523) **field_declaration** `EMEFFECTPOS emTARGZONE01_POS;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L524) **field_declaration** `std::string strTARGZONE01[EMELEMENT_MAXNUM];`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L526) **field_declaration** `EMEFFECTIME emTARGZONE02;`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L527) **field_declaration** `EMEFFECTPOS emTARGZONE02_POS;`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L528) **field_declaration** `std::string strTARGZONE02[EMELEMENT_MAXNUM];`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L530) **field_declaration** `EMEFFECTIME emTARGZONE03;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L531) **field_declaration** `EMEFFECTPOS emTARGZONE03_POS;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L532) **field_declaration** `std::string strTARGZONE03[EMELEMENT_MAXNUM];`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L534) **field_declaration** `EMEFFECTIME emTARGBODY01;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L535) **field_declaration** `std::string strTARGBODY01[EMELEMENT_MAXNUM];`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L537) **field_declaration** `EMEFFECTIME emTARGBODY02;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L538) **field_declaration** `std::string strTARGBODY02[EMELEMENT_MAXNUM];`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L540) **field_declaration** `EMEFFECTIME emSELFBODY;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L541) **field_declaration** `std::string strSELFBODY[EMELEMENT_MAXNUM];`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L543) **field_declaration** `SNATIVEID sADDSKILL;`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L544) **field_declaration** `DWORD dwADDSKILLLEVEL;`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L598) **field_declaration** `void Assign ( const SEXT_DATA_100 &OldData );`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L599) **field_declaration** `void Assign ( const SEXT_DATA_101 &OldData );`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L600) **field_declaration** `void Assign ( const SEXT_DATA_102 &OldData );`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L601) **field_declaration** `void Assign ( const SEXT_DATA_103 &OldData );`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L602) **field_declaration** `void Assign ( const SEXT_DATA_104 &OldData );`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L603) **field_declaration** `void Assign ( const SEXT_DATA_105 &OldData );`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L604) **field_declaration** `void Assign ( const SEXT_DATA_106 &OldData );`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L605) **field_declaration** `void Assign ( const SEXT_DATA_107 &OldData );`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L606) **field_declaration** `void Assign ( const SEXT_DATA_108 &OldData );`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L607) **field_declaration** `void Assign ( const SEXT_DATA_109 &OldData );`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L609) **field_declaration** `BOOL SAVE ( CSerialFile &SFile );`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L610) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L612) **field_declaration** `static VOID SaveCsvHead ( std::fstream &SFile );`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L613) **field_declaration** `VOID SaveCsv ( std::fstream &SFile );`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L614) **field_declaration** `VOID LoadCsv ( CStringArray &StrArray, int &iCsvCur );`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L616) **field_declaration** `SEXT_DATA& operator= ( const SEXT_DATA &value );`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L622) **declaration** `extern std::string SKILL_EFFTIME[SKILL::EMTIME_NSIZE];`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L623) **declaration** `extern std::string SKILL_EFFPOS[SKILL::EMPOS_NSIZE];`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L1) `#ifndef GLSKILL_EXDATA_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L2) `#define GLSKILL_EXDATA_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L6) `#endif`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L626) `#endif`

## Function list
- [L546–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L546-L550) `inline void LIMIT ( EMELEMENT &emElement )` → [`LIMIT`](../../../symbols/9c.md#sym-9c590af5665cfc2916823206547377e482547e1d)
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552) `bool VALIDTARG ( EMELEMENT emElement )` → [`VALIDTARG`](../../../symbols/1a.md#sym-1a84d73009e14d5964777199c52df13c1e94b91e)
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554) `const char* GETTARG ( EMELEMENT emElement )` → [`GETTARG`](../../../symbols/76.md#sym-76c7101b3f7208ed247b6f85a4734566fdaa4823)
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555) `const char* GETSELFZONE01 ( EMELEMENT emElement )` → [`GETSELFZONE01`](../../../symbols/bc.md#sym-bcc07f169a9eb5274adddc887f7c80eced795634)
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556) `const char* GETSELFZONE02 ( EMELEMENT emElement )` → [`GETSELFZONE02`](../../../symbols/81.md#sym-81becafb0ea9bd4fa84ada407a192e60fb8fc545)
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557) `const char* GETSELFZONE03 ( EMELEMENT emElement )` → [`GETSELFZONE03`](../../../symbols/64.md#sym-64de9739bff73b70dcf65941e9846756c1428ba4)
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559) `const char* GETTARGZONE01 ( EMELEMENT emElement )` → [`GETTARGZONE01`](../../../symbols/c9.md#sym-c9e25f519bab37e1a8c776a006922e5cf5916def)
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560) `const char* GETTARGZONE02 ( EMELEMENT emElement )` → [`GETTARGZONE02`](../../../symbols/0b.md#sym-0b04cb58a8994a672f9d78530ace7c6e10bbe71d)
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561) `const char* GETTARGZONE03 ( EMELEMENT emElement )` → [`GETTARGZONE03`](../../../symbols/e0.md#sym-e0351d7e97903ef4d3d880520cc1308bb24fa048)
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563) `const char* GETSELFBODY ( EMELEMENT emElement )` → [`GETSELFBODY`](../../../symbols/40.md#sym-40fc70930f8838308367a24d782e49f3559bbe0c)
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565) `const char* GETTARGBODY01 ( EMELEMENT emElement )` → [`GETTARGBODY01`](../../../symbols/d5.md#sym-d589d80226ce7a4850083bbb37cfd70a8305f910)
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566) `const char* GETTARGBODY02 ( EMELEMENT emElement )` → [`GETTARGBODY02`](../../../symbols/0e.md#sym-0e4a3185b67dd8665258f18bf8d9f653d8c0682e)
- [L568–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L568-L596) `SEXT_DATA (void) : emANIMTYPE(AN_SKILL_A), emANISTYPE(AN_SUB_00), dwVal(7), //default val from official sICONINDEX(0,0), emTARG_POSA(EMPOS_GROUND), emTARG_POSB(EMPOS_GROUND), fDELAY4DAMAGE(0.0f), emSELFZONE01_POS(EMPOS_GROUND), emSELFZONE02_POS(EMPOS_GROUND), emSELFZONE03_POS(EMPOS_GROUND), emTARGZONE01_POS(EMPOS_GROUND), emTARGZONE02_POS(EMPOS_GROUND), emTARGZONE03_POS(EMPOS_GROUND), bTARG_ONE(false), emTARG(EMTIME_IMPACT), emSELFZONE01(EMTIME_FIRST), emSELFZONE02(EMTIME_IMPACT), emSELFZONE03(EMTIME_IMPACT), emTARGZONE01(EMTIME_TARG_OVR), emTARGZONE02(EMTIME_PASSIVE), emTARGZONE03(EMTIME_PASSIVE), emTARGBODY01(EMTIME_TARG_OVR), emTARGBODY02(EMTIME_PASSIVE), emSELFBODY(EMTIME_FIRST), sADDSKILL(NATIVEID_NULL()), dwADDSKILLLEVEL(0)` → [`SEXT_DATA`](../../../symbols/84.md#sym-8494dc33cb5adce03df2163fc29baee9b8a131dc)

### LIMIT — [L546–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L546-L550)

`inline void LIMIT ( EMELEMENT &emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L548) **binary_expression** `emElement<EMELEMENT_MAXNUM2`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L548) **call_expression** `GASSERT(emElement<EMELEMENT_MAXNUM2)`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L549) **assignment_expression** `emElement=EMELEMENT_SPIRIT`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L549) **binary_expression** `emElement==EMELEMENT_MAXNUM`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L549) **if_statement** `if (emElement==EMELEMENT_MAXNUM)`

### VALIDTARG — [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552)

`bool VALIDTARG ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552) **binary_expression** `strTARG[emElement].length()!=0`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552) **call_expression** `LIMIT(emElement)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552) **call_expression** `strTARG[emElement].length()`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552) **return_statement** `return strTARG[emElement].length()!=0;`

### GETTARG — [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554)

`const char* GETTARG ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554) **call_expression** `LIMIT(emElement)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554) **call_expression** `strTARG[emElement].c_str()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554) **return_statement** `return strTARG[emElement].c_str();`

### GETSELFZONE01 — [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555)

`const char* GETSELFZONE01 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555) **call_expression** `LIMIT(emElement)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555) **call_expression** `strSELFZONE01[emElement].c_str()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555) **return_statement** `return strSELFZONE01[emElement].c_str();`

### GETSELFZONE02 — [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556)

`const char* GETSELFZONE02 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556) **call_expression** `LIMIT(emElement)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556) **call_expression** `strSELFZONE02[emElement].c_str()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556) **return_statement** `return strSELFZONE02[emElement].c_str();`

### GETSELFZONE03 — [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557)

`const char* GETSELFZONE03 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557) **call_expression** `LIMIT(emElement)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557) **call_expression** `strSELFZONE03[emElement].c_str()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557) **return_statement** `return strSELFZONE03[emElement].c_str();`

### GETTARGZONE01 — [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559)

`const char* GETTARGZONE01 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559) **call_expression** `LIMIT(emElement)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559) **call_expression** `strTARGZONE01[emElement].c_str()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559) **return_statement** `return strTARGZONE01[emElement].c_str();`

### GETTARGZONE02 — [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560)

`const char* GETTARGZONE02 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560) **call_expression** `LIMIT(emElement)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560) **call_expression** `strTARGZONE02[emElement].c_str()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560) **return_statement** `return strTARGZONE02[emElement].c_str();`

### GETTARGZONE03 — [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561)

`const char* GETTARGZONE03 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561) **call_expression** `LIMIT(emElement)`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561) **call_expression** `strTARGZONE03[emElement].c_str()`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561) **return_statement** `return strTARGZONE03[emElement].c_str();`

### GETSELFBODY — [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563)

`const char* GETSELFBODY ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563) **call_expression** `LIMIT(emElement)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563) **call_expression** `strSELFBODY[emElement].c_str()`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563) **return_statement** `return strSELFBODY[emElement].c_str();`

### GETTARGBODY01 — [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565)

`const char* GETTARGBODY01 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565) **call_expression** `LIMIT(emElement)`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565) **call_expression** `strTARGBODY01[emElement].c_str()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565) **return_statement** `return strTARGBODY01[emElement].c_str();`

### GETTARGBODY02 — [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566)

`const char* GETTARGBODY02 ( EMELEMENT emElement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566) **call_expression** `LIMIT(emElement)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566) **call_expression** `strTARGBODY02[emElement].c_str()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566) **return_statement** `return strTARGBODY02[emElement].c_str();`

### SEXT_DATA — [L568–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L568-L596)

`SEXT_DATA (void) : emANIMTYPE(AN_SKILL_A), emANISTYPE(AN_SUB_00), dwVal(7), //default val from official sICONINDEX(0,0), emTARG_POSA(EMPOS_GROUND), emTARG_POSB(EMPOS_GROUND), fDELAY4DAMAGE(0.0f), emSELFZONE01_POS(EMPOS_GROUND), emSELFZONE02_POS(EMPOS_GROUND), emSELFZONE03_POS(EMPOS_GROUND), emTARGZONE01_POS(EMPOS_GROUND), emTARGZONE02_POS(EMPOS_GROUND), emTARGZONE03_POS(EMPOS_GROUND), bTARG_ONE(false), emTARG(EMTIME_IMPACT), emSELFZONE01(EMTIME_FIRST), emSELFZONE02(EMTIME_IMPACT), emSELFZONE03(EMTIME_IMPACT), emTARGZONE01(EMTIME_TARG_OVR), emTARGZONE02(EMTIME_PASSIVE), emTARGZONE03(EMTIME_PASSIVE), emTARGBODY01(EMTIME_TARG_OVR), emTARGBODY02(EMTIME_PASSIVE), emSELFBODY(EMTIME_FIRST), sADDSKILL(NATIVEID_NULL()), dwADDSKILLLEVEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L593) **call_expression** `NATIVEID_NULL()`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L548)
- [`LIMIT`](../../../symbols/9c.md#sym-9c590af5665cfc2916823206547377e482547e1d): [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561), [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565), [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L593)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L554), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L555), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L556), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L557), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L559), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L560), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L561), [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L563), [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L565), [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L566)
- [`length`](../../../symbols/3d.md#sym-3d54973f528b01019a58a52d34d518405a01b891): [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L552)

## Lexical fallback (review macro or parser coverage)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L22) `EMTIME_FIRST = 0,`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L23) `EMTIME_IMPACT = 1,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L24) `EMTIME_TARG_OVR = 2,`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L25) `EMTIME_PASSIVE = 3,`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L26) `EMTIME_REV01 = 4,`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L27) `EMTIME_EFFECT_ACTIVATED = 5,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L28) `EMTIME_NSIZE = 6,`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L33) `EMPOS_GROUND = 0,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L34) `EMPOS_STRIKE = 1,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L36) `EMPOS_NSIZE = 2,`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkillExData.h#L488) `enum { VERSION = 0x0110, };`
