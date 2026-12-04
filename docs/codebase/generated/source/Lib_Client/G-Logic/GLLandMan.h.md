# RanSource/Lib_Client/G-Logic/GLLandMan.h

Source: [RanSource/Lib_Client/G-Logic/GLLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h)

- Encoding: `cp949`; lines: 622
- Parsed function definitions: 28; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L7) `string` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L9) `stack` — external/unresolved
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L10) `./GLSkill.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L12) `./GLCrow.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrow.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L13) `./GLItem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L14) `./GLMaterial.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMaterial.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L15) `./GLPetField.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLPetField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPetField.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L16) `./GLSummonField.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLSummonField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSummonField.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L17) `./GLLevelFile.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLLevelFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLevelFile.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L18) `../../Lib_Engine/Common/CList.h` — relative-exact: [RanSource/Lib_Engine/Common/CList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CList.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L20) `../../Lib_Engine/Common/CMemPool.h` — relative-exact: [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L21) `../../Lib_Engine/Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L22) `../../Lib_Engine/NaviMesh/NavigationMesh.h` — relative-casefold: [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L23) `../../Lib_Engine/DxCommon/DxWeatherMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxWeatherMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L24) `../../Lib_Engine/DxOctree/CollisionMap.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/CollisionMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMap.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L25) `../../Lib_Engine/DxCommon/DxFontMan.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L26) `../../Lib_Engine/DxOctree/DxLandDef.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandDef.h)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L27) `../../Lib_Engine/DxOctree/DxLandMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L28) `../../Lib_Engine/DxOctree/DxLandGateMan.h` — relative-exact: [RanSource/Lib_Engine/DxOctree/DxLandGateMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandGateMan.h)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L29) `../../Lib_Engine/DxCommon/DxViewPort.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L30) `../../Lib_Engine/DxCommon/EditMeshs.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L31) `../../Lib_Engine/G-Logic/GLOGIC.h` — relative-casefold: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L32) `../../Lib_Engine/G-Logic/GLPeriod.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L33) `../../Lib_Engine/G-Logic/GLQuadTree.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLQuadTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L34) `../../Lib_Engine/Meshs/DxSimpleMeshMan.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L35) `../../Lib_Engine/NaviMesh/NavigationMesh.h` — relative-casefold: [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L36) `../../Lib_Engine/Utils/RANPARAM.h` — relative-exact: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L38) `../../Lib_Network/s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L2-L3) **preproc_def** `#define GLLANDMAN_H_`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L42) **class_specifier** `GLChar`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L43) **type_definition** `typedef GLChar* PGLCHAR;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L45) **type_definition** `typedef CGLLIST<PGLCHAR> GLCHARLIST;`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L46) **type_definition** `typedef SGLNODE<PGLCHAR> GLCHARNODE;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L48) **type_definition** `typedef std::map<std::string,PGLCHAR> GLCHAR_MAP;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L49) **type_definition** `typedef std::pair<std::string,PGLCHAR> GLCHAR_MAP_PAIR;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L50) **type_definition** `typedef GLCHAR_MAP::iterator GLCHAR_MAP_ITER;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L54) **class_specifier** `GLPetField`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L55) **type_definition** `typedef GLPetField* PGLPETFIELD;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L57) **type_definition** `typedef CGLLIST<PGLPETFIELD> GLPETLIST;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L58) **type_definition** `typedef SGLNODE<PGLPETFIELD> GLPETNODE;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L64) **struct_specifier** `CHARDIST`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L65) **struct_specifier** `CROWDIST`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L69) **type_definition** `typedef std::vector<std_afunc::CHARDIST> ARRAY_CHAR;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L70) **type_definition** `typedef ARRAY_CHAR::iterator ARRAY_CHAR_ITER;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L72) **type_definition** `typedef std::vector<std_afunc::CROWDIST> ARRAY_CROW;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L73) **type_definition** `typedef ARRAY_CROW::iterator ARRAY_CROW_ITER;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L76) **class_specifier** `NavigationMesh`
- [L78–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L78-L129) **struct_specifier** `SSKILLACT`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L80) **field_declaration** `STARGETID sID;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L81) **field_declaration** `STARGETID sID_TAR;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L82) **field_declaration** `float fDELAY;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L83) **field_declaration** `SKILL::EMAPPLY emAPPLY;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L85) **field_declaration** `DWORD dwDamageFlag;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L86) **field_declaration** `int nVAR_HP, nVAR_MP, nVAR_SP;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L87) **field_declaration** `int nGATHER_HP, nGATHER_MP, nGATHER_SP;`
- [L131–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L131-L198) **struct_specifier** `SSKILLACTEX`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L133) **field_declaration** `STARGETID sID;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L134) **field_declaration** `STARGETID sID_TAR;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L135) **field_declaration** `float fDELAY;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L137) **field_declaration** `SNATIVEID idSKILL;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L138) **field_declaration** `WORD wSKILL_LVL;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L140) **field_declaration** `float fPUSH_PULL;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L142) **field_declaration** `DWORD dwCUREFLAG;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L143) **field_declaration** `SSTATEBLOW sSTATEBLOW;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L145) **field_declaration** `bool bCrushBlow;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L147) **field_declaration** `DWORD dwRemoveFlag;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L150) **field_declaration** `bool bPush;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L151) **field_declaration** `bool bPull;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L153) **field_declaration** `bool bDebuff;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L156) **field_declaration** `bool bDash;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L157) **field_declaration** `WORD wActionAnim;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L200) **type_definition** `typedef std::list<SSKILLACT> LISTSACT;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L201) **type_definition** `typedef LISTSACT::iterator LISTSACT_ITER;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L203) **type_definition** `typedef std::list<SSKILLACTEX> LISTSACTEX;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L204) **type_definition** `typedef LISTSACTEX::iterator LISTSACTEX_ITER;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L206) **type_definition** `typedef std::list<DWORD> LISTDELCROWID;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L207) **type_definition** `typedef LISTDELCROWID::iterator LISTDELCROWID_ITER;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L209) **type_definition** `typedef std::list<DWORD> LISTDELMATERIALID;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L210) **type_definition** `typedef LISTDELMATERIALID::iterator LISTDELMATERIALID_ITER;`
- [L212–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L212-L222) **struct_specifier** `SGROUPINFO`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L214) **field_declaration** `DWORD dwLeaderID;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L215) **field_declaration** `STARGETID sTargetID;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L223) **type_definition** `typedef std::set<DWORD> SETGROUPMEM;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L224) **type_definition** `typedef SETGROUPMEM::iterator SETGROUPMEM_ITER;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L226) **type_definition** `typedef std::map< std::string,SETGROUPMEM> MAPMOBGROUP;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L227) **type_definition** `typedef MAPMOBGROUP::iterator MAPMOBGROUP_ITER;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L229) **type_definition** `typedef std::map<std::string,SGROUPINFO> MAPGROUPINFO;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L230) **type_definition** `typedef MAPMOBGROUP::iterator MAPGROUPINFO_ITER;`
- [L232–255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L232-L255) **class_specifier** `GLLandNode`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L235) **field_declaration** `ITEMDROPLIST m_ItemList;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L236) **field_declaration** `MONEYDROPLIST m_MoneyList;`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L238) **field_declaration** `GLCHARLIST m_PCList;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L239) **field_declaration** `GLCROWLIST m_CROWList;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L240) **field_declaration** `GLMATERIALLIST m_MaterialList;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L243) **field_declaration** `GLPETLIST m_PETList;`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L246) **field_declaration** `GLSUMMONLIST m_SummonList;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L256) **type_definition** `typedef SQUADNODE<GLLandNode> LANDQUADNODE;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L257) **type_definition** `typedef GLQuadTree<GLLandNode> LANDQUADTREE;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L259) **class_specifier** `GLGuidance`
- [L261–539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L261-L539) **class_specifier** `GLLandMan`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L263) **enumerator** `INSTANTMAP_DELETE_TIME = 60`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L263) **enumerator** `INSTANT_MAP_CHAR_DROP_TIME = 10`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L266) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L272) **field_declaration** `BOOL m_bInit;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L273) **field_declaration** `bool m_bEmulator;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L276) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L277) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L278) **field_declaration** `NavigationMesh* m_pNaviMesh;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L279) **field_declaration** `CCollisionMap m_CollisionMap;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L280) **field_declaration** `WEATHER_PROPERTY m_sWeatherProp;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L281) **field_declaration** `LANDQUADTREE m_LandTree;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L282) **field_declaration** `GLMobScheduleMan m_MobSchManEx;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L285) **field_declaration** `DWORD m_dwClubMapID;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L286) **field_declaration** `GLGuidance* m_pGuidance;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L287) **field_declaration** `bool m_bGuidBattleMap;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L288) **field_declaration** `bool m_bGuidBattleMapHall;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L290) **field_declaration** `bool m_bClubDeathMatchMap;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L291) **field_declaration** `bool m_bClubDeathMatchMapHall;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L294) **field_declaration** `DWORD m_dwGuidClubID;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L295) **field_declaration** `float m_fCommissionRate;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L297) **field_declaration** `float m_fElapsedLimitTime;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L298) **field_declaration** `int m_nLastSendRemainTime;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L299) **field_declaration** `bool m_bClubWarLock;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L300) **field_declaration** `bool m_bPVPTyrannyMap;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L301) **field_declaration** `bool m_bPVPSchoolWarsMap;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L302) **field_declaration** `bool m_bPVPCaptureTheFlagMap;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L305) **field_declaration** `DWORD m_dwOldWeather;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L306) **field_declaration** `std::vector<SONEMAPWEATHER> m_vecMapOldWeather;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L307) **field_declaration** `bool m_bServerStop;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L309) **field_declaration** `float m_fInstantMapDeleteTime;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L313) **field_declaration** `LISTDELCROWID m_listDelGlobIDEx;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L314) **field_declaration** `LISTDELCROWID m_listDelGlobID;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L315) **field_declaration** `LISTDELMATERIALID m_listDelGlobIDExMat;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L316) **field_declaration** `LISTDELMATERIALID m_listDelGlobIDMat;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L323) **field_declaration** `BOOL IsExcessiveLimitTime ();`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L334) **field_declaration** `BOOL LoadWldFile ( const char* szWldFile, bool bLandGateLoad );`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L335) **field_declaration** `HRESULT CreateLandTree ();`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L337) **field_declaration** `void CleanUp ();`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L340) **field_declaration** `PITEMDROP m_ItemArray[MAXITEM];`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L341) **field_declaration** `CMemPool<CItemDrop> m_ItemMemPool;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L342) **field_declaration** `CMList<DWORD> m_FreeItemGIDs;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L343) **field_declaration** `ITEMDROPLIST m_GlobItemList;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L345) **field_declaration** `PMONEYDROP m_MoneyArray[MAXMONEY];`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L346) **field_declaration** `CMemPool<CMoneyDrop> m_MoneyMemPool;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L347) **field_declaration** `CMList<DWORD> m_FreeMoneyGIDs;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L348) **field_declaration** `MONEYDROPLIST m_GlobMoneyList;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L350) **field_declaration** `PGLCROW m_CROWArray[MAXCROW];`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L351) **field_declaration** `CMList<DWORD> m_FreeCROWGIDs;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L352) **field_declaration** `GLCROWLIST m_GlobCROWList;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L354) **field_declaration** `PGLMATERIAL m_MaterialArray[MAXCROW];`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L355) **field_declaration** `CMList<DWORD> m_FreeMaterialGIDs;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L356) **field_declaration** `GLMATERIALLIST m_GlobMaterialList;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L358) **field_declaration** `GLCROWLIST m_GlobBOSSCROWList;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L360) **field_declaration** `MAPMOBGROUP m_mapMobGroup;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L361) **field_declaration** `MAPGROUPINFO m_mapGroupInfo;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L365) **field_declaration** `GLCHARLIST m_GlobPCList;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L368) **field_declaration** `GLPETLIST m_GlobPETList;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L371) **field_declaration** `GLSUMMONLIST m_GlobSummonList;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L379) **field_declaration** `void UpdateWeather();`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L382) **field_declaration** `ARRAY_CHAR m_vTempPC;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L383) **field_declaration** `ARRAY_CHAR m_vDetectPC;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L385) **field_declaration** `ARRAY_CROW m_vTempCROW;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L386) **field_declaration** `ARRAY_CROW m_vDetectCROW;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L389) **field_declaration** `LISTSACT m_listSkillAct;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L390) **field_declaration** `LISTSACTEX m_listSkillActEx;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L393) **field_declaration** `void UpdateSkillAct ( float fElapsedTime );`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L396) **field_declaration** `HRESULT SetMap ();`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L397) **field_declaration** `HRESULT ReSetMap ();`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L400) **field_declaration** `BOOL LoadFile ( const char *szFile, const char *szWLDFile = NULL );`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L401) **field_declaration** `BOOL LoadFileForInstantMap( GLLevelFile *pDestData, GLLevelFile *pSrcData );`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L402) **field_declaration** `BOOL LoadMobSchManEx ( const char *szFile );`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L403) **field_declaration** `BOOL ClearMobSchManEx ();`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L406) **field_declaration** `void ADD_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID );`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L407) **field_declaration** `void ADD_GROUPLEADER ( const std::string strGroupName, const DWORD dwGlobID );`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L408) **field_declaration** `void DEL_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID );`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L409) **field_declaration** `void DEL_GROUPLEADER ( const std::string strGroupName );`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L410) **field_declaration** `SETGROUPMEM GET_GROUPMEMBER ( const std::string strGroupName );`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L411) **field_declaration** `PGLCROW GET_GROUPLEADER ( const std::string strGroupName );`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L412) **field_declaration** `BOOL IS_GROUPMEMBER ( const std::string strGroupName, const DWORD dwGlobID );`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L413) **field_declaration** `STARGETID GET_GROUPTARGET ( const std::string strGroupName );`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L414) **field_declaration** `void SET_GROUPTARGET ( const std::string strGroupName, const STARGETID sTargetID );`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L419) **field_declaration** `BOOL DropGenItem ( D3DXVECTOR3 &vPos, const SNATIVEID &sNID, EMITEMGEN emGENTYPE, EMGROUP emGroup=EMGROUP_ONE, DWORD dwHoldGID=GAEAID_NULL );`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L420) **field_declaration** `BOOL DropItem ( D3DXVECTOR3 &vPos, SITEMCUSTOM *pItemCustom, EMGROUP emGroup=EMGROUP_ONE, DWORD dwHoldGID=GAEAID_NULL, BOOL bMobGen = FALSE );`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L421) **field_declaration** `BOOL DropMoney ( D3DXVECTOR3 &vPos, LONGLONG lnAmount, bool bDropMonster = FALSE, EMGROUP emGroup=EMGROUP_ONE, DWORD dwHoldGID=GAEAID_NULL );`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L423) **field_declaration** `DWORD DropCrow ( GLMobSchedule *pMobSch );`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L424) **field_declaration** `DWORD DropCrow ( GLMobSchedule *pMobSch, SNATIVEID sNID, FLOAT fPosX, FLOAT fPosY, FLOAT fScale = 0.0f );`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L425) **field_declaration** `DWORD DropCrow ( SNATIVEID sNID, WORD wPosX, WORD wPosY );`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L426) **field_declaration** `DWORD DropCrow ( SNATIVEID sNID, float fPosX, float fPosY );`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L428) **field_declaration** `DWORD DropMaterial( GLMobSchedule *pMobSch );`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L429) **field_declaration** `DWORD DropMaterial( SNATIVEID sNID, WORD wPosX, WORD wPosY );`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L430) **field_declaration** `DWORD DropMaterial( SNATIVEID sNID, float fPosX, float fPosY );`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L432) **field_declaration** `BOOL DropOutItem ( DWORD dwGlobID );`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L433) **field_declaration** `BOOL DropOutMoney ( DWORD dwGlobID );`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L434) **field_declaration** `BOOL DropOutCrow ( DWORD dwGlobID = MAXCROW );`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L435) **field_declaration** `BOOL DropOutMaterial ( DWORD dwGlobID = MAXCROW );`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L436) **field_declaration** `BOOL DropSaveCommission();`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L438) **field_declaration** `BOOL RegistChar ( PGLCHAR pChar );`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L439) **field_declaration** `BOOL RemoveChar ( PGLCHAR pChar );`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L442) **field_declaration** `BOOL RegistPet ( PGLPETFIELD pPet );`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L443) **field_declaration** `BOOL RemovePet ( PGLPETFIELD pPet );`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L444) **field_declaration** `BOOL MovePet ( DWORD dwGUID, const D3DXVECTOR3 &vPos );`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L447) **field_declaration** `BOOL RegistSummon ( PGLSUMMONFIELD pSummon );`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L448) **field_declaration** `BOOL RemoveSummon ( PGLSUMMONFIELD pSummon );`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L449) **field_declaration** `BOOL MoveSummon ( DWORD dwGUID, const D3DXVECTOR3 &vPos );`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L451) **field_declaration** `BOOL MoveCrow ( DWORD dwGlobID, const D3DXVECTOR3 &vPos );`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L452) **field_declaration** `BOOL MoveChar ( DWORD dwGaeaID, const D3DXVECTOR3 &vPos );`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L454) **field_declaration** `PITEMDROP GetItem ( DWORD dwGlobID ) const;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L455) **field_declaration** `PMONEYDROP GetMoney ( DWORD dwGlobID ) const;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L456) **field_declaration** `PGLCROW GetCrow ( DWORD dwID ) const;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L457) **field_declaration** `PGLCROW GetCrowID ( SNATIVEID sID ) const;`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L458) **field_declaration** `PGLCROW GetCrowID ( SNATIVEID sID, WORD wPosX, WORD wPosY ) const;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L459) **field_declaration** `PGLMATERIAL GetMaterial ( DWORD dwID ) const;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L461) **field_declaration** `HRESULT ClearDropObj ();`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L463) **field_declaration** `HRESULT ClearExptChaObj ();`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L466) **field_declaration** `BOOL RequestGenItemFieldFB ( GLMSG::SNET_REQ_GENITEM_FLD_FB * pNetMsg );`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L469) **field_declaration** `void DoSkillAct ( const SSKILLACT &sACT );`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L470) **field_declaration** `void DoSkillActEx ( const SSKILLACTEX &sACTEX );`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L473) **field_declaration** `void RegSkillAct ( const SSKILLACT &sACT );`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L474) **field_declaration** `void RegSkillActEx ( const SSKILLACTEX &sACTEX );`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L477) **field_declaration** `void PushPullAct( const STARGETID dwActorID, const STARGETID dwReActorID, const float fPUSH_PULL );`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L480) **field_declaration** `void PushAct( const STARGETID _dwActorID, const STARGETID _dwTargetID, const float _fDISTANCE );`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L481) **field_declaration** `void PullAct( const STARGETID _dwActorID, const STARGETID _dwTargetID, const float _fSPEED );`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L484) **field_declaration** `void DashAct( const STARGETID _dwActorID, const STARGETID _dwTargetID, const float _fSPEED, const WORD _wActionAnim );`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L487) **field_declaration** `PGLCHAR FindEnemyChar ( const PGLCROW pFinder );`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L489) **field_declaration** `ARRAY_CHAR* DetectPC ( const D3DXVECTOR3 &vDetectPosA, const D3DXVECTOR3 &vDetectPosB, const DWORD dwMaxFind );`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L490) **field_declaration** `ARRAY_CHAR* DetectPC ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind );`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L491) **field_declaration** `ARRAY_CROW* DetectCROW ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind );`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L493) **field_declaration** `LANDQUADNODE* FindCellNode ( int nx, int nz );`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L494) **field_declaration** `HRESULT SendMsgPCViewAround ( int nX, int nZ, DWORD dwReqClientID, const LPNET_MSG_GENERIC &nmg );`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L495) **field_declaration** `HRESULT SendMsgPC ( const LPNET_MSG_GENERIC &nmg );`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L497) **field_declaration** `BOOL IsCollisionNavi ( D3DXVECTOR3 &vPoint1, D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vCollision );`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L498) **field_declaration** `BOOL IsCollision ( const D3DXVECTOR3 &vP1, const D3DXVECTOR3 &vP2, const BOOL bFrontColl );`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L500) **field_declaration** `BOOL DoGateOutPCAll ( DWORD dwExceptClubID, DWORD dwGateID );`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L501) **field_declaration** `BOOL DoGateOutPCAll ( DWORD dwGateID );`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L508) **field_declaration** `HRESULT UpdateItem ( float fTime, float fElapsedTime );`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L509) **field_declaration** `HRESULT UpdateCrow ( float fTime, float fElapsedTime );`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L512) **field_declaration** `void CHECKVALID();`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L515) **field_declaration** `HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L516) **field_declaration** `HRESULT RestoreDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L518) **field_declaration** `HRESULT InvalidateDeviceObjects();`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L519) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L522) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L523) **field_declaration** `HRESULT RendQuad ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L524) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv );`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L525) **field_declaration** `void FrameMoveInstantMap ( float fElapsedTime );`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L526) **field_declaration** `BOOL MoveOutInstantMap( PGLCHAR pChar );`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L529) **field_declaration** `BOOL IsDeleteInstantMap( float fElapsedTime );`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L533) **field_declaration** `void ResetTyrannyTower();`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L536) **declaration** `GLLandMan(void);`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L537) **declaration** `virtual ~GLLandMan(void);`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L538) **field_declaration** `void ResetLandMan();`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L541) **type_definition** `typedef GLLandMan* PGLLANDMAN;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L543) **type_definition** `typedef CGLLIST<PGLLANDMAN> GLLANDMANLIST;`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L544) **type_definition** `typedef SGLNODE<PGLLANDMAN> GLLANDMANNODE;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L1) `#ifndef GLLANDMAN_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L2) `#define GLLANDMAN_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L6) `#endif`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L41) `#ifndef GLChar`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L51) `#endif`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L53) `#ifndef GLPetField`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L59) `#endif`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L61) `#ifndef std_afunc`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L67) `#endif`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L622) `#endif`

