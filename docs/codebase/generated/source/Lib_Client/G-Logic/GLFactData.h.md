# RanSource/Lib_Client/G-Logic/GLFactData.h

Source: [RanSource/Lib_Client/G-Logic/GLFactData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h)

- Encoding: `cp949`; lines: 333
- Parsed function definitions: 20; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L16) `GLDefine.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L18) `GLSkill.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L11-L12) **preproc_def** `#define GLFACTDATA_H_`
- [L20–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L20-L30) **struct_specifier** `SSKILLFACT_IMPACTS`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L22) **field_declaration** `EMIMPACT_ADDON emADDON;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L23) **field_declaration** `float fADDON_VAR;`
- [L32–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L32-L48) **struct_specifier** `SSKILLFACT_SPECS`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L34) **field_declaration** `EMSPEC_ADDON emSPEC;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L35) **field_declaration** `float fSPECVAR1;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L36) **field_declaration** `float fSPECVAR2;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L37) **field_declaration** `DWORD dwSPECFLAG;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L38) **field_declaration** `SNATIVEID dwNativeID;`
- [L50–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L50-L86) **struct_specifier** `SSKILLFACT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L52) **field_declaration** `SNATIVEID sNATIVEID;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L53) **field_declaration** `WORD wLEVEL;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L54) **field_declaration** `float fAGE;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L56) **field_declaration** `SKILL::EMTYPES emTYPE;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L57) **field_declaration** `float fMVAR;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L59) **field_declaration** `DWORD dwSpecialSkill;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L60) **field_declaration** `bool bRanderSpecialEffect;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L62) **field_declaration** `SSKILLFACT_IMPACTS sImpacts[SKILL::MAX_IMPACT];`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L63) **field_declaration** `SSKILLFACT_SPECS sSpecs[SKILL::MAX_SPEC];`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L65) **field_declaration** `WORD _wCasterCrow;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L66) **field_declaration** `DWORD _dwCasterID;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L85) **field_declaration** `void RESET ();`
- [L88–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L88-L118) **struct_specifier** `SDROP_SKILLFACT`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L90) **field_declaration** `SNATIVEID sNATIVEID;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L91) **field_declaration** `WORD wSLOT;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L92) **field_declaration** `WORD wLEVEL;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L93) **field_declaration** `float fAGE;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L95) **field_declaration** `WORD _wCasterCrow;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L96) **field_declaration** `DWORD _dwCasterID;`
- [L120–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L120-L150) **struct_specifier** `SQITEM_FACT`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L122) **field_declaration** `EMITEM_QUESTION emType;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L123) **field_declaration** `float fTime;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L124) **field_declaration** `WORD wParam1;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L125) **field_declaration** `WORD wParam2;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L126) **field_declaration** `BOOL bMobGen;`
- [L154–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L154-L202) **struct_specifier** `SFITEMFACT`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L156) **enumerator** `VERSION = 0x0001`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L158) **field_declaration** `BOOL bENABLE;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L159) **field_declaration** `SNATIVEID sNATIVEID;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L160) **field_declaration** `WORD wLEVEL;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L161) **field_declaration** `float fAGE;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L163) **field_declaration** `SKILL::EMTYPES emTYPE;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L164) **field_declaration** `float fMVAR;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L166) **field_declaration** `SSKILLFACT_IMPACTS sImpacts[SKILL::MAX_IMPACT];`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L167) **field_declaration** `SSKILLFACT_SPECS sSpecs[SKILL::MAX_SPEC];`
- [L205–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L205-L227) **struct_specifier** `SDROP_FITEMFACT`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L207) **field_declaration** `SNATIVEID sNATIVEID;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L208) **field_declaration** `WORD wSLOT;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L209) **field_declaration** `WORD wLEVEL;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L210) **field_declaration** `float fAGE;`
- [L230–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L230-L260) **struct_specifier** `SCONTINUOUS_DAMAGE_DATA`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L232) **field_declaration** `SNATIVEID sidSkill;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L233) **field_declaration** `float fAge;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L234) **field_declaration** `float fInterval;`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L235) **field_declaration** `float fVar;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L236) **field_declaration** `WORD wCrow;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L237) **field_declaration** `DWORD dwCrowID;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L262) **type_definition** `typedef std::map<DWORD,SCONTINUOUS_DAMAGE_DATA> CONTINUOUS_DAMAGE_DATA_MAP;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L263) **type_definition** `typedef CONTINUOUS_DAMAGE_DATA_MAP::iterator CONTINUOUS_DAMAGE_DATA_MAP_ITER;`
- [L267–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L267-L308) **struct_specifier** `SSYSTEM_BUFF`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L269) **field_declaration** `SNATIVEID sNATIVEID;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L270) **field_declaration** `WORD wLEVEL;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L272) **field_declaration** `SKILL::EMTYPES emTYPE;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L273) **field_declaration** `float fMVAR;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L275) **field_declaration** `SSKILLFACT_IMPACTS sImpacts[SKILL::MAX_IMPACT];`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L276) **field_declaration** `SSKILLFACT_SPECS sSpecs[SKILL::MAX_SPEC];`
- [L311–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L311-L330) **struct_specifier** `SDROP_SYSTEM_BUFF`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L313) **field_declaration** `SNATIVEID sNATIVEID;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L314) **field_declaration** `WORD wSLOT;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L315) **field_declaration** `WORD wLEVEL;`

## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L10) `#ifndef GLFACTDATA_H_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L11) `#define GLFACTDATA_H_`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L13) `#if _MSC_VER > 1000`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L15) `#endif`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L333) `#endif`

