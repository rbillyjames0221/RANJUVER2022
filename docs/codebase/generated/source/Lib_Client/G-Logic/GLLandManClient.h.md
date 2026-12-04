# RanSource/Lib_Client/G-Logic/GLLandManClient.h

Source: [RanSource/Lib_Client/G-Logic/GLLandManClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h)

- Encoding: `cp949`; lines: 291
- Parsed function definitions: 20; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L7) `string` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L9) `map` — external/unresolved
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L10) `./GLCharClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharClient.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L12) `./GLCrowClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrowClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowClient.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L13) `./GLMaterialClient.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLMaterialClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterialClient.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L14) `./GLLevelFile.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLevelFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFile.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L15) `./GLMoney.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLMoney.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMoney.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L16) `./GLAnyPet.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAnyPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnyPet.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L17) `./GLAnySummon.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLAnySummon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLAnySummon.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L18) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L20) `../../Lib_Engine/DxOctree/DxLandMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L2-L3) **preproc_def** `#define GLLANDMANCLIENT_H_`
- [L32–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L32-L55) **class_specifier** `GLClientNode`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L35) **field_declaration** `ITEMCLIENTDROPLIST m_ItemList;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L36) **field_declaration** `MONEYCLIENTDROPLIST m_MoneyList;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L38) **field_declaration** `GLCHARCLIENTLIST m_PCList;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L39) **field_declaration** `GLCROWCLIENTLIST m_CROWList;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L40) **field_declaration** `GLMATERIALCLIENTLIST m_MaterailList;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L43) **field_declaration** `GLANYPETLIST m_PETList;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L46) **field_declaration** `GLANYSUMMONLIST m_SummonList;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L56) **type_definition** `typedef SQUADNODE<GLClientNode> CLIENTQUADNODE;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L57) **type_definition** `typedef GLQuadTree<GLClientNode> CLIENTQUADTREE;`
- [L59–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L59-L238) **class_specifier** `GLLandManClient`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L62) **type_definition** `typedef std::map<std::string,GLCharClient*> CHARMAP;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L63) **type_definition** `typedef CHARMAP::iterator CHARMAP_ITER;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L65) **type_definition** `typedef std::map<DWORD,GLCharClient*> CHARMAPID;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L66) **type_definition** `typedef CHARMAPID::iterator CHARMAPID_ITER;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L68) **type_definition** `typedef std::map<DWORD,GLAnyPet*> PETMAPID;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L69) **type_definition** `typedef PETMAPID::iterator PETMAPID_ITER;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L72) **type_definition** `typedef std::map<DWORD,GLAnySummon*> SUMMONMAPID;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L73) **type_definition** `typedef SUMMONMAPID::iterator SUMMONMAPID_ITER;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L76) **field_declaration** `BOOL m_bPeaceZone;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L77) **field_declaration** `float m_fAge;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L79) **field_declaration** `bool m_bClubBattle;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L80) **field_declaration** `bool m_bClubBattleHall;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L81) **field_declaration** `float m_fCommission;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L83) **field_declaration** `bool m_bClubDeathMatch;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L84) **field_declaration** `bool m_bClubDeathMatchHall;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L86) **field_declaration** `DWORD m_dwGuidClub;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L87) **field_declaration** `DWORD m_dwGuidClubMarkVer;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L88) **field_declaration** `char m_szGuidClubName[CHAR_SZNAME];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L90) **field_declaration** `bool m_bPVPTyrannyMap;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L91) **field_declaration** `bool m_bPVPSchoolWarsMap;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L92) **field_declaration** `bool m_bPVPCaptureTheFlagMap;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L95) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L96) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L98) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L99) **field_declaration** `DxLandMan m_LandMan;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L100) **field_declaration** `CLIENTQUADTREE m_LandTree;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L103) **field_declaration** `DWORD m_dwCOUNT;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L104) **field_declaration** `PITEMCLIENTDROP m_ItemArray[MAXITEM];`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L105) **field_declaration** `ITEMCLIENTDROPLIST m_GlobItemList;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L107) **field_declaration** `PMONEYCLIENTDROP m_MoneyArray[MAXMONEY];`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L108) **field_declaration** `MONEYCLIENTDROPLIST m_GlobMoneyList;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L110) **field_declaration** `PGLCROWCLIENT m_CROWArray[MAXCROW];`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L111) **field_declaration** `GLCROWCLIENTLIST m_GlobCROWList;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L113) **field_declaration** `PGLMATERIALCLIENT m_MaterialArray[MAXCROW];`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L114) **field_declaration** `GLMATERIALCLIENTLIST m_GlobMaterialList;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L116) **field_declaration** `GLCHARCLIENTLIST m_GlobPCList;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L119) **field_declaration** `GLANYPETLIST m_GlobAnyPetList;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L120) **field_declaration** `PETMAPID m_PETArray;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L123) **field_declaration** `GLANYSUMMONLIST m_GlobAnySummonList;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L124) **field_declaration** `SUMMONMAPID m_SummonArray;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L126) **field_declaration** `CHARMAPID m_PCArray;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L127) **field_declaration** `CHARMAP m_mapPC;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L130) **field_declaration** `BOOL DropItem ( SDROP_CLIENT_ITEM *pItemDrop );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L131) **field_declaration** `BOOL DropMoney ( LONGLONG lnAmount, D3DXVECTOR3 vPos, DWORD dwGlobID, float fAge );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L133) **field_declaration** `BOOL DropCrow ( SDROP_CROW *pCrowDrop );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L134) **field_declaration** `BOOL DropChar ( SDROP_CHAR *pCharDrop );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L135) **field_declaration** `BOOL DropMaterial ( SDROP_MATERIAL *pCrowDrop );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L138) **field_declaration** `BOOL DropOutItem ( DWORD dwGlobID );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L139) **field_declaration** `BOOL DropOutMoney ( DWORD dwGlobID );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L141) **field_declaration** `BOOL DropOutCrow ( DWORD dwGlobID );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L142) **field_declaration** `BOOL DropOutChar ( DWORD dwGlobID );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L143) **field_declaration** `BOOL DropOutMaterial ( DWORD dwGlobID );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L146) **field_declaration** `BOOL DropPet ( PSDROPPET pPet );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L147) **field_declaration** `BOOL CreateAnyPet ( PSDROPPET pPet );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L148) **field_declaration** `BOOL DropOutPet ( DWORD dwGUID );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L149) **field_declaration** `PGLANYPET GetPet ( DWORD dwGUID );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L152) **field_declaration** `BOOL DropSummon ( PSDROPSUMMON pSummon );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L153) **field_declaration** `BOOL CreateAnySummon ( PSDROPSUMMON pSummon );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L154) **field_declaration** `BOOL DropOutSummon ( DWORD dwGUID );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L155) **field_declaration** `PGLANYSUMMON GetSummon ( DWORD dwGUID );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L157) **field_declaration** `HRESULT ClearDropObj ();`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L159) **field_declaration** `BOOL ResetClientObjects ();`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L162) **field_declaration** `BOOL ChangeCharMap( char* szOldName, char* szNewName );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L165) **field_declaration** `PITEMCLIENTDROP GetItem ( DWORD dwGlobID );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L166) **field_declaration** `PMONEYCLIENTDROP GetMoney ( DWORD dwGlobID );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L168) **field_declaration** `PGLCROWCLIENT GetCrow ( DWORD dwID );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L169) **field_declaration** `PGLCHARCLIENT GetChar ( DWORD dwID );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L170) **field_declaration** `PGLMATERIALCLIENT GetMaterial ( DWORD dwID );`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L172) **field_declaration** `PGLCHARCLIENT FindChar ( std::string strName );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L173) **field_declaration** `PGLCHARCLIENT FindChar ( DWORD dwID );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L176) **field_declaration** `void SETITEM_PICKDELAY ( DWORD dwGlobID );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L177) **field_declaration** `void SETMONEY_PICKDELAY ( DWORD dwGlobID );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L180) **field_declaration** `BOOL ISITEM_PICKDELAY ( DWORD dwGlobID );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L181) **field_declaration** `BOOL ISMONEY_PICKDELAY ( DWORD dwGlobID );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L184) **field_declaration** `WORD GetTargetBodyRadius ( const STARGETID &sTargetID );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L187) **field_declaration** `void DisplayAllUser ();`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L206) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L208) **field_declaration** `HRESULT Render ( CLIPVOLUME &CV );`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L209) **field_declaration** `HRESULT Render_MobItem ( CLIPVOLUME &CV );`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L210) **field_declaration** `HRESULT Render_EFF ( CLIPVOLUME &CV );`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L211) **field_declaration** `void RenderPickAlpha();`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L214) **field_declaration** `HRESULT Create ( const char* szSetFileName, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 &vBasicPos, SNATIVEID* pMapID=NULL, BOOL bPeaceZone=FALSE );`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L215) **field_declaration** `HRESULT ActiveMap ();`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L216) **field_declaration** `void CleanUp ();`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L218) **field_declaration** `HRESULT ClientUpdate(D3DXVECTOR3 myPos , D3DXVECTOR3 myDir, DWORD myPassenger, DWORD myID );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L219) **field_declaration** `HRESULT ClientUpdate();`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L222) **field_declaration** `BOOL LoadFile ( const char *szFile );`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L225) **field_declaration** `HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L226) **field_declaration** `HRESULT RestoreDeviceObjects();`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L228) **field_declaration** `HRESULT InvalidateDeviceObjects();`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L229) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L232) **declaration** `GLLandManClient(void);`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L233) **declaration** `~GLLandManClient(void);`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L236) **field_declaration** `static GLLandManClient& GetInstance();`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L239) **type_definition** `typedef GLLandManClient* PLANDMANCLIENT;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L1) `#ifndef GLLANDMANCLIENT_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L2) `#define GLLANDMANCLIENT_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L6) `#endif`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L291) `#endif`