## Function list
- [L89–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L89-L103) `SSKILLACT () : fDELAY(0.0f), emAPPLY(SKILL::EMAPPLY_PHY_SHORT), dwDamageFlag( DAMAGE_TYPE_NONE ), nVAR_HP(0), nVAR_MP(0), nVAR_SP(0), nGATHER_HP(0), nGATHER_MP(0), nGATHER_SP(0)` → [`SSKILLACT`](../../../symbols/65.md#sym-65f0744cd875a94a93b43f5d24bfd707bf48a856)
- [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L105-L108) `bool IsDELAY () const` → [`IsDELAY`](../../../symbols/e2.md#sym-e235e4db592145f33149e4726c2b9f030a666b2e)
- [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L110-L113) `bool IsATTACK () const` → [`IsATTACK`](../../../symbols/69.md#sym-6904bb8efad7eb324c6d1341ad79a13e6e3cf3a3)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L115-L118) `bool VALID_VAR () const` → [`VALID_VAR`](../../../symbols/3e.md#sym-3e26672a98878a3ab432796ed515ad1badbbd79a)
- [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L120-L123) `bool VALID_GATHER () const` → [`VALID_GATHER`](../../../symbols/05.md#sym-058cec90a594e9ab68e8c8c09d26ab679614a5cf)
- [L125–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L125-L128) `bool VALID () const` → [`VALID`](../../../symbols/66.md#sym-66bb2fab8ad1b47eddbf7ad0e3300d759d4150d7)
- [L159–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L159-L179) `SSKILLACTEX () : fDELAY(0.0f), idSKILL(false), wSKILL_LVL(0), fPUSH_PULL(0.0f), dwCUREFLAG(NULL), bCrushBlow (false), dwRemoveFlag(0), /*push pull skill logic, Juver, 2017/06/04 */ bPush(false), bPull(false), bDebuff(false), /*debuff skill logic, Juver, 2017/06/10 */ bDash(false), wActionAnim(AN_SUB_00_SIZE)` → [`SSKILLACTEX`](../../../symbols/f8.md#sym-f87967ddf8edd518575c1c99e3f9c69534a7791e)
- [L181–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L181-L184) `bool IsDELAY () const` → [`IsDELAY`](../../../symbols/e2.md#sym-e235e4db592145f33149e4726c2b9f030a666b2e)
- [L186–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L186-L197) `bool VALID() const` → [`VALID`](../../../symbols/66.md#sym-66bb2fab8ad1b47eddbf7ad0e3300d759d4150d7)
- [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L217-L221) `SGROUPINFO() : dwLeaderID(0)` → [`SGROUPINFO`](../../../symbols/3a.md#sym-3aa7b18758f0a357c484dfd19eb7573d997cfea4)
- [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L249-L251) `GLLandNode ()` → [`GLLandNode`](../../../symbols/f7.md#sym-f7b2a4ac205fd9f5be85cd47184b7220ffd8286f)
- [L252–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L252-L254) `~GLLandNode ()` → [`~GLLandNode`](../../../symbols/0e.md#sym-0eac70a775d87c6a6f66a3a01324096a05d87da2)
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L269) `void SetD3dDevice ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SetD3dDevice`](../../../symbols/3b.md#sym-3b32c033eb6b946f5f5c172fb84319d3c11bd0e9)
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L319) `NavigationMesh* GetNavi ()` → [`GetNavi`](../../../symbols/22.md#sym-22a4218331a9e9a44f5ba5697aa4bd1dc0883a99)
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L320) `LANDQUADTREE* GetLandTree ()` → [`GetLandTree`](../../../symbols/c6.md#sym-c6fc05f52012f829dda62253ff8890484a984708)
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L321) `CCollisionMap& GetCollisionMap ()` → [`GetCollisionMap`](../../../symbols/2e.md#sym-2e929e5fbc29767dcf0bbb49796239cf985bb075)
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L325) `BOOL IsWeatherActive () const` → [`IsWeatherActive`](../../../symbols/5b.md#sym-5bac1129bdc9454a3eb302bfc5fc1801411bd21b)
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L328) `const BOOL IsInit () const` → [`IsInit`](../../../symbols/9b.md#sym-9b1749fc13e0f00221cd68e4ca78668c53f7e16c)
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L329) `void SetEmulator ( bool bEMUL )` → [`SetEmulator`](../../../symbols/76.md#sym-7609e31d72e775e6e612bbc3f8fdefedcbad74d7)
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L331) `void SetServerStop ()` → [`SetServerStop`](../../../symbols/73.md#sym-73ea76f05cf9bca8e9125ca7764f80447348702b)
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L504) `void GetNaviMeshAABB ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )` → [`GetNaviMeshAABB`](../../../symbols/01.md#sym-0161b62305338daf511c3a9f12067988ee8fe15c)
- [L547–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L547-L552) `inline PGLCROW GLLandMan::GetCrow ( DWORD dwID ) const` → [`GetCrow`](../../../symbols/53.md#sym-533cca72b2f9296820aaf7f2c82d5f1459da7de5)
- [L554–567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L554-L567) `inline PGLCROW GLLandMan::GetCrowID ( SNATIVEID sID ) const` → [`GetCrowID`](../../../symbols/4e.md#sym-4e6cdf4acf9ecad455e8fb88cfb7abf01e8d3fad)
- [L570–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L570-L590) `inline PGLCROW GLLandMan::GetCrowID ( SNATIVEID sID, WORD wPosX, WORD wPosY ) const` → [`GetCrowID`](../../../symbols/4e.md#sym-4e6cdf4acf9ecad455e8fb88cfb7abf01e8d3fad)
- [L592–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L592-L597) `inline PGLMATERIAL GLLandMan::GetMaterial ( DWORD dwID ) const` → [`GetMaterial`](../../../symbols/53.md#sym-537bda363be329b996b373a746b2c4336c20757f)
- [L599–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L599-L606) `inline PITEMDROP GLLandMan::GetItem ( DWORD dwGlobID ) const` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L608–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L608-L615) `inline PMONEYDROP GLLandMan::GetMoney ( DWORD dwGlobID ) const` → [`GetMoney`](../../../symbols/1e.md#sym-1e1a7918ed9e0d265259dc01bdf0cdf8c25b87ce)
- [L617–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L617-L620) `inline BOOL GLLandMan::IsCollision ( const D3DXVECTOR3 &vP1, const D3DXVECTOR3 &vP2, const BOOL bFrontColl )` → [`IsCollision`](../../../symbols/30.md#sym-30e7f5d06f4c94e4baac34a6c6e27f716b9d321c)

### SSKILLACT — [L89–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L89-L103)

`SSKILLACT () : fDELAY(0.0f), emAPPLY(SKILL::EMAPPLY_PHY_SHORT), dwDamageFlag( DAMAGE_TYPE_NONE ), nVAR_HP(0), nVAR_MP(0), nVAR_SP(0), nGATHER_HP(0), nGATHER_MP(0), nGATHER_SP(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsDELAY — [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L105-L108)

`bool IsDELAY () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L107) **binary_expression** `fDELAY!=0.0f`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L107) **return_statement** `return fDELAY!=0.0f;`

### IsATTACK — [L110–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L110-L113)

`bool IsATTACK () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L112) **binary_expression** `nVAR_HP<0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L112) **binary_expression** `nVAR_HP<0 \|\| nVAR_MP<0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L112) **binary_expression** `nVAR_HP<0 \|\| nVAR_MP<0 \|\| nVAR_SP<0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L112) **binary_expression** `nVAR_MP<0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L112) **binary_expression** `nVAR_SP<0`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L112) **return_statement** `return nVAR_HP<0 \|\| nVAR_MP<0 \|\| nVAR_SP<0;`

### VALID_VAR — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L115-L118)

`bool VALID_VAR () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L117) **binary_expression** `(nVAR_HP\|nVAR_MP\|nVAR_SP)!=NULL`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L117) **binary_expression** `nVAR_HP\|nVAR_MP`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L117) **binary_expression** `nVAR_HP\|nVAR_MP\|nVAR_SP`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L117) **return_statement** `return (nVAR_HP\|nVAR_MP\|nVAR_SP)!=NULL;`

### VALID_GATHER — [L120–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L120-L123)

`bool VALID_GATHER () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L122) **binary_expression** `(nGATHER_HP\|nGATHER_MP\|nGATHER_SP)!=NULL`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L122) **binary_expression** `nGATHER_HP\|nGATHER_MP`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L122) **binary_expression** `nGATHER_HP\|nGATHER_MP\|nGATHER_SP`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L122) **return_statement** `return (nGATHER_HP\|nGATHER_MP\|nGATHER_SP)!=NULL;`

### VALID — [L125–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L125-L128)

`bool VALID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L127) **binary_expression** `VALID_VAR() \| VALID_GATHER()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L127) **call_expression** `VALID_GATHER()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L127) **call_expression** `VALID_VAR()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L127) **return_statement** `return VALID_VAR() \| VALID_GATHER();`

### SSKILLACTEX — [L159–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L159-L179)

`SSKILLACTEX () : fDELAY(0.0f), idSKILL(false), wSKILL_LVL(0), fPUSH_PULL(0.0f), dwCUREFLAG(NULL), bCrushBlow (false), dwRemoveFlag(0), /*push pull skill logic, Juver, 2017/06/04 */ bPush(false), bPull(false), bDebuff(false), /*debuff skill logic, Juver, 2017/06/10 */ bDash(false), wActionAnim(AN_SUB_00_SIZE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsDELAY — [L181–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L181-L184)

`bool IsDELAY () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L183) **binary_expression** `fDELAY!=0.0f`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L183) **return_statement** `return fDELAY!=0.0f;`

### VALID — [L186–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L186-L197)

`bool VALID() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L188) **binary_expression** `idSKILL!=SNATIVEID(false)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L188) **call_expression** `SNATIVEID(false)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L188) **if_statement** `if ( idSKILL!=SNATIVEID(false) )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L188) **return_statement** `return true;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L189) **binary_expression** `fPUSH_PULL!=0.0f`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L189) **if_statement** `if ( fPUSH_PULL!=0.0f )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L189) **return_statement** `return true;`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L191) **binary_expression** `dwCUREFLAG!=NULL`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L191) **if_statement** `if ( dwCUREFLAG!=NULL )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L191) **return_statement** `return true;`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L192) **binary_expression** `sSTATEBLOW.emBLOW!=EMBLOW_NONE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L192) **if_statement** `if ( sSTATEBLOW.emBLOW!=EMBLOW_NONE )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L192) **return_statement** `return true;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L193) **binary_expression** `bDebuff == true`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L193) **if_statement** `if ( bDebuff == true)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L193) **return_statement** `return true;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L194) **binary_expression** `bDash == true`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L194) **if_statement** `if ( bDash == true)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L194) **return_statement** `return true;`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L196) **return_statement** `return false;`