## Function list
- [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L25-L29) `SSKILLFACT_IMPACTS() : emADDON(EMIMPACTA_NONE) , fADDON_VAR(0)` → [`SSKILLFACT_IMPACTS`](../../../symbols/9d.md#sym-9d8e72315fcbb78c7abc347a8950bcdc618c801b)
- [L40–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L40-L47) `SSKILLFACT_SPECS() : emSPEC(EMSPECA_NULL) , fSPECVAR1(0) , fSPECVAR2(0) , dwSPECFLAG(NULL) , dwNativeID( NATIVEID_NULL() )` → [`SSKILLFACT_SPECS`](../../../symbols/0a.md#sym-0a04e1557ca80bd1cd53b0f3fcf1627d06e9aaa8)
- [L68–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L68-L79) `SSKILLFACT () : sNATIVEID(NATIVEID_NULL()), wLEVEL(0), fAGE(0), emTYPE(SKILL::EMFOR_VARHP), fMVAR(0), dwSpecialSkill(0), bRanderSpecialEffect(FALSE), _wCasterCrow(0), _dwCasterID(NATIVEID_NULL().dwID)` → [`SSKILLFACT`](../../../symbols/6e.md#sym-6ebf810f468a0bd5f52d1c7155ef77aafc9b8b16)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L81) `BOOL IsSpecialSkill ( DWORD dwState )` → [`IsSpecialSkill`](../../../symbols/66.md#sym-66da581cc32058bb8c6a1e8d7211ffa7a906b120)
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L82) `void SetSpecialSkill ( DWORD dwState )` → [`SetSpecialSkill`](../../../symbols/fc.md#sym-fceef8988f21b0a13c5b11aa404c087960dfe84d)
- [L98–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L98-L106) `SDROP_SKILLFACT () : sNATIVEID(NATIVEID_NULL()) , wSLOT(0) , wLEVEL(0) , fAGE(0) , _wCasterCrow(0) , _dwCasterID(NATIVEID_NULL().dwID)` → [`SDROP_SKILLFACT`](../../../symbols/56.md#sym-56f3aa47e4b990ef2cabcad27fa3b4becdb389ab)
- [L108–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L108-L117) `void Assign ( SSKILLFACT &sfact, WORD _wSLOT )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L128–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L128-L135) `SQITEM_FACT () : emType(QUESTION_NONE), fTime(0), wParam1(0), wParam2(0), bMobGen(FALSE) /*qbox check, Juver, 2017/12/05 */` → [`SQITEM_FACT`](../../../symbols/c2.md#sym-c2021e61bba7bdee020ba004d3096b311a6ac24f)
- [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L137-L140) `bool IsACTIVE ()` → [`IsACTIVE`](../../../symbols/48.md#sym-48f104fa15bf336749a09a9d18c49dc2c02ef538)
- [L142–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L142-L149) `void RESET ()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L169–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L169-L177) `SFITEMFACT () : bENABLE(FALSE), sNATIVEID(NATIVEID_NULL()), wLEVEL(0), fAGE(0), emTYPE(SKILL::EMFOR_VARHP), fMVAR(0)` → [`SFITEMFACT`](../../../symbols/3c.md#sym-3ce525c3bbe96f5c805ba3bd7962e7b3e771765f)
- [L179–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L179-L201) `void RESET ()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L212–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L212-L218) `SDROP_FITEMFACT () : sNATIVEID(NATIVEID_NULL()) , wSLOT(0) , wLEVEL(0) , fAGE(0)` → [`SDROP_FITEMFACT`](../../../symbols/83.md#sym-832f3c0bbd872aea62e547c0083c983f053d4332)
- [L220–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L220-L226) `void Assign ( SFITEMFACT &sfact, WORD _wSLOT )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)
- [L239–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L239-L248) `SCONTINUOUS_DAMAGE_DATA() : sidSkill(NATIVEID_NULL()) , fAge(0.0f) , fInterval(0.0f) , fVar(0.0f) , wCrow(CROW_NUM) , dwCrowID(NATIVEID_NULL().dwID)` → [`SCONTINUOUS_DAMAGE_DATA`](../../../symbols/a5.md#sym-a53c04dac3b5bf05799c02b57598383ec56a998c)
- [L250–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L250-L259) `BOOL Valid()` → [`Valid`](../../../symbols/a4.md#sym-a4aefa35c3b5ad26cd56f18c500001b89f66a9ce)
- [L278–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L278-L284) `SSYSTEM_BUFF () : sNATIVEID(NATIVEID_NULL()), wLEVEL(0), emTYPE(SKILL::EMFOR_VARHP), fMVAR(0)` → [`SSYSTEM_BUFF`](../../../symbols/4f.md#sym-4ffe28db18a147ba1c0b218fd2737055819796e2)
- [L286–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L286-L307) `void RESET ()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L317–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L317-L322) `SDROP_SYSTEM_BUFF () : sNATIVEID(NATIVEID_NULL()) , wSLOT(0) , wLEVEL(0)` → [`SDROP_SYSTEM_BUFF`](../../../symbols/17.md#sym-17f07b32c3e184b3333fe59bc64c2c704d572d3c)
- [L324–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L324-L329) `void Assign ( SSYSTEM_BUFF &sfact, WORD _wSLOT )` → [`Assign`](../../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa)

### SSKILLFACT_IMPACTS — [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L25-L29)

`SSKILLFACT_IMPACTS() : emADDON(EMIMPACTA_NONE) , fADDON_VAR(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SSKILLFACT_SPECS — [L40–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L40-L47)

`SSKILLFACT_SPECS() : emSPEC(EMSPECA_NULL) , fSPECVAR1(0) , fSPECVAR2(0) , dwSPECFLAG(NULL) , dwNativeID( NATIVEID_NULL() )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L45) **call_expression** `NATIVEID_NULL()`

### SSKILLFACT — [L68–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L68-L79)

`SSKILLFACT () : sNATIVEID(NATIVEID_NULL()), wLEVEL(0), fAGE(0), emTYPE(SKILL::EMFOR_VARHP), fMVAR(0), dwSpecialSkill(0), bRanderSpecialEffect(FALSE), _wCasterCrow(0), _dwCasterID(NATIVEID_NULL().dwID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L69) **call_expression** `NATIVEID_NULL()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L77) **call_expression** `NATIVEID_NULL()`

### IsSpecialSkill — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L81)

`BOOL IsSpecialSkill ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L81) **binary_expression** `dwSpecialSkill == dwState`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L81) **conditional_expression** `dwSpecialSkill == dwState ? TRUE : FALSE`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L81) **return_statement** `return dwSpecialSkill == dwState ? TRUE : FALSE ;`

### SetSpecialSkill — [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L82)

`void SetSpecialSkill ( DWORD dwState )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L82) **assignment_expression** `dwSpecialSkill = dwState`

### SDROP_SKILLFACT — [L98–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L98-L106)

`SDROP_SKILLFACT () : sNATIVEID(NATIVEID_NULL()) , wSLOT(0) , wLEVEL(0) , fAGE(0) , _wCasterCrow(0) , _dwCasterID(NATIVEID_NULL().dwID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L99) **call_expression** `NATIVEID_NULL()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L104) **call_expression** `NATIVEID_NULL()`

### Assign — [L108–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L108-L117)

`void Assign ( SSKILLFACT &sfact, WORD _wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L110) **assignment_expression** `wSLOT = _wSLOT`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L111) **assignment_expression** `sNATIVEID = sfact.sNATIVEID`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L112) **assignment_expression** `wLEVEL = sfact.wLEVEL`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L113) **assignment_expression** `fAGE = sfact.fAGE`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L115) **assignment_expression** `_wCasterCrow = sfact._wCasterCrow`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L116) **assignment_expression** `_dwCasterID = sfact._dwCasterID`

