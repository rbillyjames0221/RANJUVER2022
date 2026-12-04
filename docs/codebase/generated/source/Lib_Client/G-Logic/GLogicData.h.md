# RanSource/Lib_Client/G-Logic/GLogicData.h

Source: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)

- Encoding: `cp949`; lines: 851
- Parsed function definitions: 13; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L2) `string` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L4) `./GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L6) `./GLParty.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLParty.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLParty.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L7) `./GLInventory.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLInventory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLInventory.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L8) `./GLPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L9) `./GLVEHICLE.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLVEHICLE.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L10) `./GLSUMMON.h` — relative-casefold: [RanSource/Lib_Client/G-Logic/GLSummon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummon.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L11) `./GLSummonDef.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSummonDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonDef.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L12) `../Lib_Engine/Common/SFileSystem.h` — basename-candidate: [RanSource/Lib_Engine/Common/SFileSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L14) `../Lib_Engine/Meshs/DxSkinAniMan.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniMan.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L15) `../Lib_Network/s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L16) `./GLPVPTyrannyDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPTyrannyDefine.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L19) `./GLPVPCaptureTheFlagDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h)

## Types, fields, declarations, enumerators and macros
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L25) **declaration** `extern BOOL bGLOGIC_ZIPFILE;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L26) **declaration** `extern std::string strGLOGIC_ZIPFILE;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L27) **declaration** `extern std::string strQUEST_ZIPFILE;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L28) **declaration** `extern std::string strLEVEL_ZIPFILE;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L29) **declaration** `extern std::string strNPCTALK_ZIPFILE;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L31) **declaration** `void SetFullPath( BOOL bPack );`
- [L34–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L34-L53) **enum_specifier** `GLCONST`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L36) **enumerator** `MAX_SERVERCHAR = MAX_ONESERVERCHAR_NUM`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L37) **enumerator** `MAX_SELECTCHAR = 3`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L38) **enumerator** `MAX_VIEWRANGE = 300`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L39) **enumerator** `MAX_SUMMON_VIEWRANGE= 100`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L41) **enumerator** `MAX_HEAD = 20`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L42) **enumerator** `MAX_HAIR = 20`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L44) **enumerator** `MAX_SCHOOL = 10`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L45) **enumerator** `MAX_LEVEL = 300`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L47) **enumerator** `MAX_CLUBSTORAGE = 5`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L48) **enumerator** `MAX_CLUBRANK = 10`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L50) **enumerator** `GRADE_NORMAL = 4`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L51) **enumerator** `GRADE_HIGH = 9`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L52) **enumerator** `GRADE_LIMIT_MAX = 350`
- [L57–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L57-L193) **struct_specifier** `GLCONST_CHARCLASS`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L59) **field_declaration** `float fWALKVELO;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L60) **field_declaration** `float fRUNVELO;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L62) **field_declaration** `float fHP_STR;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L63) **field_declaration** `float fMP_SPI;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L64) **field_declaration** `float fSP_STA;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L65) **field_declaration** `float fHIT_DEX;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L66) **field_declaration** `float fAVOID_DEX;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L67) **field_declaration** `float fDEFENSE_DEX;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L69) **field_declaration** `float fPA_POW;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L70) **field_declaration** `float fPA_DEX;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L72) **field_declaration** `float fSA_POW;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L73) **field_declaration** `float fSA_DEX;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L75) **field_declaration** `float fMA_DEX;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L76) **field_declaration** `float fMA_SPI;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L77) **field_declaration** `float fMA_INT;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L79) **field_declaration** `float fCONV_AP;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L80) **field_declaration** `float fCONV_DP;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L81) **field_declaration** `float fCONV_PA;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L82) **field_declaration** `float fCONV_SA;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L84) **field_declaration** `SCHARSTATS sBEGIN_STATS;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L85) **field_declaration** `FCHARSTATS sLVLUP_STATS;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L87) **field_declaration** `WORD wBEGIN_AP;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L88) **field_declaration** `WORD wBEGIN_DP;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L89) **field_declaration** `WORD wBEGIN_PA;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L90) **field_declaration** `WORD wBEGIN_SA;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L92) **field_declaration** `float fLVLUP_AP;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L93) **field_declaration** `float fLVLUP_DP;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L94) **field_declaration** `float fLVLUP_PA;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L95) **field_declaration** `float fLVLUP_SA;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L99) **field_declaration** `VECANIATTACK m_ANIMATION[AN_TYPE_SIZE][AN_SUB_00_SIZE];`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L101) **field_declaration** `DWORD dwHEADNUM;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L102) **field_declaration** `DWORD dwHEADNUM_SELECT;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L103) **field_declaration** `std::string strHEAD_CPS[MAX_HEAD];`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L105) **field_declaration** `DWORD dwHAIRNUM;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L106) **field_declaration** `DWORD dwHAIRNUM_SELECT;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L107) **field_declaration** `std::string strHAIR_CPS[MAX_HAIR];`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L109) **field_declaration** `std::string strCLASS_EFFECT;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L111) **field_declaration** `void LoadAniSet ( char* szSkinObj );`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L112) **field_declaration** `void ClearAniSet ();`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L114) **field_declaration** `BOOL LOADFILE ( const char* szFileName );`
- [L195–217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L195-L217) **struct_specifier** `GLCLUBRANK`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L197) **field_declaration** `DWORD m_dwMasterLvl;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L198) **field_declaration** `DWORD m_dwLivingPoint;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L199) **field_declaration** `DWORD m_dwPay;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L200) **field_declaration** `DWORD m_dwMember;`
- [L219–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L219-L284) **struct_specifier** `SPLAYERKILL`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L221) **field_declaration** `DWORD dwLEVEL;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L222) **field_declaration** `DWORD dwNAME_COLOR;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L223) **field_declaration** `int nPKPOINT;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L224) **field_declaration** `std::string strNAME;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L225) **field_declaration** `float fPK_EXP_RATE;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L227) **field_declaration** `DWORD dwITEM_DROP_NUM;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L228) **field_declaration** `float fITEM_DROP_RATE;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L230) **field_declaration** `float fSHOP_2BUY_RATE;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L231) **field_declaration** `float fSHOP_2SALE_RATE;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L292) **enumerator** `DIE_DECEXP_NUM = 30`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L295) **declaration** `extern BOOL bTESTSERVER;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L296) **declaration** `extern INT nUI_KEYBOARD;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L297) **declaration** `extern BOOL bBATTLEROYAL;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L298) **declaration** `extern INT nMAX_FRIEND_NUMBER;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L299) **declaration** `extern WORD wLEVEL_FOR_EXTREME;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L303) **declaration** `extern float fFIELD_NEXTPICK;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L304) **declaration** `extern WORD wSERVER_NORMAL;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L305) **declaration** `extern WORD wSERVER_CONGEST;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L306) **declaration** `extern WORD wSERVER_NOVACANCY;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L309) **declaration** `extern WORD wSCHOOLNUM;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L310) **declaration** `extern std::string strSCHOOLNAME[MAX_SCHOOL];`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L311) **declaration** `extern SNATIVEID nidSTARTMAP[MAX_SCHOOL];`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L312) **declaration** `extern DWORD dwSTARTGATE[MAX_SCHOOL];`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L313) **declaration** `extern float fCHAR_HEIGHT[GLCI_NUM_8CLASS];`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L316) **declaration** `extern BOOL bPARTY_2OTHERSCHOOL;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L317) **declaration** `extern BOOL bCLUB_2OTHERSCHOOL;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L320) **declaration** `extern WORD wMAXITEM_AGE;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L321) **declaration** `extern WORD wMAXITEM_HOLD;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L322) **declaration** `extern WORD wMAXMOB_TRACKING;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L324) **declaration** `extern WORD wMAX_LEVEL;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L325) **declaration** `extern WORD wMAX_EXTREME_LEVEL;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L326) **declaration** `extern WORD wLVL_STATS_P;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L327) **declaration** `extern WORD wLVL_2ndSTATS_P;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L328) **declaration** `extern float fLVL_EXP_G;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L329) **declaration** `extern float fLVL_EXP_S;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L330) **declaration** `extern float fKILL_EXP_RATE;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L333) **declaration** `extern float fDIE_DECEXP[DIE_DECEXP_NUM];`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L335) **declaration** `extern float fDIE_RECOVERYEXP[DIE_DECEXP_NUM];`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L336) **declaration** `extern float fEXP_RATE_MONEY[DIE_DECEXP_NUM];`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L338) **declaration** `extern float fREC_EXP_RATE;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L342) **declaration** `extern WORD wGRADE_MAX;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L343) **declaration** `extern WORD wGRADE_MAX_REGI;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L345) **declaration** `extern WORD wDAMAGE_GRADE;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L346) **declaration** `extern WORD wDEFENSE_GRADE;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L348) **declaration** `extern float fDAMAGE_GRADE;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L349) **declaration** `extern float fDEFENSE_GRADE;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L351) **declaration** `extern float fSORTTIME;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L352) **declaration** `extern float fDAMAGE_GRADE_TOP[GRADE_LIMIT_MAX-GRADE_HIGH];`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L353) **declaration** `extern float fDEFENSE_GRADE_TOP[GRADE_LIMIT_MAX-GRADE_HIGH];`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L354) **declaration** `extern WORD wUSE_GRADE_NUM[GRADE_LIMIT_MAX-GRADE_HIGH];`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L356) **declaration** `extern WORD wRESIST_FIRE_GRADE;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L357) **declaration** `extern WORD wRESIST_ICE_GRADE;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L358) **declaration** `extern WORD wRESIST_ELEC_GRADE;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L359) **declaration** `extern WORD wRESIST_POISON_GRADE;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L360) **declaration** `extern WORD wRESIST_SPIRIT_GRADE;`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L363) **declaration** `extern WORD wLVL_SKILL_P;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L364) **declaration** `extern WORD wLVL_2ndSKILL_P;`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L366) **declaration** `extern WORD wMAXATRANGE_SHORT;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L367) **declaration** `extern float fPUSHPULL_VELO;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L369) **declaration** `extern float fMOB_TRACING;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L370) **declaration** `extern float fLOW_SEED_DAMAGE;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L371) **declaration** `extern float fCONFT_SPTY_EXP;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L373) **declaration** `extern WORD wBODYRADIUS;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L375) **declaration** `extern float fREACT_VALID_SCALE;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L377) **declaration** `extern float fUNIT_TIME;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L378) **declaration** `extern float fHP_INC_PER;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L379) **declaration** `extern float fMP_INC_PER;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L380) **declaration** `extern float fSP_INC_PER;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L382) **declaration** `extern float fHP_INC;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L383) **declaration** `extern float fMP_INC;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L384) **declaration** `extern float fSP_INC;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L386) **declaration** `extern float fRESIST_PHYSIC_G;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L387) **declaration** `extern float fRESIST_G;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L388) **declaration** `extern WORD wBASIC_DIS_SP;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L390) **declaration** `extern float fLOWSP_MOTION;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L391) **declaration** `extern float fLOWSP_DAMAGE;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L392) **declaration** `extern float fLOWSP_HIT_DROP;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L393) **declaration** `extern float fLOWSP_AVOID_DROP;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L394) **declaration** `extern DWORD dwACCEPT_LOWERSTATS;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L396) **declaration** `extern float fDAMAGE_DEC_RATE;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L397) **declaration** `extern float fDAMAGE_GRADE_K;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L399) **declaration** `extern DWORD dwCRITICAL_DAMAGE;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L400) **declaration** `extern DWORD dwCRITICAL_MAX;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L401) **declaration** `extern DWORD dwCRUSHING_BLOW_DAMAGE;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L402) **declaration** `extern DWORD dwCRUSHING_BLOW_MAX;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L403) **declaration** `extern float fCRUSH_BLOW_RANGE;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L405) **declaration** `extern float fPKCOMBO_RANGE_TIME;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L409) **declaration** `extern float fCONFRONT_TIME;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L410) **declaration** `extern float fCONFRONT_ELAP;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L411) **declaration** `extern DWORD dwCONFRONT_MAX;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L412) **declaration** `extern float fCONFRONT_RESET;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L413) **declaration** `extern float fCONFRONT_ONE_DIST;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L414) **declaration** `extern float fCONFRONT_PY_DIST;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L415) **declaration** `extern float fCONFRONT_CLB_DIST;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L417) **declaration** `extern int nCONFRONT_WIN_LP;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L418) **declaration** `extern int nCONFRONT_LOSS_LP;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L420) **declaration** `extern int nCONFRONT_CLB_WIN_LP;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L421) **declaration** `extern int nCONFRONT_CLB_LOSS_LP;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L424) **enumerator** `EMCONFT_RC_TYPENUM = 10`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L424) **enumerator** `EMCONFT_STATE_TYPENUM = 8`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L425) **declaration** `extern WORD wCONFT_RC_TYPE[EMCONFT_RC_TYPENUM];`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L426) **declaration** `extern float fCONFT_STATE_TYPE[EMCONFT_STATE_TYPENUM];`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L428) **declaration** `extern WORD wCONFRONT_SCHOOL_LIMIT_NUM;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L429) **declaration** `extern WORD wCONFRONT_SCHOOL_LIMIT_LEVEL;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L430) **declaration** `extern float fCONFRONT_SCHOOL_EXP_SCALE;`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L432) **declaration** `extern WORD wCONFRONT_SCHOOL_WIN_NUM;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L433) **declaration** `extern WORD wCONFRONT_SCHOOL_WIN_RATE;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L434) **declaration** `extern float fCONFRONT_SCHOOL_GENITEM;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L437) **enumerator** `EMPK_STATE_LEVEL = 5`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L438) **declaration** `extern BOOL bPK_MODE;`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L439) **declaration** `extern BOOL bPKLESS;`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L440) **declaration** `extern int nPK_LIMIT_LEVEL;`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L441) **declaration** `extern int nPK_LIMIT_DX_LEVEL;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L442) **declaration** `extern int nPK_TRY_BRIGHT_POINT;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L443) **declaration** `extern int nPK_KILL_BRIGHT_POINT;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L444) **declaration** `extern int nPK_TRY_LIVING_POINT;`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L445) **declaration** `extern int nPK_KILL_LIVING_POINT;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L446) **declaration** `extern float fNONPK_ITEM_DROP;`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L447) **declaration** `extern float fPK_ITEM_DROP;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L455) **declaration** `extern DWORD dwPK_RECALL_ENABLE_LEVEL;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L456) **declaration** `extern DWORD dwPK_DRUG_ENABLE_LEVEL;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L459) **declaration** `extern float fPK_JUSTNESS_TIME;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L460) **declaration** `extern float fPK_SAFE_TIME;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L462) **declaration** `extern DWORD dwPK_NORMAL_NAME_COLOR;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L463) **declaration** `extern float fPK_POINT_DEC_RATE;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L464) **declaration** `extern float fPK_POINT_DEC_PHY;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L465) **declaration** `extern float fPK_POINT_DEC_MAGIC;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L467) **declaration** `extern SPLAYERKILL sPK_STATE[EMPK_STATE_LEVEL];`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L470) **enumerator** `EMSTATEBLOW_LEVEL_BASE = 1`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L470) **enumerator** `EMSTATEBLOW_LEVEL_SIZE = 10`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L471) **declaration** `extern int nSTATEBLOW_LEVEL[EMSTATEBLOW_LEVEL_SIZE];`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L475) **enumerator** `EXPBASEINDEX = 10`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L475) **enumerator** `EXPTABLE_LVL = 19`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L475) **enumerator** `EXPTABLE_SIZE = 52`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L475) **enumerator** `EXP_LVL_STEP = 5`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L476) **enumerator** `EXPTABLE_RANGE = 61`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L476) **enumerator** `EXPTABLE_RANGE_BASE = 30`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L477) **declaration** `extern WORD wEXPTABLE[EXPTABLE_SIZE][EXPTABLE_LVL];`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L478) **declaration** `extern float fEXP_RATE_TABLE[EXPTABLE_RANGE];`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L480) **declaration** `extern LONGLONG lnEXP_MAX_TABLE[MAX_LEVEL];`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L481) **declaration** `extern LONGLONG lnEXP_MAX_TABLE_2nd[MAX_LEVEL];`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L482) **declaration** `extern DWORD dwEXP_PC_TABLE[MAX_LEVEL];`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L485) **declaration** `extern float fPARTYEXPRANGE;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L486) **declaration** `extern float fPARTYEXP_S;`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L487) **declaration** `extern WORD aPARTYEXP_ONE[MAXPARTY];`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L488) **declaration** `extern WORD aPARTYKILLEXP_ONE[MAXPARTY];`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L491) **declaration** `extern DWORD dwCLUB_PARTYNUM;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L492) **declaration** `extern DWORD dwCLUB_DISSOLUTION_DAY;`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L493) **declaration** `extern DWORD dwCLUB_JOINBLOCK_DAY;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L494) **declaration** `extern DWORD dwMAX_CLUBRANK;`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L495) **declaration** `extern GLCLUBRANK sCLUBRANK[MAX_CLUBRANK];`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L496) **declaration** `extern DWORD dwCLUB_AUTHORITY;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L497) **declaration** `extern DWORD dwCLUB_ALLIANCE_SEC;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L498) **declaration** `extern DWORD dwCLUB_ALLIANCE_DIS;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L499) **declaration** `extern DWORD dwCLUB_ALLIANCE_NUM;`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L501) **declaration** `extern DWORD bCLUB_BATTLE;`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L502) **declaration** `extern DWORD dwCLUB_BATTLE_MAX;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L503) **declaration** `extern DWORD dwCLUB_BATTLE_RANK;`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L504) **declaration** `extern DWORD dwCLUB_BATTLE_TIME;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L505) **declaration** `extern DWORD dwCLUB_BATTLE_TIMEMIN;`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L506) **declaration** `extern DWORD dwCLUB_BATTLE_TIMEMAX;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L507) **declaration** `extern DWORD dwCLUB_BATTLE_GUID_TIME;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L508) **declaration** `extern DWORD dwCLUB_BATTLE_DIS_TIME;`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L509) **declaration** `extern BOOL bCLUB_BATTLE_ALLIANCE;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L511) **declaration** `extern BOOL bCLUB_DEATHMATCH;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L512) **declaration** `extern DWORD dwCLUB_DEATHMATCH_MEM;`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L516) **declaration** `extern float fMAX_COMMISSION;`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L517) **declaration** `extern float fDEFAULT_COMMISSION;`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L518) **declaration** `extern float fEARNING_RATE;`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L519) **declaration** `extern float fEARNING_RATE_NPC;`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L520) **declaration** `extern float fCDCERTIFY_DIST;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L521) **declaration** `extern float fCDCERTIFY_DIST2;`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L522) **declaration** `extern float fCDCERTIFY_TIME;`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L525) **declaration** `extern float fEXP_SCALE;`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L526) **declaration** `extern float fITEM_DROP_SCALE;`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L527) **declaration** `extern float fMONEY_DROP_SCALE;`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L528) **declaration** `extern float fITEM_DROP_LOWER_SCALE;`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L530) **declaration** `extern float fEXP_SCALE_BACKUP;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L531) **declaration** `extern float fITEM_DROP_SCALE_BACKUP;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L532) **declaration** `extern float fMONEY_DROP_SCALE_BACKUP;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L537) **declaration** `extern bool bSCHOOL_FREE_PK_ALWAYS;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L538) **declaration** `extern bool bSCHOOL_FREE_PK;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L539) **declaration** `extern bool bSCHOOL_FREE_PK_TIME_REAL;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L540) **declaration** `extern bool bSCHOOL_FREE_PK_Z_FORCED;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L541) **declaration** `extern DWORD dwSCHOOL_FREE_PK_TIME_START;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L542) **declaration** `extern DWORD dwSCHOOL_FREE_PK_TIME_TERM;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L543) **declaration** `extern float fSCHOOL_FREE_PK_ITEM_DROP;`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L547) **declaration** `extern bool bENCHANT_TERMINATE_ITEM;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L548) **declaration** `extern bool bMONEY_DROP2FIELD;`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L551) **declaration** `extern float fGRADE_RATE[GRADE_LIMIT_MAX];`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L552) **declaration** `extern float fGRADE_RESET_RATE[GRADE_LIMIT_MAX];`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L553) **declaration** `extern float fGRADE_TERMINATE_RATE[GRADE_LIMIT_MAX];`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L556) **declaration** `extern DWORD dwPowMax;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L557) **declaration** `extern DWORD dwStrMax;`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L558) **declaration** `extern DWORD dwSpiMax;`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L559) **declaration** `extern DWORD dwDexMax;`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L560) **declaration** `extern DWORD dwIntMax;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L561) **declaration** `extern DWORD dwStaMax;`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L563) **declaration** `extern std::string strGRINDING_SUCCEED;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L564) **declaration** `extern std::string strGRINDING_FAIL;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L565) **declaration** `extern std::string strGRINDING_RESET;`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L566) **declaration** `extern std::string strGRINDING_BROKEN;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L568) **declaration** `extern std::string strGAMBLING_SHUFFLE;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L569) **declaration** `extern std::string strGAMBLING_WIN;`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L570) **declaration** `extern std::string strGAMBLING_LOSE;`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L572) **declaration** `extern std::string strITEMDROP_SUIT;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L573) **declaration** `extern std::string strITEMDROP_WAPON;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L574) **declaration** `extern std::string strITEMDROP_SHOES;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L575) **declaration** `extern std::string strITEMDROP_RING;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L576) **declaration** `extern std::string strITEMDROP_QBOX;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L578) **declaration** `extern std::string strITEMDROP_SCROLL;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L579) **declaration** `extern std::string strITEMDROP_COIN;`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L580) **declaration** `extern std::string strITEMDROP_DRUGS;`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L582) **declaration** `extern std::string strPICKUP_ITEM;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L583) **declaration** `extern std::string strQITEM_FACT;`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L584) **declaration** `extern std::string strQITEM_BGM[QUESTION_SIZE];`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L587) **declaration** `extern std::string strSELECT_CHAR;`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L589) **declaration** `extern std::string strREBIRTH_EFFECT;`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L590) **declaration** `extern std::string strLEVELUP_EFFECT;`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L592) **declaration** `extern std::string strSRIKE_ELMT_EFFECT[EMELEMENT_MAXNUM];`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L594) **declaration** `extern std::string strAMBIENT_EFFECT;`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L595) **declaration** `extern std::string strERASE_EFFECT;`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L597) **declaration** `extern std::string strSKILL_LEARN_EFFECT;`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L598) **declaration** `extern std::string strSKILL_UP_EFFECT;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L600) **declaration** `extern std::string strQUEST_START;`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L601) **declaration** `extern std::string strQUEST_END_SUCCEED;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L602) **declaration** `extern std::string strQUEST_END_FAIL;`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L604) **declaration** `extern std::string strMOB_GEM_EFFECT;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L605) **declaration** `extern std::string strMOB_DIE_BLOOD;`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L608) **declaration** `extern std::string strPET_GEN_EFFECT;`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L611) **declaration** `extern std::string strVEHICLE_GEN_EFFECT;`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L613) **declaration** `extern std::string strCONFRONT_BOUND;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L615) **declaration** `extern std::string strHALFALPHA_EFFECT;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L617) **declaration** `extern std::string strBLOW_NUMB_EFFECT;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L618) **declaration** `extern std::string strBLOW_STUN_EFFECT;`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L619) **declaration** `extern std::string strBLOW_STONE_EFFECT;`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L620) **declaration** `extern std::string strBLOW_BURN_EFFECT;`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L621) **declaration** `extern std::string strBLOW_FROZEN_EFFECT;`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L623) **declaration** `extern std::string strBLOW_MAD_EFFECT;`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L624) **declaration** `extern std::string strBLOW_POISON_EFFECT;`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L625) **declaration** `extern std::string strBLOW_CURSE_EFFECT;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L627) **declaration** `extern std::string strBLOW_BODY_NUMB_EFFECT;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L628) **declaration** `extern std::string strBLOW_BODY_STUN_EFFECT;`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L629) **declaration** `extern std::string strBLOW_BODY_STONE_EFFECT;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L630) **declaration** `extern std::string strBLOW_BODY_BURN_EFFECT;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L631) **declaration** `extern std::string strBLOW_BODY_FROZEN_EFFECT;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L633) **declaration** `extern std::string strBLOW_BODY_MAD_EFFECT;`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L634) **declaration** `extern std::string strBLOW_BODY_POISON_EFFECT;`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L635) **declaration** `extern std::string strBLOW_BODY_CURSE_EFFECT;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L637) **declaration** `extern std::string strBLOW_EFFECTS[EMBLOW_SIZE];`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L638) **declaration** `extern std::string strBLOW_BODY_EFFECTS[EMBLOW_SIZE];`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L640) **declaration** `extern std::string strCRUSHING_BLOW_EFFECT;`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L642) **declaration** `extern std::string strPKCOMBO_DOUBLE;`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L643) **declaration** `extern std::string strPKCOMBO_TRIPLE;`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L644) **declaration** `extern std::string strPKCOMBO_ULTRA;`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L645) **declaration** `extern std::string strPKCOMBO_RAMPAGE;`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L647) **declaration** `extern GLCONST_CHARCLASS cCONSTCLASS[GLCI_NUM_8CLASS];`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L649) **declaration** `extern std::string strCLASS_INIT[MAX_SCHOOL][GLCI_NUM_8CLASS];`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L651) **declaration** `extern std::vector<std::string> vecGUIDANCE_FILE;`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L652) **declaration** `extern std::vector<std::string> vecClubDM_FILE;`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L654) **declaration** `extern std::string strCLICK_EFFECT;`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L655) **declaration** `extern std::string strTARGET_EFFECT;`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L656) **declaration** `extern std::string strMINE_EFFECT;`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L657) **declaration** `extern std::string strCOMPLETE_NPC_EFFECT;`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L660) **declaration** `extern WORD wCombatPoint_MAX;`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L661) **declaration** `extern WORD wCombatPoint_PK;`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L664) **declaration** `extern float fVehicleBoosterChargeTime;`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L665) **declaration** `extern float fVehicleBoosterBoostTime;`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L666) **declaration** `extern float fVehicleBoosterAddSpeed;`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L669) **declaration** `extern float fMONEY_LUCK_RATE;`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L670) **declaration** `extern BOOL bClickToUnlockSkills;`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L672) **declaration** `extern std::string strTyrannyFile;`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L673) **declaration** `extern std::string strSchoolEffect[TYRANNY_SCHOOL_SIZE];`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L676) **declaration** `extern float fQuestExpRate;`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L677) **declaration** `extern float fQuestMoneyRate;`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L680) **declaration** `extern std::string strSimpleWearM[SLOT_WEAR_SIMPLE];`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L681) **declaration** `extern std::string strSimpleWearF[SLOT_WEAR_SIMPLE];`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L684) **declaration** `extern BOOL bContributionPointBonusTimer;`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L685) **declaration** `extern float fContributionPointBonusTime;`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L686) **declaration** `extern WORD wContributionPointBonusAdd;`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L688) **declaration** `extern BOOL bActivityPointBonusTimer;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L689) **declaration** `extern float fActivityPointBonusTime;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L690) **declaration** `extern WORD wActivityPointBonusAdd;`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L693) **declaration** `extern std::string strCOMPLETE_ACTIVITY_EFFECT;`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L696) **declaration** `extern std::string strSchoolWarsFile;`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L699) **declaration** `extern std::string strCaptureTheFlagFile;`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L700) **declaration** `extern std::string strCaptureTheFlagEffect[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L701) **declaration** `extern std::string strCaptureTheFlagDirectionEffect[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L705) **declaration** `extern char szCharSkin[GLCI_NUM_8CLASS][MAX_PATH];`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L707) **declaration** `BOOL LOADFILE ( char* szFileName, BOOL bServer=TRUE );`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L708) **declaration** `BOOL EXP_LOADFILE ( char* szFileName );`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L710) **declaration** `BOOL EXP_PC_LOADFILE ( char* szFileName );`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L711) **declaration** `BOOL EXP_MAX_LOADFILE ( char* szFileName );`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L712) **declaration** `BOOL EXP_MAX_2nd_LOADFILE ( char* szFileName );`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L714) **declaration** `BOOL VAID_CHAR_DATA2 ( WORD wSchool, EMCHARINDEX emIndex );`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L715) **declaration** `SCHARDATA2& GET_CHAR_DATA2 ( WORD wSchool, EMCHARINDEX emIndex );`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L725) **declaration** `const char* GETSCHOOLNAME ( WORD wSCHOOL );`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L726) **declaration** `void SETEXP_SCALE ( float fScale );`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L727) **declaration** `float GETEXP_SCALE ();`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L728) **declaration** `DWORD GETEXP ( int nAttackerLev, int nDefenserLev );`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L729) **declaration** `float GETEXP_RATE ( int nAttackerLev, int nDefenserLev );`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L731) **declaration** `DWORD GETEXP_PC ( WORD wLev );`
- [L734–746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L734-L746) **struct_specifier** `PETSTYLE`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L736) **field_declaration** `std::string strSTYLE_CPS[MAX_HAIR];`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L737) **field_declaration** `WORD wSTYLE_COLOR[MAX_HAIR];`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L738) **field_declaration** `WORD wSTYLENum;`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L750) **declaration** `extern PGLPET pGLPET[PET_TYPE_SIZE];`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L751) **declaration** `extern char szPetInit[PET_TYPE_SIZE][MAX_PATH];`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L752) **declaration** `extern PETSTYLE sPETSTYLE[PET_TYPE_SIZE];`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L753) **declaration** `extern BOOL bCHANGEABLECOLOR[PET_TYPE_SIZE];`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L755) **declaration** `extern float fRunArea;`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L756) **declaration** `extern float fWalkArea;`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L757) **declaration** `extern float fOwnerDistance;`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L758) **declaration** `extern int nMAXVIEWRANGE;`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L759) **declaration** `extern int nFullDecrement[PET_TYPE_SIZE];`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L760) **declaration** `extern float fMaginotLineHP;`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L761) **declaration** `extern float fMaginotLineMP;`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L762) **declaration** `extern float fMaginotLineSP;`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L764) **declaration** `PGLPET GetPetData ( PETTYPE emTYPE );`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L765) **declaration** `PETSTYLE GetPetStyle ( PETTYPE emTYPE );`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L766) **declaration** `BOOL IsChangeablePetColor ( PETTYPE emTYPE );`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L771) **declaration** `extern PGLVEHICLE pGLVEHICLE[VEHICLE_TYPE_SIZE];`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L772) **declaration** `extern char szVehicleInit[VEHICLE_TYPE_SIZE][MAX_PATH];`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L774) **declaration** `extern int nFullDecrVehicle[VEHICLE_TYPE_SIZE];`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L776) **declaration** `PGLVEHICLE GetVehicleData ( VEHICLE_TYPE emTYPE );`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L782) **declaration** `extern PGLSUMMON pGLSUMMON[SUMMON_TYPE_SIZE];`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L783) **declaration** `extern char szSummonInit[SUMMON_TYPE_SIZE][MAX_PATH];`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L784) **declaration** `extern DWORD m_dwMaxSummon[SUMMON_TYPE_SIZE];`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L786) **declaration** `PGLSUMMON GetSummonData ( SUMMON_TYPE emTYPE );`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L787) **declaration** `DWORD GetMaxSummon( SUMMON_TYPE emTYPE );`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L793) **declaration** `const int MAX_REWARD = 10;`
- [L795–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L795-L805) **struct_specifier** `ATTEND_REWARD`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L797) **field_declaration** `int nComboDay;`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L798) **field_declaration** `SNATIVEID idReward;`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L808) **declaration** `extern ATTEND_REWARD sATEEND_REWARD[MAX_REWARD];`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L809) **declaration** `extern DWORD dwMAXREWARD;`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L810) **declaration** `extern DWORD dwAttendTime;`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L812) **declaration** `BOOL LoadFile( std::string strFileName, bool bServer );`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L817) **declaration** `const unsigned int MAX_ROUND = 5;`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L819) **declaration** `extern float fReturnRate[MAX_ROUND];`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L820) **declaration** `extern float fSuccessRate[MAX_ROUND];`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L821) **declaration** `extern float fTimeLimit;`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L822) **declaration** `extern float fShuffleTime;`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L823) **declaration** `extern UINT uiMaxBattingMoney;`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L828) **declaration** `extern WORD wHairColor[GLCI_NUM_8CLASS][MAX_HAIR];`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L830) **declaration** `extern WORD GetHairColor ( WORD wClass, WORD wStyle );`
- [L834–851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L834-L851) **class_specifier** `GLogicData`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L837) **field_declaration** `HRESULT LoadData ( BOOL bServer, bool bPastLoad = FALSE );`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L838) **field_declaration** `HRESULT ClearData ();`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L840) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L841) **field_declaration** `HRESULT DeleteDeviceObjects ();`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L844) **declaration** `GLogicData(void);`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L847) **declaration** `~GLogicData(void);`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L850) **field_declaration** `static GLogicData& GetInstance();`

## Function list
- [L116–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L116-L153) `GLCONST_CHARCLASS () : fWALKVELO(12), fRUNVELO(34), fHP_STR(0), fMP_SPI(0), fSP_STA(0), fHIT_DEX(0), fAVOID_DEX(0), fPA_POW(0), fSA_DEX(0), fMA_DEX(0), fMA_SPI(0), fMA_INT(0), fCONV_AP(0), fCONV_DP(0), fCONV_PA(0), fCONV_SA(0), wBEGIN_AP(0), wBEGIN_DP(0), wBEGIN_PA(0), wBEGIN_SA(0), fLVLUP_AP(0), fLVLUP_DP(0), fLVLUP_PA(0), fLVLUP_SA(0), dwHEADNUM(0), dwHEADNUM_SELECT(0), dwHAIRNUM(0), dwHAIRNUM_SELECT(0)` → [`GLCONST_CHARCLASS`](../../../symbols/e8.md#sym-e83e4d1257252e0f72b21b45f5b1c0c4923122c1)
- [L155–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L155-L184) `GLCONST_CHARCLASS ( float _fHP_STR, float _fMP_SPI, float _fSP_STA, float _fHIT_DEX, float _fAVOID_DEX, float _fDEFENSE_DEX, float _fPA_POW, float _fSA_DEX, SCHARSTATS _fBEGIN_STATS, FCHARSTATS _fLVLUP_STATS, WORD _wBEGIN_AP, WORD _wBEGIN_DP, WORD _wBEGIN_PA, WORD _wBEGIN_SA, float _fLVLUP_AP, float _fLVLUP_DP, float _fLVLUP_PA, float _fLVLUP_SA ) : fWALKVELO(12), fRUNVELO(34), fHP_STR(_fHP_STR), fMP_SPI(_fMP_SPI), fSP_STA(_fSP_STA), fHIT_DEX(_fHIT_DEX), fAVOID_DEX(_fAVOID_DEX), fDEFENSE_DEX(_fDEFENSE_DEX), fPA_POW(_fPA_POW), fSA_DEX(_fSA_DEX), sBEGIN_STATS(_fBEGIN_STATS), sLVLUP_STATS(_fLVLUP_STATS), wBEGIN_AP(_wBEGIN_AP), wBEGIN_DP(_wBEGIN_DP), wBEGIN_PA(_wBEGIN_PA), wBEGIN_SA(_wBEGIN_SA), fLVLUP_AP(_fLVLUP_AP), fLVLUP_DP(_fLVLUP_DP), fLVLUP_PA(_fLVLUP_PA), fLVLUP_SA(_fLVLUP_SA)` → [`GLCONST_CHARCLASS`](../../../symbols/e8.md#sym-e83e4d1257252e0f72b21b45f5b1c0c4923122c1)
- [L186–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L186-L188) `~GLCONST_CHARCLASS()` → [`~GLCONST_CHARCLASS`](../../../symbols/d5.md#sym-d5ea765fb05be55f64f12b1e51d4f838f2d87fff)
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L192) `GLCONST_CHARCLASS& operator= ( GLCONST_CHARCLASS &Input )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L202–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L202-L208) `GLCLUBRANK () : m_dwMasterLvl(0), m_dwLivingPoint(0), m_dwPay(0), m_dwMember(0)` → [`GLCLUBRANK`](../../../symbols/5b.md#sym-5b24c1419c3e83366d66216dce2c79fc9acc6ce7)
- [L210–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L210-L216) `GLCLUBRANK ( DWORD dwMLvl, DWORD dwLP, DWORD dwPY, DWORD dwMem ) : m_dwMasterLvl(dwMLvl), m_dwLivingPoint(dwLP), m_dwPay(dwPY), m_dwMember(dwMem)` → [`GLCLUBRANK`](../../../symbols/5b.md#sym-5b24c1419c3e83366d66216dce2c79fc9acc6ce7)
- [L233–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L233-L245) `SPLAYERKILL () : dwLEVEL(0), dwNAME_COLOR(0), nPKPOINT(0), fPK_EXP_RATE(0), dwITEM_DROP_NUM(0), fITEM_DROP_RATE(0), fSHOP_2BUY_RATE(0), fSHOP_2SALE_RATE(0)` → [`SPLAYERKILL`](../../../symbols/0b.md#sym-0b3c01fd449bac590bf7e192adb70b3837c6cf0d)
- [L247–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L247-L261) `SPLAYERKILL ( DWORD _dwLEVEL, DWORD _dwNAME_COLOR, int _nPKPOINT, std::string _strNAME, float _fPK_EXP_RATE, DWORD _dwITEM_DROP_NUM, float _fITEM_DROP_RATE, float _fSHOP_2BUY_RATE, float _fSHOP_2SALE_RATE ) : dwLEVEL(_dwLEVEL), dwNAME_COLOR(_dwNAME_COLOR), nPKPOINT(_nPKPOINT), strNAME(_strNAME), fPK_EXP_RATE(_fPK_EXP_RATE), dwITEM_DROP_NUM(_dwITEM_DROP_NUM), fITEM_DROP_RATE(_fITEM_DROP_RATE), fSHOP_2BUY_RATE(_fSHOP_2BUY_RATE), fSHOP_2SALE_RATE(_fSHOP_2SALE_RATE)` → [`SPLAYERKILL`](../../../symbols/0b.md#sym-0b3c01fd449bac590bf7e192adb70b3837c6cf0d)
- [L263–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L263-L266) `SPLAYERKILL ( const SPLAYERKILL &value )` → [`SPLAYERKILL`](../../../symbols/0b.md#sym-0b3c01fd449bac590bf7e192adb70b3837c6cf0d)
- [L268–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L268-L283) `SPLAYERKILL& operator= ( const SPLAYERKILL &value )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L717–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L717-L723) `inline const char* GETSTRIKE_EFFECT ( EMELEMENT emELEMENT=EMELEMENT_SPIRIT )` → [`GETSTRIKE_EFFECT`](../../../symbols/64.md#sym-6472fec331ed2af499dd1d8fe64b19deb2aceb53)
- [L741–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L741-L745) `PETSTYLE () : wSTYLENum(0)` → [`PETSTYLE`](../../../symbols/a1.md#sym-a109ad2c57250e37961ac36246743c024ef8fe60)
- [L800–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L800-L804) `ATTEND_REWARD() : nComboDay ( 0 ) , idReward( NATIVEID_NULL() )` → [`ATTEND_REWARD`](../../../symbols/28.md#sym-2855ff2ddbcc1d1f3efb199f118c761317d042d0)

### GLCONST_CHARCLASS — [L116–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L116-L153)

`GLCONST_CHARCLASS () : fWALKVELO(12), fRUNVELO(34), fHP_STR(0), fMP_SPI(0), fSP_STA(0), fHIT_DEX(0), fAVOID_DEX(0), fPA_POW(0), fSA_DEX(0), fMA_DEX(0), fMA_SPI(0), fMA_INT(0), fCONV_AP(0), fCONV_DP(0), fCONV_PA(0), fCONV_SA(0), wBEGIN_AP(0), wBEGIN_DP(0), wBEGIN_PA(0), wBEGIN_SA(0), fLVLUP_AP(0), fLVLUP_DP(0), fLVLUP_PA(0), fLVLUP_SA(0), dwHEADNUM(0), dwHEADNUM_SELECT(0), dwHAIRNUM(0), dwHAIRNUM_SELECT(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCONST_CHARCLASS — [L155–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L155-L184)

`GLCONST_CHARCLASS ( float _fHP_STR, float _fMP_SPI, float _fSP_STA, float _fHIT_DEX, float _fAVOID_DEX, float _fDEFENSE_DEX, float _fPA_POW, float _fSA_DEX, SCHARSTATS _fBEGIN_STATS, FCHARSTATS _fLVLUP_STATS, WORD _wBEGIN_AP, WORD _wBEGIN_DP, WORD _wBEGIN_PA, WORD _wBEGIN_SA, float _fLVLUP_AP, float _fLVLUP_DP, float _fLVLUP_PA, float _fLVLUP_SA ) : fWALKVELO(12), fRUNVELO(34), fHP_STR(_fHP_STR), fMP_SPI(_fMP_SPI), fSP_STA(_fSP_STA), fHIT_DEX(_fHIT_DEX), fAVOID_DEX(_fAVOID_DEX), fDEFENSE_DEX(_fDEFENSE_DEX), fPA_POW(_fPA_POW), fSA_DEX(_fSA_DEX), sBEGIN_STATS(_fBEGIN_STATS), sLVLUP_STATS(_fLVLUP_STATS), wBEGIN_AP(_wBEGIN_AP), wBEGIN_DP(_wBEGIN_DP), wBEGIN_PA(_wBEGIN_PA), wBEGIN_SA(_wBEGIN_SA), fLVLUP_AP(_fLVLUP_AP), fLVLUP_DP(_fLVLUP_DP), fLVLUP_PA(_fLVLUP_PA), fLVLUP_SA(_fLVLUP_SA)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~GLCONST_CHARCLASS — [L186–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L186-L188)

`~GLCONST_CHARCLASS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator= — [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L192)

`GLCONST_CHARCLASS& operator= ( GLCONST_CHARCLASS &Input )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L192) **call_expression** `GASSERT(0)`

### GLCLUBRANK — [L202–208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L202-L208)

`GLCLUBRANK () : m_dwMasterLvl(0), m_dwLivingPoint(0), m_dwPay(0), m_dwMember(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLCLUBRANK — [L210–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L210-L216)

`GLCLUBRANK ( DWORD dwMLvl, DWORD dwLP, DWORD dwPY, DWORD dwMem ) : m_dwMasterLvl(dwMLvl), m_dwLivingPoint(dwLP), m_dwPay(dwPY), m_dwMember(dwMem)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SPLAYERKILL — [L233–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L233-L245)

`SPLAYERKILL () : dwLEVEL(0), dwNAME_COLOR(0), nPKPOINT(0), fPK_EXP_RATE(0), dwITEM_DROP_NUM(0), fITEM_DROP_RATE(0), fSHOP_2BUY_RATE(0), fSHOP_2SALE_RATE(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SPLAYERKILL — [L247–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L247-L261)

`SPLAYERKILL ( DWORD _dwLEVEL, DWORD _dwNAME_COLOR, int _nPKPOINT, std::string _strNAME, float _fPK_EXP_RATE, DWORD _dwITEM_DROP_NUM, float _fITEM_DROP_RATE, float _fSHOP_2BUY_RATE, float _fSHOP_2SALE_RATE ) : dwLEVEL(_dwLEVEL), dwNAME_COLOR(_dwNAME_COLOR), nPKPOINT(_nPKPOINT), strNAME(_strNAME), fPK_EXP_RATE(_fPK_EXP_RATE), dwITEM_DROP_NUM(_dwITEM_DROP_NUM), fITEM_DROP_RATE(_fITEM_DROP_RATE), fSHOP_2BUY_RATE(_fSHOP_2BUY_RATE), fSHOP_2SALE_RATE(_fSHOP_2SALE_RATE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SPLAYERKILL — [L263–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L263-L266)

`SPLAYERKILL ( const SPLAYERKILL &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator= — [L268–283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L268-L283)

`SPLAYERKILL& operator= ( const SPLAYERKILL &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L270) **assignment_expression** `dwLEVEL = value.dwLEVEL`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L271) **assignment_expression** `dwNAME_COLOR = value.dwNAME_COLOR`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L272) **assignment_expression** `nPKPOINT = value.nPKPOINT`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L273) **assignment_expression** `strNAME = value.strNAME`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L274) **assignment_expression** `fPK_EXP_RATE = value.fPK_EXP_RATE`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L276) **assignment_expression** `dwITEM_DROP_NUM = value.dwITEM_DROP_NUM`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L277) **assignment_expression** `fITEM_DROP_RATE = value.fITEM_DROP_RATE`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L279) **assignment_expression** `fSHOP_2BUY_RATE = value.fSHOP_2BUY_RATE`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L280) **assignment_expression** `fSHOP_2SALE_RATE = value.fSHOP_2SALE_RATE`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L282) **return_statement** `return *this;`

### GETSTRIKE_EFFECT — [L717–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L717-L723)

`inline const char* GETSTRIKE_EFFECT ( EMELEMENT emELEMENT=EMELEMENT_SPIRIT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L719) **binary_expression** `emELEMENT>=0`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L719) **call_expression** `GASSERT(emELEMENT>=0)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L720) **binary_expression** `emELEMENT<EMELEMENT_MAXNUM`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L720) **call_expression** `GASSERT(emELEMENT<EMELEMENT_MAXNUM)`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L722) **call_expression** `strSRIKE_ELMT_EFFECT[emELEMENT].c_str()`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L722) **return_statement** `return strSRIKE_ELMT_EFFECT[emELEMENT].c_str();`

### PETSTYLE — [L741–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L741-L745)

`PETSTYLE () : wSTYLENum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L744) **call_expression** `memset( wSTYLE_COLOR,0,sizeof(wSTYLE_COLOR))`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L744) **sizeof_expression** `sizeof(wSTYLE_COLOR)`

### ATTEND_REWARD — [L800–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L800-L804)

`ATTEND_REWARD() : nComboDay ( 0 ) , idReward( NATIVEID_NULL() )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L802) **call_expression** `NATIVEID_NULL()`

## Global, member initializer and inline expression evidence
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L352) **binary_expression** `GRADE_LIMIT_MAX-GRADE_HIGH`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L353) **binary_expression** `GRADE_LIMIT_MAX-GRADE_HIGH`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L354) **binary_expression** `GRADE_LIMIT_MAX-GRADE_HIGH`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L793) **init_declarator** `MAX_REWARD = 10`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L817) **init_declarator** `MAX_ROUND = 5`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L192), [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L719), [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L720)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L802)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L722)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L744)

## Lexical fallback (review macro or parser coverage)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L36) `MAX_SERVERCHAR = MAX_ONESERVERCHAR_NUM,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L37) `MAX_SELECTCHAR = 3,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L38) `MAX_VIEWRANGE = 300,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L41) `MAX_HEAD = 20,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L42) `MAX_HAIR = 20,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L44) `MAX_SCHOOL = 10,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L45) `MAX_LEVEL = 300,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L47) `MAX_CLUBSTORAGE = 5,`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L48) `MAX_CLUBRANK = 10,`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L50) `GRADE_NORMAL = 4,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L51) `GRADE_HIGH = 9,`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L52) `GRADE_LIMIT_MAX = 350,`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L111) `void LoadAniSet ( char* szSkinObj );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L114) `BOOL LOADFILE ( const char* szFileName );`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L292) `DIE_DECEXP_NUM = 30,`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L424) `enum { EMCONFT_RC_TYPENUM = 10, EMCONFT_STATE_TYPENUM = 8 };`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L437) `enum { EMPK_STATE_LEVEL = 5, };`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L470) `enum { EMSTATEBLOW_LEVEL_SIZE = 10, EMSTATEBLOW_LEVEL_BASE = 1, };`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L475) `enum { EXPTABLE_SIZE = 52, EXPTABLE_LVL = 19, EXPBASEINDEX = 10, EXP_LVL_STEP = 5,`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L476) `EXPTABLE_RANGE = 61, EXPTABLE_RANGE_BASE = 30 };`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L707) `BOOL LOADFILE ( char* szFileName, BOOL bServer=TRUE );`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L708) `BOOL EXP_LOADFILE ( char* szFileName );`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L710) `BOOL EXP_PC_LOADFILE ( char* szFileName );`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L711) `BOOL EXP_MAX_LOADFILE ( char* szFileName );`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L712) `BOOL EXP_MAX_2nd_LOADFILE ( char* szFileName );`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L717) `inline const char* GETSTRIKE_EFFECT ( EMELEMENT emELEMENT=EMELEMENT_SPIRIT )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L725) `const char* GETSCHOOLNAME ( WORD wSCHOOL );`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L837) `HRESULT LoadData ( BOOL bServer, bool bPastLoad = FALSE );`

## Parser issue locations
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h#L265) ERROR