### SGROUPINFO — [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L217-L221)

`SGROUPINFO() : dwLeaderID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L220) **call_expression** `sTargetID.RESET()`

### GLLandNode — [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L249-L251)

`GLLandNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~GLLandNode — [L252–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L252-L254)

`~GLLandNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetD3dDevice — [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L269)

`void SetD3dDevice ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L269) **assignment_expression** `m_pd3dDevice = pd3dDevice`

### GetNavi — [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L319)

`NavigationMesh* GetNavi ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L319) **return_statement** `return m_pNaviMesh;`

### GetLandTree — [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L320)

`LANDQUADTREE* GetLandTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L320) **return_statement** `return &m_LandTree;`

### GetCollisionMap — [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L321)

`CCollisionMap& GetCollisionMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L321) **return_statement** `return m_CollisionMap;`

### IsWeatherActive — [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L325)

`BOOL IsWeatherActive () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L325) **binary_expression** `m_sWeatherProp.m_dwFlag&ISACTIVE`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L325) **return_statement** `return m_sWeatherProp.m_dwFlag&ISACTIVE;`

### IsInit — [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L328)

`const BOOL IsInit () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L328) **return_statement** `return m_bInit;`

### SetEmulator — [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L329)

`void SetEmulator ( bool bEMUL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L329) **assignment_expression** `m_bEmulator = bEMUL`