### SQITEM_FACT — [L128–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L128-L135)

`SQITEM_FACT () : emType(QUESTION_NONE), fTime(0), wParam1(0), wParam2(0), bMobGen(FALSE) /*qbox check, Juver, 2017/12/05 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsACTIVE — [L137–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L137-L140)

`bool IsACTIVE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L139) **binary_expression** `emType!=QUESTION_NONE`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L139) **return_statement** `return emType!=QUESTION_NONE;`

### RESET — [L142–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L142-L149)

`void RESET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L144) **assignment_expression** `emType = QUESTION_NONE`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L145) **assignment_expression** `fTime = 0`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L146) **assignment_expression** `wParam1 = 0`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L147) **assignment_expression** `wParam2 = 0`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L148) **assignment_expression** `bMobGen = FALSE`

### SFITEMFACT — [L169–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L169-L177)

`SFITEMFACT () : bENABLE(FALSE), sNATIVEID(NATIVEID_NULL()), wLEVEL(0), fAGE(0), emTYPE(SKILL::EMFOR_VARHP), fMVAR(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L171) **call_expression** `NATIVEID_NULL()`

### RESET — [L179–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L179-L201)

`void RESET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L181) **assignment_expression** `sNATIVEID = NATIVEID_NULL()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L181) **call_expression** `NATIVEID_NULL()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L182) **assignment_expression** `wLEVEL = 0`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L183) **assignment_expression** `fAGE = 0.0f`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L184) **assignment_expression** `emTYPE = SKILL::EMFOR_VARHP`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L185) **assignment_expression** `fMVAR = 0.0f`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L187) **binary_expression** `i<SKILL::MAX_IMPACT`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L187) **for_statement** `for( int i=0; i<SKILL::MAX_IMPACT; ++i )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L187) **init_declarator** `i=0`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L187) **update_expression** `++i`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L189) **assignment_expression** `sImpacts[i].emADDON = EMIMPACTA_NONE`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L190) **assignment_expression** `sImpacts[i].fADDON_VAR = 0.0f`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L193) **binary_expression** `i<SKILL::MAX_SPEC`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L193) **for_statement** `for( int i=0; i<SKILL::MAX_SPEC; ++i )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L193) **init_declarator** `i=0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L193) **update_expression** `++i`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L195) **assignment_expression** `sSpecs[i].emSPEC = EMSPECA_NULL`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L196) **assignment_expression** `sSpecs[i].fSPECVAR1 = 0`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L197) **assignment_expression** `sSpecs[i].fSPECVAR2 = 0`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L198) **assignment_expression** `sSpecs[i].dwSPECFLAG = NULL`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L199) **assignment_expression** `sSpecs[i].dwNativeID = NATIVEID_NULL()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L199) **call_expression** `NATIVEID_NULL()`

### SDROP_FITEMFACT — [L212–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L212-L218)

`SDROP_FITEMFACT () : sNATIVEID(NATIVEID_NULL()) , wSLOT(0) , wLEVEL(0) , fAGE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L213) **call_expression** `NATIVEID_NULL()`