## Function list
- [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L49-L51) `GLClientNode ()` → [`GLClientNode`](../../../symbols/bc.md#sym-bc75014909c7f65dd1bc76803899f06c8f95ffb9)
- [L52–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L52-L54) `~GLClientNode ()` → [`~GLClientNode`](../../../symbols/0d.md#sym-0d629d2956cc42291fb2ba1f0bff120c7d484824)
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L190) `const char* GetGLLandName ()` → [`GetGLLandName`](../../../symbols/8b.md#sym-8b63da348635c265a84476b5e5ff82cf985b1474)
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L193) `DxLandMan* GetLandMan ()` → [`GetLandMan`](../../../symbols/25.md#sym-254250d40385eee2407b6f59faa28de1d748b0cf)
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L194) `NavigationMesh* GetNaviMesh ()` → [`GetNaviMesh`](../../../symbols/6a.md#sym-6a09ce53345c36262de464c385f9d96d87fe597b)
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L195) `CLIENTQUADTREE* GetLandTree ()` → [`GetLandTree`](../../../symbols/c6.md#sym-c6fc05f52012f829dda62253ff8890484a984708)
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L196) `GLCROWCLIENTLIST* GetCrowList ()` → [`GetCrowList`](../../../symbols/fe.md#sym-fe094784566888ae1308f49b800d0d663b3f2d42)
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L197) `GLMATERIALCLIENTLIST* GetMaterialList ()` → [`GetMaterialList`](../../../symbols/c6.md#sym-c68a8a1627d67e3bfef6bf45b571c71007374ec8)
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L198) `GLCHARCLIENTLIST* GetCharList ()` → [`GetCharList`](../../../symbols/77.md#sym-776eba806020a837d6082d58e53b3618d81713df)
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L199) `GLANYSUMMONLIST* GetSummonList ()` → [`GetSummonList`](../../../symbols/2a.md#sym-2ae8a940431cc1c7bb8e386b71ea9eeb19e4e195)
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L200) `ITEMCLIENTDROPLIST* GetItemList ()` → [`GetItemList`](../../../symbols/de.md#sym-ded3c68851cbd6eae29d3ef0e888d7e10830643e)
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L201) `MONEYCLIENTDROPLIST* GetMoneyList ()` → [`GetMoneyList`](../../../symbols/e0.md#sym-e0bf5b2a5850a8b7388a465ca1567d1fc2c3ca20)
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L203) `BOOL IsPeaceZone ()` → [`IsPeaceZone`](../../../symbols/2a.md#sym-2a090f00db179a0c090dfbc7685abef82493130a)
- [L243–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L243-L249) `inline PGLCHARCLIENT GLLandManClient::GetChar ( DWORD dwID )` → [`GetChar`](../../../symbols/ff.md#sym-ff1e53c965210183a3567ac7d7f481777fb5b5bf)
- [L251–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L251-L255) `inline PGLCROWCLIENT GLLandManClient::GetCrow ( DWORD dwID )` → [`GetCrow`](../../../symbols/53.md#sym-533cca72b2f9296820aaf7f2c82d5f1459da7de5)
- [L257–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L257-L261) `inline PGLMATERIALCLIENT GLLandManClient::GetMaterial ( DWORD dwID )` → [`GetMaterial`](../../../symbols/53.md#sym-537bda363be329b996b373a746b2c4336c20757f)
- [L263–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L263-L267) `inline PITEMCLIENTDROP GLLandManClient::GetItem ( DWORD dwGlobID )` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L269–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L269-L273) `inline PMONEYCLIENTDROP GLLandManClient::GetMoney ( DWORD dwGlobID )` → [`GetMoney`](../../../symbols/1e.md#sym-1e1a7918ed9e0d265259dc01bdf0cdf8c25b87ce)
- [L275–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L275-L281) `inline PGLANYPET GLLandManClient::GetPet ( DWORD dwGUID )` → [`GetPet`](../../../symbols/05.md#sym-05cd7460396a1c3cc1ccaf4f3959256c1d415393)
- [L283–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L283-L289) `inline PGLANYSUMMON GLLandManClient::GetSummon ( DWORD dwGUID )` → [`GetSummon`](../../../symbols/89.md#sym-89058e7affe31b182b1d7c4c8a5197948bc0a525)

### GLClientNode — [L49–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L49-L51)

`GLClientNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~GLClientNode — [L52–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L52-L54)

`~GLClientNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetGLLandName — [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L190)

`const char* GetGLLandName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L190) **call_expression** `m_strFileName.c_str()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L190) **return_statement** `return m_strFileName.c_str();`

### GetLandMan — [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L193)

`DxLandMan* GetLandMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L193) **return_statement** `return &m_LandMan;`

### GetNaviMesh — [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L194)

`NavigationMesh* GetNaviMesh ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L194) **call_expression** `m_LandMan.GetNaviMesh()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L194) **return_statement** `return m_LandMan.GetNaviMesh();`

### GetLandTree — [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L195)

`CLIENTQUADTREE* GetLandTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L195) **return_statement** `return &m_LandTree;`

### GetCrowList — [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L196)

`GLCROWCLIENTLIST* GetCrowList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L196) **return_statement** `return &m_GlobCROWList;`

### GetMaterialList — [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L197)

`GLMATERIALCLIENTLIST* GetMaterialList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L197) **return_statement** `return &m_GlobMaterialList;`

### GetCharList — [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L198)

`GLCHARCLIENTLIST* GetCharList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L198) **return_statement** `return &m_GlobPCList;`

### GetSummonList — [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L199)

`GLANYSUMMONLIST* GetSummonList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L199) **return_statement** `return &m_GlobAnySummonList;`

### GetItemList — [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L200)

`ITEMCLIENTDROPLIST* GetItemList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L200) **return_statement** `return &m_GlobItemList;`

### GetMoneyList — [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L201)

`MONEYCLIENTDROPLIST* GetMoneyList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L201) **return_statement** `return &m_GlobMoneyList;`

### IsPeaceZone — [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L203)

`BOOL IsPeaceZone ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L203) **return_statement** `return m_bPeaceZone;`

### GLLandManClient::GetChar — [L243–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L243-L249)

`inline PGLCHARCLIENT GLLandManClient::GetChar ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L245) **call_expression** `m_PCArray.find(dwID)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L245) **init_declarator** `iter = m_PCArray.find(dwID)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L246) **binary_expression** `iter!=m_PCArray.end()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L246) **call_expression** `m_PCArray.end()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L246) **if_statement** `if ( iter!=m_PCArray.end() )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L246) **return_statement** `return (*iter).second;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L248) **return_statement** `return NULL;`

