# RanSource/GMTool/Logic/GMToolData.h

Source: [RanSource/GMTool/Logic/GMToolData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h)

- Encoding: `utf-8-sig`; lines: 472
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L7) `map` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L9) `vector` — external/unresolved
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L10) `s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L12) `GLCharDefine.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L2-L3) **preproc_def** `#define _GMTOOL_DATA_STRUCT_`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L14-L15) **preproc_def** `#define MAX_PRESET_ITEM_ID 254 //max number of item presets`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L15-L16) **preproc_def** `#define MAX_PRESET_SKILL_ID 254 //max number of skill presets`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L17-L18) **preproc_def** `#define MIN_STRING_SEARCH 3 //minimum string size for search`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L19-L20) **preproc_def** `#define MAX_USER_ID 12`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L20-L21) **preproc_def** `#define MIN_USER_ID 3`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L21-L22) **preproc_def** `#define MAX_USER_PASS USR_PASS_LENGTH //max userpass size`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L22-L23) **preproc_def** `#define MIN_USER_PASS 3`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L24-L25) **preproc_def** `#define USR_EMAIL_LENGTH 50 //max size for useremail`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L26-L27) **preproc_def** `#define MAX_CHAR_ID 16`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L27-L28) **preproc_def** `#define MIN_CHAR_ID 4`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L29-L30) **preproc_def** `#define SHOP_ITEMNAME_LENGTH 100 //size of itemname text in shopitemmap`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L30-L31) **preproc_def** `#define SHOP_DURATION_LENGTH 50 //size of duration text in shopitemmap`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L31-L32) **preproc_def** `#define SHOP_ITEMIMAGE_LENGTH 300 //size of itemimage text in shopitemmap`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L32-L33) **preproc_def** `#define SHOP_ITEMCOMMENT_LENGTH 50 //size of itemcomment text in shopitemmap`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L34-L35) **preproc_def** `#define PET_NAME_LENGTH 20 //size of Pet Name text in PetInfo`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L35-L36) **preproc_def** `#define VEHICLE_NAME_LENGTH 20 //size of Vehicle Name text in VehicleInfo`
- [L38–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L38-L80) **struct_specifier** `SGMTOOL_PRESET_ITEM`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L40) **field_declaration** `WORD wID;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L41) **field_declaration** `std::string strNAME;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L42) **field_declaration** `BYTE cDAMAGE;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L43) **field_declaration** `BYTE cDEFENSE;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L44) **field_declaration** `BYTE cRESFIRE;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L45) **field_declaration** `BYTE cRESICE;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L46) **field_declaration** `BYTE cRESELECT;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L47) **field_declaration** `BYTE cRESPOISON;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L48) **field_declaration** `BYTE cRESSPIRIT;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L49) **field_declaration** `BYTE cOPTIONTYPE1;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L50) **field_declaration** `BYTE cOPTIONTYPE2;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L51) **field_declaration** `BYTE cOPTIONTYPE3;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L52) **field_declaration** `BYTE cOPTIONTYPE4;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L53) **field_declaration** `short nOPTIONVAL1;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L54) **field_declaration** `short nOPTIONVAL2;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L55) **field_declaration** `short nOPTIONVAL3;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L56) **field_declaration** `short nOPTIONVAL4;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L57) **field_declaration** `bool bNONDROP;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L82) **type_definition** `typedef std::map<WORD, SGMTOOL_PRESET_ITEM> SGMTOOL_PRESET_ITEM_MAP;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L83) **type_definition** `typedef SGMTOOL_PRESET_ITEM_MAP::iterator SGMTOOL_PRESET_ITEM_MAP_ITER;`
- [L85–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L85-L95) **struct_specifier** `SGMTOOL_PRESET_SKILL_DATA`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L87) **field_declaration** `SNATIVEID sSKILLID;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L88) **field_declaration** `WORD wLEVEL;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L98) **type_definition** `typedef std::map<DWORD, SGMTOOL_PRESET_SKILL_DATA> SGMTOOL_PRESET_SKILL_DATA_MAP;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L99) **type_definition** `typedef SGMTOOL_PRESET_SKILL_DATA_MAP::iterator SGMTOOL_PRESET_SKILL_DATA_MAP_ITER;`
- [L101–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L101-L112) **struct_specifier** `SGMTOOL_PRESET_SKILL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L103) **field_declaration** `WORD wID;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L104) **field_declaration** `std::string strNAME;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L105) **field_declaration** `SGMTOOL_PRESET_SKILL_DATA_MAP mapData;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L115) **type_definition** `typedef std::map<WORD, SGMTOOL_PRESET_SKILL> SGMTOOL_PRESET_SKILL_MAP;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L116) **type_definition** `typedef SGMTOOL_PRESET_SKILL_MAP::iterator SGMTOOL_PRESET_SKILL_MAP_ITER;`
- [L119–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L119-L133) **struct_specifier** `SGMTOOL_USER_GM`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L121) **field_declaration** `DWORD dwUserNum;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L122) **field_declaration** `TCHAR szUserID[USR_ID_LENGTH];`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L123) **field_declaration** `WORD wUserType;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L124) **field_declaration** `BOOL bValid;`
- [L136–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L136-L162) **struct_specifier** `SGMTOOL_USER_SIMPLE`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L138) **field_declaration** `DWORD dwUserNum;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L139) **field_declaration** `TCHAR szUserID[USR_ID_LENGTH];`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L140) **field_declaration** `TCHAR szUserEmail[USR_EMAIL_LENGTH];`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L141) **field_declaration** `WORD wUserType;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L142) **field_declaration** `BOOL bUserLoginState;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L143) **field_declaration** `BOOL bUserAvailable;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L144) **field_declaration** `BOOL bUserBlock;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L145) **field_declaration** `__time64_t tUserBlockDate;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L146) **field_declaration** `__time64_t tChatBlockDate;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L147) **field_declaration** `DWORD dwUserPoint;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L164) **type_definition** `typedef std::map<DWORD, SGMTOOL_USER_SIMPLE> SGMTOOL_USER_SIMPLE_MAP;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L165) **type_definition** `typedef SGMTOOL_USER_SIMPLE_MAP::iterator SGMTOOL_USER_SIMPLE_MAP_ITER;`
- [L168–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L168-L188) **struct_specifier** `SGMTOOL_USER_NEW`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L170) **field_declaration** `TCHAR szUserID[USR_ID_LENGTH];`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L171) **field_declaration** `TCHAR szUserPass[USR_PASS_LENGTH];`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L172) **field_declaration** `TCHAR szUserPass2[USR_PASS_LENGTH];`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L173) **field_declaration** `TCHAR szUserEmail[USR_EMAIL_LENGTH];`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L174) **field_declaration** `WORD wUserType;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L175) **field_declaration** `WORD wChaRemain;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L176) **field_declaration** `DWORD dwUserPoint;`
- [L191–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L191-L233) **struct_specifier** `SGMTOOL_DATA_USER`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L193) **field_declaration** `DWORD dwUserNum;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L194) **field_declaration** `TCHAR szUserID[USR_ID_LENGTH];`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L195) **field_declaration** `TCHAR szUserPass[USR_PASS_LENGTH];`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L196) **field_declaration** `TCHAR szUserPass2[USR_PASS_LENGTH];`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L197) **field_declaration** `TCHAR szUserEmail[USR_EMAIL_LENGTH];`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L198) **field_declaration** `WORD wUserType;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L199) **field_declaration** `BOOL bUserLoginState;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L200) **field_declaration** `BOOL bUserAvailable;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L201) **field_declaration** `WORD wChaRemain;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L202) **field_declaration** `DWORD dwUserPoint;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L203) **field_declaration** `BOOL bUserBlock;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L204) **field_declaration** `__time64_t tUserBlockDate;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L205) **field_declaration** `__time64_t tChatBlockDate;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L206) **field_declaration** `__time64_t tPremiumDate;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L209) **field_declaration** `__time64_t tCreateDate;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L210) **field_declaration** `__time64_t tLastLoginDate;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L211) **field_declaration** `WORD wServerGroup;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L212) **field_declaration** `WORD wServerNumber;`
- [L236–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L236-L246) **struct_specifier** `SGMTOOL_DATA_USER_IPLOG`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L238) **field_declaration** `TCHAR szLogIpAddress[KOR_USERIP];`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L239) **field_declaration** `__time64_t tLogDate;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L248) **type_definition** `typedef std::vector< SGMTOOL_DATA_USER_IPLOG> SGMTOOL_DATA_USER_IPLOG_VEC;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L249) **type_definition** `typedef SGMTOOL_DATA_USER_IPLOG_VEC::iterator SGMTOOL_DATA_USER_IPLOG_VEC_ITER;`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L251) **type_definition** `typedef std::map<std::string, SGMTOOL_DATA_USER_IPLOG> SGMTOOL_DATA_USER_IPLOG_MAP;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L252) **type_definition** `typedef SGMTOOL_DATA_USER_IPLOG_MAP::iterator SGMTOOL_DATA_USER_IPLOG_MAP_ITER;`
- [L255–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L255-L273) **struct_specifier** `SGMTOOL_DATA_USER_CHARACTERS`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L257) **field_declaration** `DWORD dwChaNum;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L258) **field_declaration** `TCHAR szChaName[CHR_ID_LENGTH];`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L259) **field_declaration** `WORD wChaClass;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L260) **field_declaration** `WORD wChaSchool;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L261) **field_declaration** `WORD wChaLevel;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L262) **field_declaration** `BOOL bChaDeleted;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L275) **type_definition** `typedef std::vector< SGMTOOL_DATA_USER_CHARACTERS> SGMTOOL_DATA_USER_CHARACTERS_VEC;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L276) **type_definition** `typedef SGMTOOL_DATA_USER_CHARACTERS_VEC::iterator SGMTOOL_DATA_USER_CHARACTERS_VEC_ITER;`
- [L279–301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L279-L301) **struct_specifier** `SGMTOOL_DATA_CHAR_SIMPLE`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L281) **field_declaration** `DWORD dwUserNum;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L282) **field_declaration** `DWORD dwChaNum;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L283) **field_declaration** `TCHAR szChaName[CHR_ID_LENGTH];`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L284) **field_declaration** `WORD wChaClass;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L285) **field_declaration** `WORD wChaSchool;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L286) **field_declaration** `WORD wChaLevel;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L287) **field_declaration** `BOOL bChaOnline;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L288) **field_declaration** `BOOL bChaDeleted;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L303) **type_definition** `typedef std::map<DWORD, SGMTOOL_DATA_CHAR_SIMPLE> SGMTOOL_DATA_CHAR_SIMPLE_MAP;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L304) **type_definition** `typedef SGMTOOL_DATA_CHAR_SIMPLE_MAP::iterator SGMTOOL_DATA_CHAR_SIMPLE_MAP_ITER;`
- [L307–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L307-L319) **struct_specifier** `SGMTOOL_SKILL_DATA_SELECTED`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L309) **field_declaration** `SNATIVEID sID;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L310) **field_declaration** `std::string strNAME;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L311) **field_declaration** `WORD wLEVEL;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L321) **type_definition** `typedef std::vector< SGMTOOL_SKILL_DATA_SELECTED> SGMTOOL_SKILL_DATA_SELECTED_VEC;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L322) **type_definition** `typedef SGMTOOL_SKILL_DATA_SELECTED_VEC::iterator SGMTOOL_SKILL_DATA_SELECTED_VEC_ITER;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L324) **type_definition** `typedef std::map<DWORD, SGMTOOL_SKILL_DATA_SELECTED> SGMTOOL_SKILL_DATA_SELECTED_MAP;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L325) **type_definition** `typedef SGMTOOL_SKILL_DATA_SELECTED_MAP::iterator SGMTOOL_SKILL_DATA_SELECTED_MAP_ITER;`
- [L327–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L327-L337) **struct_specifier** `SGMTOOL_SKILL_DATA_SELECTION`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L329) **field_declaration** `SNATIVEID sID;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L330) **field_declaration** `std::string strNAME;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L339) **type_definition** `typedef std::vector< SGMTOOL_SKILL_DATA_SELECTION> SGMTOOL_SKILL_DATA_SELECTION_VEC;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L340) **type_definition** `typedef SGMTOOL_SKILL_DATA_SELECTION_VEC::iterator SGMTOOL_SKILL_DATA_SELECTION_VEC_ITER;`
- [L344–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L344-L366) **struct_specifier** `SGMTOOL_USER_BANK_ITEM`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L346) **field_declaration** `DWORD dwPurKey;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L347) **field_declaration** `DWORD dwProductNum;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L348) **field_declaration** `DWORD dwPrice;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L349) **field_declaration** `__time64_t tPurchaseDate;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L352) **field_declaration** `TCHAR szItemName[SHOP_ITEMNAME_LENGTH];`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L353) **field_declaration** `WORD wItemMain;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L354) **field_declaration** `WORD wItemSub;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L368) **type_definition** `typedef std::map<DWORD, SGMTOOL_USER_BANK_ITEM> SGMTOOL_USER_BANK_ITEM_MAP;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L369) **type_definition** `typedef SGMTOOL_USER_BANK_ITEM_MAP::iterator SGMTOOL_USER_BANK_ITEM_MAP_ITER;`
- [L371–401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L371-L401) **struct_specifier** `SGMTOOL_SHOP_ITEM`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L373) **field_declaration** `DWORD dwProductNum;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L374) **field_declaration** `WORD wItemMain;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L375) **field_declaration** `WORD wItemSub;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L376) **field_declaration** `TCHAR szItemName[SHOP_ITEMNAME_LENGTH];`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L377) **field_declaration** `WORD wItemList;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L378) **field_declaration** `TCHAR szDuration[SHOP_DURATION_LENGTH];`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L379) **field_declaration** `DWORD dwCategory;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L380) **field_declaration** `DWORD dwItemStock;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L381) **field_declaration** `DWORD dwPriceType;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L382) **field_declaration** `TCHAR szItemImage[SHOP_ITEMIMAGE_LENGTH];`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L383) **field_declaration** `DWORD dwItemMoney;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L384) **field_declaration** `TCHAR szItemComment[SHOP_ITEMCOMMENT_LENGTH];`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L403) **type_definition** `typedef std::map<DWORD, SGMTOOL_SHOP_ITEM> SGMTOOL_SHOP_ITEM_MAP;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L404) **type_definition** `typedef SGMTOOL_SHOP_ITEM_MAP::iterator SGMTOOL_SHOP_ITEM_MAP_ITER;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L406) **type_definition** `typedef std::vector< SGMTOOL_SHOP_ITEM> SGMTOOL_SHOP_ITEM_VEC;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L407) **type_definition** `typedef SGMTOOL_SHOP_ITEM_VEC::iterator SGMTOOL_SHOP_ITEM_VEC_ITER;`
- [L410–425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L410-L425) **struct_specifier** `SGMTOOL_PETDATA_SIMPLE`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L412) **field_declaration** `DWORD dwPetNum;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L413) **field_declaration** `DWORD dwPetChaNum;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L414) **field_declaration** `TCHAR szPetName[PET_NAME_LENGTH];`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L415) **field_declaration** `SNATIVEID sIDPET;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L416) **field_declaration** `WORD wPetType;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L427) **type_definition** `typedef std::map<DWORD, SGMTOOL_PETDATA_SIMPLE> SGMTOOL_PETDATA_SIMPLE_MAP;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L428) **type_definition** `typedef SGMTOOL_PETDATA_SIMPLE_MAP::iterator SGMTOOL_PETDATA_SIMPLE_MAP_ITER;`
- [L430–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L430-L445) **struct_specifier** `SGMTOOL_VEHICLEDATA_SIMPLE`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L432) **field_declaration** `DWORD dwVehicleNum;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L433) **field_declaration** `DWORD dwVehicleChaNum;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L434) **field_declaration** `TCHAR szVehicleName[VEHICLE_NAME_LENGTH];`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L435) **field_declaration** `SNATIVEID sIDVEHICLE;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L436) **field_declaration** `WORD wVehicleType;`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L447) **type_definition** `typedef std::map<DWORD, SGMTOOL_VEHICLEDATA_SIMPLE> SGMTOOL_VEHICLEDATA_SIMPLE_MAP;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L448) **type_definition** `typedef SGMTOOL_VEHICLEDATA_SIMPLE_MAP::iterator SGMTOOL_VEHICLEDATA_SIMPLE_MAP_ITER;`
- [L451–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L451-L467) **struct_specifier** `SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L453) **field_declaration** `DWORD dwNum;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L454) **field_declaration** `DWORD dwChaNum;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L455) **field_declaration** `TCHAR szChaName[CHR_ID_LENGTH+1];`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L456) **field_declaration** `TCHAR szEPin[CHAR_EQUIPMENT_LOCK_PASS_SIZE+1];`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L457) **field_declaration** `__time64_t tDate;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L469) **type_definition** `typedef std::map<DWORD, SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE> SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE_MAP;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L470) **type_definition** `typedef SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE_MAP::iterator SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE_MAP_ITER;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L1) `#ifndef _GMTOOL_DATA_STRUCT_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L2) `#define _GMTOOL_DATA_STRUCT_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L6) `#endif`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L14) `#define MAX_PRESET_ITEM_ID 254`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L15) `#define MAX_PRESET_SKILL_ID 254`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L17) `#define MIN_STRING_SEARCH 3`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L19) `#define MAX_USER_ID 12`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L20) `#define MIN_USER_ID 3`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L21) `#define MAX_USER_PASS USR_PASS_LENGTH`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L22) `#define MIN_USER_PASS 3`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L24) `#define USR_EMAIL_LENGTH 50`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L26) `#define MAX_CHAR_ID 16`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L27) `#define MIN_CHAR_ID 4`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L29) `#define SHOP_ITEMNAME_LENGTH 100`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L30) `#define SHOP_DURATION_LENGTH 50`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L31) `#define SHOP_ITEMIMAGE_LENGTH 300`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L32) `#define SHOP_ITEMCOMMENT_LENGTH 50`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L34) `#define PET_NAME_LENGTH 20`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L35) `#define VEHICLE_NAME_LENGTH 20`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L472) `#endif`