### Assign — [L220–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L220-L226)

`void Assign ( SFITEMFACT &sfact, WORD _wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L222) **assignment_expression** `wSLOT = _wSLOT`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L223) **assignment_expression** `sNATIVEID = sfact.sNATIVEID`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L224) **assignment_expression** `wLEVEL = sfact.wLEVEL`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L225) **assignment_expression** `fAGE = sfact.fAGE`

### SCONTINUOUS_DAMAGE_DATA — [L239–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L239-L248)

`SCONTINUOUS_DAMAGE_DATA() : sidSkill(NATIVEID_NULL()) , fAge(0.0f) , fInterval(0.0f) , fVar(0.0f) , wCrow(CROW_NUM) , dwCrowID(NATIVEID_NULL().dwID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L240) **call_expression** `NATIVEID_NULL()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L245) **call_expression** `NATIVEID_NULL()`

### Valid — [L250–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L250-L259)

`BOOL Valid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L252) **binary_expression** `sidSkill == NATIVEID_NULL()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L252) **call_expression** `NATIVEID_NULL()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L252) **if_statement** `if ( sidSkill == NATIVEID_NULL() )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L252) **return_statement** `return FALSE;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L253) **binary_expression** `fInterval == 0.0f`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L253) **if_statement** `if ( fInterval == 0.0f )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L253) **return_statement** `return FALSE;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L254) **binary_expression** `fVar == 0.0f`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L254) **if_statement** `if ( fVar == 0.0f )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L254) **return_statement** `return FALSE;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L255) **binary_expression** `wCrow == CROW_NUM`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L255) **if_statement** `if ( wCrow == CROW_NUM )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L255) **return_statement** `return FALSE;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L256) **binary_expression** `dwCrowID == NATIVEID_NULL().dwID`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L256) **call_expression** `NATIVEID_NULL()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L256) **if_statement** `if ( dwCrowID == NATIVEID_NULL().dwID )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L256) **return_statement** `return FALSE;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L258) **return_statement** `return TRUE;`

### SSYSTEM_BUFF — [L278–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L278-L284)

`SSYSTEM_BUFF () : sNATIVEID(NATIVEID_NULL()), wLEVEL(0), emTYPE(SKILL::EMFOR_VARHP), fMVAR(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L279) **call_expression** `NATIVEID_NULL()`