### GLLandManClient::GetCrow — [L251–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L251-L255)

`inline PGLCROWCLIENT GLLandManClient::GetCrow ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L253) **binary_expression** `dwID>=MAXCROW`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L253) **if_statement** `if ( dwID>=MAXCROW )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L253) **return_statement** `return NULL;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L254) **return_statement** `return m_CROWArray[dwID];`

### GLLandManClient::GetMaterial — [L257–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L257-L261)

`inline PGLMATERIALCLIENT GLLandManClient::GetMaterial ( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L259) **binary_expression** `dwID>=MAXCROW`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L259) **if_statement** `if ( dwID>=MAXCROW )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L259) **return_statement** `return NULL;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L260) **return_statement** `return m_MaterialArray[dwID];`

### GLLandManClient::GetItem — [L263–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L263-L267)

`inline PITEMCLIENTDROP GLLandManClient::GetItem ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L265) **binary_expression** `dwGlobID>=MAXITEM`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L265) **if_statement** `if ( dwGlobID>=MAXITEM )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L265) **return_statement** `return NULL;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L266) **return_statement** `return m_ItemArray[dwGlobID];`

### GLLandManClient::GetMoney — [L269–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L269-L273)

`inline PMONEYCLIENTDROP GLLandManClient::GetMoney ( DWORD dwGlobID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L271) **binary_expression** `dwGlobID>=MAXMONEY`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L271) **if_statement** `if ( dwGlobID>=MAXMONEY )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L271) **return_statement** `return NULL;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L272) **return_statement** `return m_MoneyArray[dwGlobID];`