## Function list
- [L59–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L59-L79) `SGMTOOL_PRESET_ITEM() : wID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESFIRE(0) , cRESICE(0) , cRESELECT(0) , cRESPOISON(0) , cRESSPIRIT(0) , cOPTIONTYPE1(0) , cOPTIONTYPE2(0) , cOPTIONTYPE3(0) , cOPTIONTYPE4(0) , nOPTIONVAL1(0) , nOPTIONVAL2(0) , nOPTIONVAL3(0) , nOPTIONVAL4(0) , bNONDROP( false )` → [`SGMTOOL_PRESET_ITEM`](../../../symbols/92.md#sym-92e0bddd46a8ab9b95d82b270e551df7772e5bcf)
- [L90–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L90-L94) `SGMTOOL_PRESET_SKILL_DATA() : sSKILLID(NATIVEID_NULL()) , wLEVEL(0)` → [`SGMTOOL_PRESET_SKILL_DATA`](../../../symbols/e3.md#sym-e3905ca0809f285e363eed2c33bf0fdc9da78ead)
- [L107–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L107-L111) `SGMTOOL_PRESET_SKILL() : wID(0)` → [`SGMTOOL_PRESET_SKILL`](../../../symbols/1b.md#sym-1b9ad7e8eac6ed649080640f2f282efe993f93c0)
- [L126–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L126-L132) `SGMTOOL_USER_GM() : dwUserNum(0) , wUserType(0) , bValid(FALSE)` → [`SGMTOOL_USER_GM`](../../../symbols/45.md#sym-45c298bb22853d4f208dc744d396517f35293a2e)
- [L149–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L149-L161) `SGMTOOL_USER_SIMPLE() : dwUserNum(0) , wUserType(0) , bUserLoginState(FALSE) , bUserAvailable(FALSE) , bUserBlock(FALSE) , tUserBlockDate(0) , tChatBlockDate(0) , dwUserPoint(0)` → [`SGMTOOL_USER_SIMPLE`](../../../symbols/a0.md#sym-a01d83de6447b70b1c412baab49622eccb71b936)
- [L178–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L178-L187) `SGMTOOL_USER_NEW() : wUserType(0) , wChaRemain(0) , dwUserPoint(0)` → [`SGMTOOL_USER_NEW`](../../../symbols/f3.md#sym-f339d699db4c90dd6df1682b76a18246380c826b)
- [L214–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L214-L232) `SGMTOOL_DATA_USER() : dwUserNum(0) , wUserType(0) , bUserLoginState(FALSE) , bUserAvailable(FALSE) , wChaRemain(0) , dwUserPoint(0) , bUserBlock(FALSE) , tUserBlockDate(0) , tChatBlockDate(0) , tPremiumDate(0) , wServerGroup(0) , wServerNumber(0)` → [`SGMTOOL_DATA_USER`](../../../symbols/87.md#sym-87f37fab57ae414127b644a8e75cbe6539187a35)
- [L241–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L241-L245) `SGMTOOL_DATA_USER_IPLOG() : tLogDate(0)` → [`SGMTOOL_DATA_USER_IPLOG`](../../../symbols/ac.md#sym-acadb2d1710d932a4bfae06141fb307be6b4f569)
- [L264–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L264-L272) `SGMTOOL_DATA_USER_CHARACTERS() : dwChaNum(0) , wChaClass(0) , wChaSchool(0) , wChaLevel(0) , bChaDeleted(FALSE)` → [`SGMTOOL_DATA_USER_CHARACTERS`](../../../symbols/de.md#sym-de1f478fe0bc1ca79fd38aca182110b3d3c0173e)
- [L290–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L290-L300) `SGMTOOL_DATA_CHAR_SIMPLE() : dwUserNum(0) , dwChaNum(0) , wChaClass(0) , wChaSchool(0) , wChaLevel(0) , bChaOnline(FALSE) , bChaDeleted(FALSE)` → [`SGMTOOL_DATA_CHAR_SIMPLE`](../../../symbols/00.md#sym-005b5c35ccafd455b9b3328107858de57ae30cb0)
- [L313–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L313-L318) `SGMTOOL_SKILL_DATA_SELECTED() : sID(NATIVEID_NULL()) , strNAME("<string>") , wLEVEL(0)` → [`SGMTOOL_SKILL_DATA_SELECTED`](../../../symbols/64.md#sym-64a2b4a6c6e739e27e8fa135a88d9b2125e80fdb)
- [L332–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L332-L336) `SGMTOOL_SKILL_DATA_SELECTION() : sID(NATIVEID_NULL()) , strNAME("<string>")` → [`SGMTOOL_SKILL_DATA_SELECTION`](../../../symbols/c0.md#sym-c0968e3836d6aa78180810e040a45acdf8913f31)
- [L356–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L356-L365) `SGMTOOL_USER_BANK_ITEM() : dwPurKey( 0 ) , dwProductNum( 0 ) , dwPrice( 0 ) , tPurchaseDate( 0 ) , wItemMain( SNATIVEID::ID_NULL ) , wItemSub( SNATIVEID::ID_NULL )` → [`SGMTOOL_USER_BANK_ITEM`](../../../symbols/46.md#sym-46db5a2f34b8ce51e132a9316010b3dde65d5039)
- [L386–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L386-L400) `SGMTOOL_SHOP_ITEM() : dwProductNum( SNATIVEID::ID_NULL ) , wItemMain( SNATIVEID::ID_NULL ) , wItemSub( SNATIVEID::ID_NULL ) , wItemList( 0 ) , dwCategory( 0 ) , dwItemStock( 0 ) , dwItemMoney( 0 ) , dwPriceType ( 0 )` → [`SGMTOOL_SHOP_ITEM`](../../../symbols/1d.md#sym-1db69da881ce0756be5f0b008b2f871b61af54af)
- [L418–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L418-L424) `SGMTOOL_PETDATA_SIMPLE () : dwPetNum(0) , dwPetChaNum(0) , wPetType( 0 )` → [`SGMTOOL_PETDATA_SIMPLE`](../../../symbols/6c.md#sym-6cf66d972f6fa272cdfdbd7bd9de393a380cf421)
- [L438–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L438-L444) `SGMTOOL_VEHICLEDATA_SIMPLE () : dwVehicleNum(0) , dwVehicleChaNum(0) , wVehicleType( 0 )` → [`SGMTOOL_VEHICLEDATA_SIMPLE`](../../../symbols/32.md#sym-32c5dd839c4190890a5b66aad6f1dbd56d164ff2)
- [L459–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L459-L466) `SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE () : dwNum(0) , dwChaNum(0) , tDate(0)` → [`SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE`](../../../symbols/4c.md#sym-4ca3c4f53ac2bd48bfe28a513850c86593ff3b27)

### SGMTOOL_PRESET_ITEM — [L59–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L59-L79)

`SGMTOOL_PRESET_ITEM() : wID(0) , cDAMAGE(0) , cDEFENSE(0) , cRESFIRE(0) , cRESICE(0) , cRESELECT(0) , cRESPOISON(0) , cRESSPIRIT(0) , cOPTIONTYPE1(0) , cOPTIONTYPE2(0) , cOPTIONTYPE3(0) , cOPTIONTYPE4(0) , nOPTIONVAL1(0) , nOPTIONVAL2(0) , nOPTIONVAL3(0) , nOPTIONVAL4(0) , bNONDROP( false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L78) **assignment_expression** `strNAME = "<string>"`

### SGMTOOL_PRESET_SKILL_DATA — [L90–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L90-L94)

`SGMTOOL_PRESET_SKILL_DATA() : sSKILLID(NATIVEID_NULL()) , wLEVEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L91) **call_expression** `NATIVEID_NULL()`

### SGMTOOL_PRESET_SKILL — [L107–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L107-L111)

`SGMTOOL_PRESET_SKILL() : wID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L110) **assignment_expression** `strNAME = "<string>"`

### SGMTOOL_USER_GM — [L126–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L126-L132)

`SGMTOOL_USER_GM() : dwUserNum(0) , wUserType(0) , bValid(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L131) **binary_expression** `sizeof(char)*USR_ID_LENGTH`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L131) **call_expression** `SecureZeroMemory( szUserID, sizeof(char)*USR_ID_LENGTH )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L131) **sizeof_expression** `sizeof(char)`

### SGMTOOL_USER_SIMPLE — [L149–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L149-L161)

`SGMTOOL_USER_SIMPLE() : dwUserNum(0) , wUserType(0) , bUserLoginState(FALSE) , bUserAvailable(FALSE) , bUserBlock(FALSE) , tUserBlockDate(0) , tChatBlockDate(0) , dwUserPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L159) **binary_expression** `sizeof(char)*USR_ID_LENGTH`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L159) **call_expression** `SecureZeroMemory( szUserID, sizeof(char)*USR_ID_LENGTH )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L159) **sizeof_expression** `sizeof(char)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L160) **binary_expression** `sizeof(char)*USR_EMAIL_LENGTH`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L160) **call_expression** `SecureZeroMemory( szUserEmail, sizeof(char)*USR_EMAIL_LENGTH )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L160) **sizeof_expression** `sizeof(char)`

### SGMTOOL_USER_NEW — [L178–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L178-L187)

`SGMTOOL_USER_NEW() : wUserType(0) , wChaRemain(0) , dwUserPoint(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L183) **binary_expression** `sizeof(char)*USR_ID_LENGTH`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L183) **call_expression** `memset( szUserID, 0, sizeof(char)*USR_ID_LENGTH )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L183) **sizeof_expression** `sizeof(char)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L184) **binary_expression** `sizeof(char)*USR_PASS_LENGTH`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L184) **call_expression** `memset( szUserPass, 0, sizeof(char)*USR_PASS_LENGTH )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L184) **sizeof_expression** `sizeof(char)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L185) **binary_expression** `sizeof(char)*USR_PASS_LENGTH`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L185) **call_expression** `memset( szUserPass2, 0, sizeof(char)*USR_PASS_LENGTH )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L185) **sizeof_expression** `sizeof(char)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L186) **binary_expression** `sizeof(char)*USR_EMAIL_LENGTH`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L186) **call_expression** `memset( szUserEmail, 0, sizeof(char)*USR_EMAIL_LENGTH )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L186) **sizeof_expression** `sizeof(char)`

### SGMTOOL_DATA_USER — [L214–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L214-L232)

`SGMTOOL_DATA_USER() : dwUserNum(0) , wUserType(0) , bUserLoginState(FALSE) , bUserAvailable(FALSE) , wChaRemain(0) , dwUserPoint(0) , bUserBlock(FALSE) , tUserBlockDate(0) , tChatBlockDate(0) , tPremiumDate(0) , wServerGroup(0) , wServerNumber(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L228) **binary_expression** `sizeof(char)*USR_ID_LENGTH`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L228) **call_expression** `memset( szUserID, 0, sizeof(char)*USR_ID_LENGTH )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L228) **sizeof_expression** `sizeof(char)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L229) **binary_expression** `sizeof(char)*USR_PASS_LENGTH`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L229) **call_expression** `memset( szUserPass, 0, sizeof(char)*USR_PASS_LENGTH )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L229) **sizeof_expression** `sizeof(char)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L230) **binary_expression** `sizeof(char)*USR_PASS_LENGTH`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L230) **call_expression** `memset( szUserPass2, 0, sizeof(char)*USR_PASS_LENGTH )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L230) **sizeof_expression** `sizeof(char)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L231) **binary_expression** `sizeof(char)*USR_EMAIL_LENGTH`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L231) **call_expression** `memset( szUserEmail, 0, sizeof(char)*USR_EMAIL_LENGTH )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L231) **sizeof_expression** `sizeof(char)`

### SGMTOOL_DATA_USER_IPLOG — [L241–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L241-L245)

`SGMTOOL_DATA_USER_IPLOG() : tLogDate(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L244) **binary_expression** `sizeof(char)*KOR_USERIP`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L244) **call_expression** `memset( szLogIpAddress, 0, sizeof(char)*KOR_USERIP )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L244) **sizeof_expression** `sizeof(char)`

### SGMTOOL_DATA_USER_CHARACTERS — [L264–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L264-L272)

`SGMTOOL_DATA_USER_CHARACTERS() : dwChaNum(0) , wChaClass(0) , wChaSchool(0) , wChaLevel(0) , bChaDeleted(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L271) **binary_expression** `sizeof(char)*CHR_ID_LENGTH`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L271) **call_expression** `memset( szChaName, 0, sizeof(char)*CHR_ID_LENGTH )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L271) **sizeof_expression** `sizeof(char)`

### SGMTOOL_DATA_CHAR_SIMPLE — [L290–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L290-L300)

`SGMTOOL_DATA_CHAR_SIMPLE() : dwUserNum(0) , dwChaNum(0) , wChaClass(0) , wChaSchool(0) , wChaLevel(0) , bChaOnline(FALSE) , bChaDeleted(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L299) **binary_expression** `sizeof(char)*CHR_ID_LENGTH`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L299) **call_expression** `memset( szChaName, 0, sizeof(char)*CHR_ID_LENGTH )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L299) **sizeof_expression** `sizeof(char)`

### SGMTOOL_SKILL_DATA_SELECTED — [L313–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L313-L318)

`SGMTOOL_SKILL_DATA_SELECTED() : sID(NATIVEID_NULL()) , strNAME("<string>") , wLEVEL(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L314) **call_expression** `NATIVEID_NULL()`

