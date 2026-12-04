# RanSource/Lib_Client/G-Logic/GLMapNode.h

Source: [RanSource/Lib_Client/G-Logic/GLMapNode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h)

- Encoding: `utf-8-sig`; lines: 225
- Parsed function definitions: 4; syntax errors: 2
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L7) `../../Lib_Engine/Common/ByteStream.h` — relative-exact: [RanSource/Lib_Engine/Common/ByteStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteStream.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L9) `../../Lib_Engine/Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L10) `./GLLevelFile.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLevelFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFile.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L2-L3) **preproc_def** `#define GLMAPNODE_H_`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L15) **enumerator** `MAP_NAME_MAX = 16`
- [L18–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L18-L109) **struct_specifier** `SMAPNODE_DATA`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L20) **enumerator** `VERSION = 0x0203`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L22) **field_declaration** `bool bUsed;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L23) **field_declaration** `std::string strFile;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L24) **field_declaration** `SNATIVEID sNativeID;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L25) **field_declaration** `DWORD dwFieldSID;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L27) **field_declaration** `bool bPeaceZone;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L28) **field_declaration** `bool bCommission;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L29) **field_declaration** `bool bPKZone;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L30) **field_declaration** `bool bFreePK;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L31) **field_declaration** `bool bItemDrop;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L32) **field_declaration** `bool bMove;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L33) **field_declaration** `bool bRestart;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L34) **field_declaration** `bool bPetActivity;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L35) **field_declaration** `bool bDECEXP;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L36) **field_declaration** `bool bVehicleActivity;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L37) **field_declaration** `bool bClubBattleZone;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L38) **field_declaration** `bool bInstantMap;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L39) **field_declaration** `bool bQBoxEnable;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L40) **field_declaration** `bool bLunchBoxForbid;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L41) **field_declaration** `bool bCPReset;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L42) **field_declaration** `bool bPKMap;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L44) **field_declaration** `bool bUIMapSelect;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L45) **field_declaration** `bool bUIMapInfo;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L46) **field_declaration** `bool bClubPKRecord;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L47) **field_declaration** `bool bOpenPrivateMarket;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L48) **field_declaration** `bool bPartySparring;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L51) **field_declaration** `bool bBlockTaxi;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L52) **field_declaration** `bool bBlockFriendCard;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L53) **field_declaration** `bool bBlockRecall;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L54) **field_declaration** `bool bBlockTeleport;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L57) **field_declaration** `bool bDisableSystemBuffs;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L60) **field_declaration** `bool bBlockHPPotion;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L62) **field_declaration** `std::string strMapName;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L63) **field_declaration** `std::string strBGM;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L64) **field_declaration** `std::string strLoadingImageName;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L107) **field_declaration** `BOOL LOAD ( basestream &SFile );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L108) **field_declaration** `BOOL SAVE ( CSerialFile &SFile );`
- [L111–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L111-L223) **struct_specifier** `SMAPNODE`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L113) **field_declaration** `std::string strFile;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L114) **field_declaration** `SNATIVEID sNativeID;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L115) **field_declaration** `DWORD dwFieldSID;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L117) **field_declaration** `bool bPeaceZone;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L118) **field_declaration** `bool bCommission;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L119) **field_declaration** `bool bPKZone;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L120) **field_declaration** `bool bFreePK;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L121) **field_declaration** `bool bItemDrop;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L122) **field_declaration** `bool bMove;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L123) **field_declaration** `bool bRestart;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L124) **field_declaration** `bool bPetActivity;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L125) **field_declaration** `bool bDECEXP;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L126) **field_declaration** `bool bVehicleActivity;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L127) **field_declaration** `bool bClubBattleZone;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L128) **field_declaration** `bool bInstantMap;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L129) **field_declaration** `bool bQBoxEnable;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L130) **field_declaration** `bool bLunchBoxForbid;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L131) **field_declaration** `bool bCPReset;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L132) **field_declaration** `bool bPKMap;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L134) **field_declaration** `bool bUIMapSelect;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L135) **field_declaration** `bool bUIMapInfo;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L136) **field_declaration** `bool bClubPKRecord;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L137) **field_declaration** `bool bOpenPrivateMarket;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L138) **field_declaration** `bool bPartySparring;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L141) **field_declaration** `bool bBlockTaxi;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L142) **field_declaration** `bool bBlockFriendCard;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L143) **field_declaration** `bool bBlockRecall;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L144) **field_declaration** `bool bBlockTeleport;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L146) **field_declaration** `std::string strMapName;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L147) **field_declaration** `std::string strBGM;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L148) **field_declaration** `std::string strLoadingImageName;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L150) **field_declaration** `bool bBattleZone;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L151) **field_declaration** `bool bCDMZone;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L152) **field_declaration** `bool bPVPTyrannyZone;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L153) **field_declaration** `bool bPVPSchoolWarsZone;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L154) **field_declaration** `bool bPVPCaptureTheFlagZone;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L157) **field_declaration** `bool bDisableSystemBuffs;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L160) **field_declaration** `bool bBlockHPPotion;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L162) **field_declaration** `SLEVEL_REQUIRE sLEVEL_REQUIRE;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L163) **field_declaration** `SLEVEL_ETC_FUNC sLEVEL_ETC_FUNC;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L214) **field_declaration** `SMAPNODE& operator = ( const SMAPNODE& value );`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L222) **field_declaration** `SMAPNODE& operator = ( const SMAPNODE_DATA& value );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L1) `#ifndef GLMAPNODE_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L2) `#define GLMAPNODE_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L6) `#endif`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L225) `#endif`