### SetServerStop — [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L331)

`void SetServerStop ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L331) **assignment_expression** `m_bServerStop = true`

### GetNaviMeshAABB — [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L504)

`void GetNaviMeshAABB ( D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L504) **assignment_expression** `vMax = m_vMax`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L504) **assignment_expression** `vMin = m_vMin`

### GLLandMan::GetCrow — [L547–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L547-L552)

`inline PGLCROW GLLandMan::GetCrow ( DWORD dwID ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L549) **binary_expression** `dwID >= MAXCROW`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L549) **if_statement** `if ( dwID >= MAXCROW )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L549) **return_statement** `return NULL;`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L551) **return_statement** `return m_CROWArray[dwID];`

### GLLandMan::GetCrowID — [L554–567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L554-L567)

`inline PGLCROW GLLandMan::GetCrowID ( SNATIVEID sID ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L556) **binary_expression** `sID == NATIVEID_NULL()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L556) **call_expression** `NATIVEID_NULL()`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L556) **if_statement** `if ( sID == NATIVEID_NULL() )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L556) **return_statement** `return NULL;`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L558) **binary_expression** `i < MAXCROW`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L558) **for_statement** `for ( int i = 0; i < MAXCROW; ++i )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L558) **init_declarator** `i = 0`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L558) **update_expression** `++i`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L560) **binary_expression** `m_CROWArray[i] && sID == m_CROWArray[i]->m_sNativeID`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L560) **binary_expression** `sID == m_CROWArray[i]->m_sNativeID`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L560) **if_statement** `if ( m_CROWArray[i] && sID == m_CROWArray[i]->m_sNativeID )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L562) **return_statement** `return m_CROWArray[i];`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L566) **return_statement** `return NULL;`

### GLLandMan::GetCrowID — [L570–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L570-L590)

`inline PGLCROW GLLandMan::GetCrowID ( SNATIVEID sID, WORD wPosX, WORD wPosY ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L572) **binary_expression** `sID == NATIVEID_NULL()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L572) **call_expression** `NATIVEID_NULL()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L572) **if_statement** `if ( sID == NATIVEID_NULL() )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L572) **return_statement** `return NULL;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L574) **binary_expression** `i < MAXCROW`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L574) **for_statement** `for ( int i = 0; i < MAXCROW; ++i )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L574) **init_declarator** `i = 0`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L574) **update_expression** `++i`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L576) **binary_expression** `m_CROWArray[i] && sID == m_CROWArray[i]->m_sNativeID`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L576) **binary_expression** `sID == m_CROWArray[i]->m_sNativeID`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L576) **if_statement** `if ( m_CROWArray[i] && sID == m_CROWArray[i]->m_sNativeID )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L579) **call_expression** `m_CROWArray[i]->GetPosition()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L579) **init_declarator** `vPos = m_CROWArray[i]->GetPosition()`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L580) **call_expression** `m_sLevelAxisInfo.Convert2MapPos( vPos.x, vPos.z, nPosX, nPosY )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L582) **binary_expression** `wPosX == nPosX`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L582) **binary_expression** `wPosX == nPosX && wPosY == nPosY`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L582) **binary_expression** `wPosY == nPosY`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L582) **if_statement** `if ( wPosX == nPosX && wPosY == nPosY )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L584) **return_statement** `return m_CROWArray[i];`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L589) **return_statement** `return NULL;`

### GLLandMan::GetMaterial — [L592–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L592-L597)

`inline PGLMATERIAL GLLandMan::GetMaterial ( DWORD dwID ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L594) **binary_expression** `dwID >= MAXCROW`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L594) **if_statement** `if ( dwID >= MAXCROW )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L594) **return_statement** `return NULL;`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L596) **return_statement** `return m_MaterialArray[dwID];`

### GLLandMan::GetItem — [L599–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L599-L606)

`inline PITEMDROP GLLandMan::GetItem ( DWORD dwGlobID ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L601) **binary_expression** `dwGlobID >= MAXITEM`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L601) **if_statement** `if ( dwGlobID >= MAXITEM )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L601) **return_statement** `return NULL;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L603) **binary_expression** `m_ItemArray[dwGlobID] == NULL`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L603) **if_statement** `if ( m_ItemArray[dwGlobID] == NULL )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L603) **return_statement** `return NULL;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L605) **return_statement** `return m_ItemArray[dwGlobID];`