### SGMTOOL_SKILL_DATA_SELECTION — [L332–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L332-L336)

`SGMTOOL_SKILL_DATA_SELECTION() : sID(NATIVEID_NULL()) , strNAME("<string>")`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L333) **call_expression** `NATIVEID_NULL()`

### SGMTOOL_USER_BANK_ITEM — [L356–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L356-L365)

`SGMTOOL_USER_BANK_ITEM() : dwPurKey( 0 ) , dwProductNum( 0 ) , dwPrice( 0 ) , tPurchaseDate( 0 ) , wItemMain( SNATIVEID::ID_NULL ) , wItemSub( SNATIVEID::ID_NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L364) **binary_expression** `sizeof(char)*SHOP_ITEMNAME_LENGTH`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L364) **call_expression** `memset( szItemName, 0, sizeof(char)*SHOP_ITEMNAME_LENGTH )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L364) **sizeof_expression** `sizeof(char)`

### SGMTOOL_SHOP_ITEM — [L386–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L386-L400)

`SGMTOOL_SHOP_ITEM() : dwProductNum( SNATIVEID::ID_NULL ) , wItemMain( SNATIVEID::ID_NULL ) , wItemSub( SNATIVEID::ID_NULL ) , wItemList( 0 ) , dwCategory( 0 ) , dwItemStock( 0 ) , dwItemMoney( 0 ) , dwPriceType ( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L396) **binary_expression** `sizeof(char)*SHOP_ITEMNAME_LENGTH`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L396) **call_expression** `memset( szItemName, 0, sizeof(char)*SHOP_ITEMNAME_LENGTH )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L396) **sizeof_expression** `sizeof(char)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L397) **binary_expression** `sizeof(char)*SHOP_DURATION_LENGTH`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L397) **call_expression** `memset( szDuration, 0, sizeof(char)*SHOP_DURATION_LENGTH )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L397) **sizeof_expression** `sizeof(char)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L398) **binary_expression** `sizeof(char)*SHOP_ITEMIMAGE_LENGTH`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L398) **call_expression** `memset( szItemImage, 0, sizeof(char)*SHOP_ITEMIMAGE_LENGTH )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L398) **sizeof_expression** `sizeof(char)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L399) **binary_expression** `sizeof(char)*SHOP_ITEMCOMMENT_LENGTH`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L399) **call_expression** `memset( szItemComment, 0, sizeof(char)*SHOP_ITEMCOMMENT_LENGTH )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L399) **sizeof_expression** `sizeof(char)`