### GLLandManClient::GetPet — [L275–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L275-L281)

`inline PGLANYPET GLLandManClient::GetPet ( DWORD dwGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L277) **call_expression** `m_PETArray.find( dwGUID )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L277) **init_declarator** `iter = m_PETArray.find( dwGUID )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L278) **binary_expression** `iter != m_PETArray.end()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L278) **call_expression** `m_PETArray.end()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L278) **if_statement** `if ( iter != m_PETArray.end() )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L278) **return_statement** `return (*iter).second;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L280) **return_statement** `return NULL;`

### GLLandManClient::GetSummon — [L283–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L283-L289)

`inline PGLANYSUMMON GLLandManClient::GetSummon ( DWORD dwGUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L285) **call_expression** `m_SummonArray.find( dwGUID )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L285) **init_declarator** `iter = m_SummonArray.find( dwGUID )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L286) **binary_expression** `iter != m_SummonArray.end()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L286) **call_expression** `m_SummonArray.end()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L286) **if_statement** `if ( iter != m_SummonArray.end() )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L286) **return_statement** `return (*iter).second;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L288) **return_statement** `return NULL;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`GetNaviMesh`](../../../symbols/6a.md#sym-6a09ce53345c36262de464c385f9d96d87fe597b): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L194)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L190)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L246), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L278), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L286)
- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L245), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L277), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L285)

## Lexical fallback (review macro or parser coverage)
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L62) `typedef std::map<std::string,GLCharClient*> CHARMAP;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L65) `typedef std::map<DWORD,GLCharClient*> CHARMAPID;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L68) `typedef std::map<DWORD,GLAnyPet*> PETMAPID;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L72) `typedef std::map<DWORD,GLAnySummon*> SUMMONMAPID;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L130) `BOOL DropItem ( SDROP_CLIENT_ITEM *pItemDrop );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L133) `BOOL DropCrow ( SDROP_CROW *pCrowDrop );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L134) `BOOL DropChar ( SDROP_CHAR *pCharDrop );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L135) `BOOL DropMaterial ( SDROP_MATERIAL *pCrowDrop );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L162) `BOOL ChangeCharMap( char* szOldName, char* szNewName );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L214) `HRESULT Create ( const char* szSetFileName, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 &vBasicPos, SNATIVEID* pMapID=NULL, BOOL bPeaceZone=FALSE );`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L222) `BOOL LoadFile ( const char *szFile );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandManClient.h#L239) `typedef GLLandManClient* PLANDMANCLIENT;`