### GLLandMan::GetMoney — [L608–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L608-L615)

`inline PMONEYDROP GLLandMan::GetMoney ( DWORD dwGlobID ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L610) **binary_expression** `dwGlobID >= MAXMONEY`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L610) **if_statement** `if ( dwGlobID >= MAXMONEY )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L610) **return_statement** `return NULL;`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L612) **binary_expression** `m_MoneyArray[dwGlobID] == NULL`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L612) **if_statement** `if ( m_MoneyArray[dwGlobID] == NULL )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L612) **return_statement** `return NULL;`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L614) **return_statement** `return m_MoneyArray[dwGlobID];`

### GLLandMan::IsCollision — [L617–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L617-L620)

`inline BOOL GLLandMan::IsCollision ( const D3DXVECTOR3 &vP1, const D3DXVECTOR3 &vP2, const BOOL bFrontColl )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L619) **call_expression** `m_CollisionMap.IsCollision( vP1, vP2, FALSE, NULL, NULL, bFrontColl )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L619) **return_statement** `return m_CollisionMap.IsCollision( vP1, vP2, FALSE, NULL, NULL, bFrontColl );`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`Convert2MapPos`](../../../symbols/58.md#sym-5804791a0e72e772668b841d507453e6c533a6c2): [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L580)
- [`GetPosition`](../../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214): [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L579)
- [`IsCollision`](../../../symbols/30.md#sym-30e7f5d06f4c94e4baac34a6c6e27f716b9d321c): [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L619)
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L556), [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L572)
- [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L220)
- [`SNATIVEID`](../../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L188)
- [`VALID_GATHER`](../../../symbols/05.md#sym-058cec90a594e9ab68e8c8c09d26ab679614a5cf): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L127)
- [`VALID_VAR`](../../../symbols/3e.md#sym-3e26672a98878a3ab432796ed515ad1badbbd79a): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L127)

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L43) `typedef GLChar* PGLCHAR;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L55) `typedef GLPetField* PGLPETFIELD;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L263) `enum{ INSTANTMAP_DELETE_TIME = 60, INSTANT_MAP_CHAR_DROP_TIME = 10 };`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L278) `NavigationMesh* m_pNaviMesh;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L286) `GLGuidance* m_pGuidance;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L334) `BOOL LoadWldFile ( const char* szWldFile, bool bLandGateLoad );`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L400) `BOOL LoadFile ( const char *szFile, const char *szWLDFile = NULL );`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L401) `BOOL LoadFileForInstantMap( GLLevelFile *pDestData, GLLevelFile *pSrcData );`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L402) `BOOL LoadMobSchManEx ( const char *szFile );`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L420) `BOOL DropItem ( D3DXVECTOR3 &vPos, SITEMCUSTOM *pItemCustom, EMGROUP emGroup=EMGROUP_ONE, DWORD dwHoldGID=GAEAID_NULL, BOOL bMobGen = FALSE );`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L421) `BOOL DropMoney ( D3DXVECTOR3 &vPos, LONGLONG lnAmount, bool bDropMonster = FALSE, EMGROUP emGroup=EMGROUP_ONE, DWORD dwHoldGID=GAEAID_NULL );`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L423) `DWORD DropCrow ( GLMobSchedule *pMobSch );`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L424) `DWORD DropCrow ( GLMobSchedule *pMobSch, SNATIVEID sNID, FLOAT fPosX, FLOAT fPosY, FLOAT fScale = 0.0f );`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L428) `DWORD DropMaterial( GLMobSchedule *pMobSch );`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L434) `BOOL DropOutCrow ( DWORD dwGlobID = MAXCROW );`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L435) `BOOL DropOutMaterial ( DWORD dwGlobID = MAXCROW );`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L466) `BOOL RequestGenItemFieldFB ( GLMSG::SNET_REQ_GENITEM_FLD_FB * pNetMsg );`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L489) `ARRAY_CHAR* DetectPC ( const D3DXVECTOR3 &vDetectPosA, const D3DXVECTOR3 &vDetectPosB, const DWORD dwMaxFind );`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L490) `ARRAY_CHAR* DetectPC ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind );`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L491) `ARRAY_CROW* DetectCROW ( const D3DXVECTOR3 &vDetectPos, const int nRange, const DWORD dwMaxFind );`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L493) `LANDQUADNODE* FindCellNode ( int nx, int nz );`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMan.h#L541) `typedef GLLandMan* PGLLANDMAN;`