### RESET — [L286–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L286-L307)

`void RESET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L288) **assignment_expression** `sNATIVEID = NATIVEID_NULL()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L288) **call_expression** `NATIVEID_NULL()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L289) **assignment_expression** `wLEVEL = 0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L290) **assignment_expression** `emTYPE = SKILL::EMFOR_VARHP`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L291) **assignment_expression** `fMVAR = 0.0f`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L293) **binary_expression** `i<SKILL::MAX_IMPACT`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L293) **for_statement** `for( int i=0; i<SKILL::MAX_IMPACT; ++i )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L293) **init_declarator** `i=0`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L293) **update_expression** `++i`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L295) **assignment_expression** `sImpacts[i].emADDON = EMIMPACTA_NONE`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L296) **assignment_expression** `sImpacts[i].fADDON_VAR = 0.0f`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L299) **binary_expression** `i<SKILL::MAX_SPEC`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L299) **for_statement** `for( int i=0; i<SKILL::MAX_SPEC; ++i )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L299) **init_declarator** `i=0`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L299) **update_expression** `++i`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L301) **assignment_expression** `sSpecs[i].emSPEC = EMSPECA_NULL`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L302) **assignment_expression** `sSpecs[i].fSPECVAR1 = 0`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L303) **assignment_expression** `sSpecs[i].fSPECVAR2 = 0`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L304) **assignment_expression** `sSpecs[i].dwSPECFLAG = NULL`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L305) **assignment_expression** `sSpecs[i].dwNativeID = NATIVEID_NULL()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L305) **call_expression** `NATIVEID_NULL()`

### SDROP_SYSTEM_BUFF — [L317–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L317-L322)

`SDROP_SYSTEM_BUFF () : sNATIVEID(NATIVEID_NULL()) , wSLOT(0) , wLEVEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L318) **call_expression** `NATIVEID_NULL()`

### Assign — [L324–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L324-L329)

`void Assign ( SSYSTEM_BUFF &sfact, WORD _wSLOT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L326) **assignment_expression** `wSLOT = _wSLOT`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L327) **assignment_expression** `sNATIVEID = sfact.sNATIVEID`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L328) **assignment_expression** `wLEVEL = sfact.wLEVEL`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L13) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L45), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L69), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L77), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L99), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L104), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L171), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L181), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L199), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L213), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L240), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L245), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L252), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L256), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L279), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L288), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L305), [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L318)

## Lexical fallback (review macro or parser coverage)
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactData.h#L156) `enum { VERSION = 0x0001 };`