## Function list
- [L66–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L66-L105) `SMAPNODE_DATA () : bUsed(false), dwFieldSID(0), bPeaceZone(false), bCommission(false), bPKZone(false), bFreePK(false), bItemDrop(false), bMove(false), bRestart(false), bDECEXP(true), bPetActivity(false), bVehicleActivity(false), bClubBattleZone(false), bInstantMap(false), bQBoxEnable(false), bLunchBoxForbid(false), bCPReset(false), /*combatpoint logic, Juver, 2017/05/29 */ bPKMap(false), bUIMapSelect(false), bUIMapInfo(false), bClubPKRecord(false), bOpenPrivateMarket(false), /* map private market setting, Juver, 2017/10/02 */ bPartySparring(false), /*map move settings, Juver, 2017/11/24 */ bBlockTaxi(false), bBlockFriendCard(false), bBlockRecall(false), bBlockTeleport(false), /*global buffs map setting, Juver, 2018/01/23 */ bDisableSystemBuffs(false), /*hp potion map setting, Juver, 2018/01/23 */ bBlockHPPotion(false)` → [`SMAPNODE_DATA`](../../../symbols/8c.md#sym-8c75116849d17a61a6b9a2de7eea36413a3a9987)
- [L165–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L165-L207) `SMAPNODE () : dwFieldSID(0), bPeaceZone(false), bCommission(false), bPKZone(false), bFreePK(false), bItemDrop(false), bMove(false), bRestart(false), bDECEXP(true), bPetActivity(false), bVehicleActivity(false), bClubBattleZone(false), bInstantMap(false), bQBoxEnable(false), bLunchBoxForbid(false), bCPReset(false), /*combatpoint logic, Juver, 2017/05/29 */ bPKMap(false), bUIMapSelect(false), bUIMapInfo(false), bClubPKRecord(false), bOpenPrivateMarket(false), /* map private market setting, Juver, 2017/10/02 */ bPartySparring(false), /*map move settings, Juver, 2017/11/24 */ bBlockTaxi(false), bBlockFriendCard(false), bBlockRecall(false), bBlockTeleport(false), /*global buffs map setting, Juver, 2018/01/23 */ bDisableSystemBuffs(false), /*hp potion map setting, Juver, 2018/01/23 */ bBlockHPPotion(false), bBattleZone(false), bCDMZone(false), bPVPTyrannyZone(false), /*pvp tyranny, Juver, 2017/08/25 */ bPVPSchoolWarsZone(false), /*school wars, Juver, 2018/01/19 */ bPVPCaptureTheFlagZone(false) /*pvp capture the flag, Juver, 2018/01/24 */` → [`SMAPNODE`](../../../symbols/f7.md#sym-f73d8700baf286f41fd62f1ec47b1afa8438aa92)
- [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L209-L212) `SMAPNODE ( const SMAPNODE& value )` → [`SMAPNODE`](../../../symbols/f7.md#sym-f73d8700baf286f41fd62f1ec47b1afa8438aa92)
- [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L217-L220) `SMAPNODE ( const SMAPNODE_DATA& value )` → [`SMAPNODE`](../../../symbols/f7.md#sym-f73d8700baf286f41fd62f1ec47b1afa8438aa92)

### SMAPNODE_DATA — [L66–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L66-L105)

`SMAPNODE_DATA () : bUsed(false), dwFieldSID(0), bPeaceZone(false), bCommission(false), bPKZone(false), bFreePK(false), bItemDrop(false), bMove(false), bRestart(false), bDECEXP(true), bPetActivity(false), bVehicleActivity(false), bClubBattleZone(false), bInstantMap(false), bQBoxEnable(false), bLunchBoxForbid(false), bCPReset(false), /*combatpoint logic, Juver, 2017/05/29 */ bPKMap(false), bUIMapSelect(false), bUIMapInfo(false), bClubPKRecord(false), bOpenPrivateMarket(false), /* map private market setting, Juver, 2017/10/02 */ bPartySparring(false), /*map move settings, Juver, 2017/11/24 */ bBlockTaxi(false), bBlockFriendCard(false), bBlockRecall(false), bBlockTeleport(false), /*global buffs map setting, Juver, 2018/01/23 */ bDisableSystemBuffs(false), /*hp potion map setting, Juver, 2018/01/23 */ bBlockHPPotion(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMAPNODE — [L165–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L165-L207)

`SMAPNODE () : dwFieldSID(0), bPeaceZone(false), bCommission(false), bPKZone(false), bFreePK(false), bItemDrop(false), bMove(false), bRestart(false), bDECEXP(true), bPetActivity(false), bVehicleActivity(false), bClubBattleZone(false), bInstantMap(false), bQBoxEnable(false), bLunchBoxForbid(false), bCPReset(false), /*combatpoint logic, Juver, 2017/05/29 */ bPKMap(false), bUIMapSelect(false), bUIMapInfo(false), bClubPKRecord(false), bOpenPrivateMarket(false), /* map private market setting, Juver, 2017/10/02 */ bPartySparring(false), /*map move settings, Juver, 2017/11/24 */ bBlockTaxi(false), bBlockFriendCard(false), bBlockRecall(false), bBlockTeleport(false), /*global buffs map setting, Juver, 2018/01/23 */ bDisableSystemBuffs(false), /*hp potion map setting, Juver, 2018/01/23 */ bBlockHPPotion(false), bBattleZone(false), bCDMZone(false), bPVPTyrannyZone(false), /*pvp tyranny, Juver, 2017/08/25 */ bPVPSchoolWarsZone(false), /*school wars, Juver, 2018/01/19 */ bPVPCaptureTheFlagZone(false) /*pvp capture the flag, Juver, 2018/01/24 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMAPNODE — [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L209-L212)

`SMAPNODE ( const SMAPNODE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMAPNODE — [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L217-L220)

`SMAPNODE ( const SMAPNODE_DATA& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L4) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L15) `MAP_NAME_MAX = 16,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L20) `enum { VERSION = 0x0203 };`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L211) `operator = ( value );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L214) `SMAPNODE& operator = ( const SMAPNODE& value );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L219) `operator = ( value );`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L222) `SMAPNODE& operator = ( const SMAPNODE_DATA& value );`

## Parser issue locations
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L211) ERROR
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapNode.h#L219) ERROR