### SGMTOOL_PETDATA_SIMPLE — [L418–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L418-L424)

`SGMTOOL_PETDATA_SIMPLE () : dwPetNum(0) , dwPetChaNum(0) , wPetType( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L423) **binary_expression** `sizeof(char)*PET_NAME_LENGTH`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L423) **call_expression** `memset( szPetName, 0, sizeof(char)*PET_NAME_LENGTH )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L423) **sizeof_expression** `sizeof(char)`

### SGMTOOL_VEHICLEDATA_SIMPLE — [L438–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L438-L444)

`SGMTOOL_VEHICLEDATA_SIMPLE () : dwVehicleNum(0) , dwVehicleChaNum(0) , wVehicleType( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L443) **binary_expression** `sizeof(char)*VEHICLE_NAME_LENGTH`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L443) **call_expression** `memset( szVehicleName, 0, sizeof(char)*VEHICLE_NAME_LENGTH )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L443) **sizeof_expression** `sizeof(char)`

### SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE — [L459–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L459-L466)

`SGMTOOL_EQUIPMENT_LOCK_DATA_SIMPLE () : dwNum(0) , dwChaNum(0) , tDate(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L464) **binary_expression** `sizeof(char)*CHR_ID_LENGTH`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L464) **binary_expression** `sizeof(char)*CHR_ID_LENGTH+1`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L464) **call_expression** `memset( szChaName, 0, sizeof(char)*CHR_ID_LENGTH+1 )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L464) **sizeof_expression** `sizeof(char)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L465) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L465) **binary_expression** `sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L465) **call_expression** `memset( szEPin, 0, sizeof(char)*CHAR_EQUIPMENT_LOCK_PASS_SIZE+1 )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L465) **sizeof_expression** `sizeof(char)`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L4) **binary_expression** `_MSC_VER > 1000`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L455) **binary_expression** `CHR_ID_LENGTH+1`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L456) **binary_expression** `CHAR_EQUIPMENT_LOCK_PASS_SIZE+1`

## Call-name cross-reference candidates
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L91), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L314), [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L333)
- [`SecureZeroMemory`](../../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L131), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L159), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L160)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L185), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L186), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L228), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L229), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L230), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L231), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L244), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L271), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L299), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L364), [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L396), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L397), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L398), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L399), [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L423), [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L443), [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L464), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h#L465)
