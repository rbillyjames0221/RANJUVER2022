# RanSource/Lib_Engine/DxEffect/DxMapEditMan.h

Source: [RanSource/Lib_Engine/DxEffect/DxMapEditMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h)

- Encoding: `cp949`; lines: 476
- Parsed function definitions: 23; syntax errors: 1
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L4) `map` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L5) `list` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L6) `DxQUADTree.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxQUADTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L8) `DxMapBlend.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxMapBlend.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L10) `DxStaticPisMan.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h)

## Types, fields, declarations, enumerators and macros
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L13) **class_specifier** `CSerialFile`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L15-L16) **preproc_def** `#define USE_LENGTH 0x0001`
- [L17–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L17-L27) **struct_specifier** `MAPEDIT_PROPERTY`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L19) **field_declaration** `DWORD m_dwFlag;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L20) **field_declaration** `DWORD m_dwGrid;`
- [L29–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L29-L475) **class_specifier** `DxMapEditMan`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L32) **field_declaration** `const static DWORD VERSION;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L33) **field_declaration** `const static DWORD VERSION_DATA;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L34) **field_declaration** `const static DWORD VERSION_TEX;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L37) **field_declaration** `static char m_szPathData[MAX_PATH];`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L38) **field_declaration** `static char m_szPathTex[MAX_PATH];`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L40) **field_declaration** `static char m_szFullNameData[MAX_PATH];`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L41) **field_declaration** `static char m_szFullNameTex[MAX_PATH];`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L43) **field_declaration** `static char m_szExtNameMain[MAX_PATH];`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L44) **field_declaration** `static char m_szExtNameEdit[MAX_PATH];`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L45) **field_declaration** `static char m_szExtNameGame[MAX_PATH];`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L54) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedSB;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L55) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawSB;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L62) **field_declaration** `MAPEDIT_PROPERTY m_sProperty;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L66) **field_declaration** `DWORD m_dwFlag;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L67) **field_declaration** `DWORD m_dwGrid;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L72) **field_declaration** `char m_szMapName[128];`
- [L79–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L79-L85) **struct_specifier** `VERTEX`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L81) **field_declaration** `D3DXVECTOR3 vPos;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L82) **field_declaration** `D3DXVECTOR3 vNor;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L83) **field_declaration** `D3DXVECTOR2 vTex;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L84) **field_declaration** `const static DWORD FVF;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L87) **field_declaration** `static const float fCURVEVALUE;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L89) **field_declaration** `char m_cBaseName[100];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L90) **field_declaration** `std::string m_strBaseName;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L91) **field_declaration** `std::string m_strExtName;`
- [L94–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L94-L98) **enum_specifier** `VERTEX_STATE`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L96) **enumerator** `EMVS_LOCK = 0`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L97) **enumerator** `EMVS_NONE = 1`
- [L100–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L100-L109) **struct_specifier** `EDITDATA`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L102) **field_declaration** `VERTEX sVertex;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L103) **field_declaration** `VERTEX_STATE sState;`
- [L111–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L111-L121) **struct_specifier** `TILING_EDIT`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L113) **field_declaration** `std::string cName;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L114) **field_declaration** `float fScale;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L123) **type_definition** `typedef std::map<std::string,TILING_EDIT> TILING_EDIT_MAP;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L124) **type_definition** `typedef TILING_EDIT_MAP::iterator TILING_EDIT_MAP_ITER;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L126) **field_declaration** `TILING_EDIT_MAP m_mapTiles;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L127) **field_declaration** `D3DXCOLOR m_cColor_EDIT[14];`
- [L130–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L130-L134) **struct_specifier** `GRID_XZ`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L132) **field_declaration** `int x;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L133) **field_declaration** `int z;`
- [L136–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L136-L154) **struct_specifier** `GRID`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L138) **field_declaration** `int nBaseX;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L139) **field_declaration** `int nBaseZ;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L140) **field_declaration** `int nBigX;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L141) **field_declaration** `int nBigZ;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L142) **field_declaration** `int nShortX;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L143) **field_declaration** `int nShortZ;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L156) **type_definition** `typedef std::list<GRID_XZ> MODIFYLIST;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L157) **type_definition** `typedef std::list<GRID_XZ>::iterator MODIFYLIST_ITER;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L159) **field_declaration** `MODIFYLIST m_listModify;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L160) **field_declaration** `MODIFYLIST m_listModifyWAIT;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L162) **type_definition** `typedef std::list<GRID> GRID_LIST;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L163) **type_definition** `typedef std::list<GRID>::iterator GRID_LIST_ITER;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L165) **field_declaration** `GRID_LIST m_listPOINT_EDIT;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L166) **field_declaration** `GRID_LIST m_listTILE_EDIT;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L168) **type_definition** `typedef std::map<DWORD,GRID_LIST> GRIDEX_MAP;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L169) **type_definition** `typedef std::map<DWORD,GRID_LIST>::iterator GRIDEX_MAP_ITER;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L171) **field_declaration** `GRIDEX_MAP m_mapSortPOINT;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L172) **field_declaration** `GRIDEX_MAP m_mapSortTILE;`
- [L175–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L175-L204) **struct_specifier** `BASE`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L177) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ pVB;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L178) **field_declaration** `LPDIRECT3DINDEXBUFFERQ pIB;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L180) **field_declaration** `DxBlend sBlend;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L181) **field_declaration** `DxColor sDxColor;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L183) **field_declaration** `VERTEX* pVertex;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L184) **field_declaration** `TILE* pTile;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L186) **field_declaration** `void SaveFile ( CSerialFile &SFile, BOOL bThread );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L187) **field_declaration** `void LoadFile ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile, BOOL bThread );`
- [L206–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L206-L275) **class_specifier** `QuadBase`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L209) **field_declaration** `int nID_X;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L210) **field_declaration** `int nID_Z;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L211) **field_declaration** `D3DXVECTOR3 vMax;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L212) **field_declaration** `D3DXVECTOR3 vMin;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L214) **field_declaration** `BASE* pBase;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L216) **field_declaration** `QuadBase* pNext;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L256) **field_declaration** `virtual BOOL IsCollisionLine ( const D3DXVECTOR3 &vPickRayOrig, const D3DXVECTOR3 &vPickRayDir, float& fLength );`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L258) **field_declaration** `virtual HRESULT FrameMove ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV, BOOL bGame );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L259) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L261) **field_declaration** `BASE* GetBase ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L262) **field_declaration** `BOOL IsRenderEnalble ();`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L263) **field_declaration** `BOOL IsEditEnalble ();`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L266) **field_declaration** `void CreateBaseData ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L269) **field_declaration** `void SaveFile ( CSerialFile &SFile );`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L270) **field_declaration** `void LoadFile ( CSerialFile &SFile );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L272) **field_declaration** `void NewFile ( const char* pName );`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L273) **field_declaration** `void SaveFile ( const char* pName, BOOL bThread );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L274) **field_declaration** `BASE* LoadFile ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bThread );`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L277) **field_declaration** `QuadBase* m_pQuadList;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L278) **field_declaration** `OBJQUADNode* m_pQuadTree;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L281) **field_declaration** `DxPieceMan m_sPieceMan;`
- [L286–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L286-L318) **struct_specifier** `LOADING_THREAD`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L288) **field_declaration** `DWORD dwThreadID;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L289) **field_declaration** `HANDLE hThread;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L290) **field_declaration** `HANDLE hEventTerminate;`
- [L299–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L299-L310) **struct_specifier** `DATA`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L301) **field_declaration** `LPDIRECT3DDEVICEQ pd3dDevice;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L302) **field_declaration** `BOOL bEnable;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L303) **field_declaration** `BOOL bDelete;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L312) **field_declaration** `DATA sData;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L314) **field_declaration** `BOOL StartThread ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L315) **field_declaration** `void EndThread ();`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L317) **field_declaration** `static unsigned int WINAPI LoadTileThread( LPVOID pData );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L320) **field_declaration** `LOADING_THREAD m_sLoadingThread;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L323) **field_declaration** `static D3DXVECTOR3 m_vMin;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L324) **field_declaration** `static D3DXVECTOR3 m_vMax;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L325) **field_declaration** `static int m_nTILE_X;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L326) **field_declaration** `static int m_nTILE_Z;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L327) **field_declaration** `static int m_nPOINT_X;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L328) **field_declaration** `static int m_nPOINT_Z;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L329) **field_declaration** `static int m_nTILE_X_S;`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L330) **field_declaration** `static int m_nTILE_Z_S;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L331) **field_declaration** `static int m_nPOINT_X_S;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L332) **field_declaration** `static int m_nPOINT_Z_S;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L333) **field_declaration** `static D3DXVECTOR3 m_vPOINT;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L336) **field_declaration** `DWORD m_dwGrid_Length;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L337) **field_declaration** `int m_nBASE_X;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L338) **field_declaration** `int m_nBASE_Z;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L339) **field_declaration** `BOOL m_bFINDTILE;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L343) **field_declaration** `static DWORD m_dwLength_EDIT;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L346) **field_declaration** `BOOL m_bBlushCircle_EDIT;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L347) **field_declaration** `int m_nBlushScale_EDIT;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L349) **field_declaration** `float m_fHeightValue_EDIT;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L350) **field_declaration** `BOOL m_bAbsolute_EDIT;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L351) **field_declaration** `BOOL m_bUneven_EDIT;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L352) **field_declaration** `BOOL m_bUp_EDIT;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L354) **field_declaration** `BOOL m_bTILE_DRAW;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L355) **field_declaration** `BOOL m_bCOLOR_DRAW;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L357) **field_declaration** `float m_fBright_EDIT;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L358) **field_declaration** `float m_fRandom_EDIT;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L359) **field_declaration** `int m_nColor_EDIT;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L361) **field_declaration** `std::string m_szTileName_USE;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L362) **field_declaration** `std::string m_szDefaultFileName;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L365) **field_declaration** `HRESULT ActiveMap ();`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L368) **field_declaration** `HRESULT OneTimeSceneInit();`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L369) **field_declaration** `HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L370) **field_declaration** `HRESULT RestoreDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L371) **field_declaration** `HRESULT InvalidateDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L372) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L373) **field_declaration** `HRESULT FinalCleanup();`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L388) **field_declaration** `static void RenderColor ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DVERTEXBUFFERQ pVB, LPDIRECT3DINDEXBUFFERQ pIB );`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L389) **field_declaration** `static void ModifyNormal ( VERTEX* pVertex, DWORD x, DWORD z );`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L390) **field_declaration** `static D3DXVECTOR3 ModifyNormalPart ( VERTEX* pVertex, int x, int z, int x1, int y1, int x2, int y2 );`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L391) **field_declaration** `static void ChangeBig2Short ( D3DXVECTOR3 vPos, int ID_X, int ID_Z, int x, int z );`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L395) **field_declaration** `void FindTiles ( D3DXVECTOR3& vPickRayOrig, D3DXVECTOR3& vPickRayDir );`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L398) **field_declaration** `void FindPointList ();`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L399) **field_declaration** `void FindTileList ();`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L400) **field_declaration** `BOOL IsCircle ( float x1, float z1, float x2, float z2, float _fLength );`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L401) **field_declaration** `BOOL IsPointEX ( int& EX_X, int& EX_Z, int& x, int& z );`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L402) **field_declaration** `BOOL IsTileEX ( int& EX_X, int& EX_Z, int& x, int& z );`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L403) **field_declaration** `void MakePointMap ();`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L404) **field_declaration** `void MakeTileMap ();`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L408) **field_declaration** `void ModifyGrid ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L411) **field_declaration** `void CreateQuadList ( int x, int z );`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L415) **field_declaration** `void ModifyHeight_MAIN ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L416) **field_declaration** `void ModifyHeight_RENDER ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L419) **field_declaration** `GRID_XZ GetCloneRange ( GRID sGrid );`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L420) **field_declaration** `void CloneSrc2Dest ( LPDIRECT3DDEVICEQ pd3dDevice, EDITDATA* pEditData, GRID_XZ& sGrid );`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L421) **field_declaration** `void CloneDest2Src ( LPDIRECT3DDEVICEQ pd3dDevice, EDITDATA* pEditData, GRID_XZ& sGrid );`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L422) **field_declaration** `void SetEditDataNormal ( EDITDATA* pEditData );`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L423) **field_declaration** `D3DXVECTOR3 GetEditDataNormal_Part ( D3DXVECTOR3& v0, D3DXVECTOR3& v1, D3DXVECTOR3& v2 );`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L424) **field_declaration** `void Set_Tile_VB_MAIN ( LPDIRECT3DDEVICEQ pd3dDevice, GRID_XZ& sGrid );`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L425) **field_declaration** `void Set_Tile_VB ( BASE* pBase, D3DXVECTOR3& vMax, D3DXVECTOR3& vMin );`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L427) **field_declaration** `void ModifyVertexList_WAIT ( int x, int z );`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L428) **field_declaration** `void CloneVertexList ( EDITDATA* pEditData );`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L429) **field_declaration** `void SetVertexCurve_MAIN ( EDITDATA* pEditData );`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L430) **field_declaration** `void ModifyVertex ( EDITDATA* pEditData, GRID_XZ& sGrid );`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L431) **field_declaration** `BOOL ModifyVertex ( D3DXVECTOR3& v0, D3DXVECTOR3& v1, D3DXVECTOR3& v2 );`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L435) **field_declaration** `void ModifyTexUV_MAIN ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L436) **field_declaration** `void ModifyTexUV_RENDER ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L437) **field_declaration** `void ModifyTexUV_RENDER_PART ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3* vPos, D3DXVECTOR3* vDir, int x1, int z1, int x2, int z2 );`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L439) **field_declaration** `void SetTileData ( const char* pName );`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L440) **field_declaration** `void DelTileData ( const char* pName );`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L443) **field_declaration** `void ColorChange_MAIN ( LPDIRECT3DDEVICEQ pd3dDevice, GRID_XZ& sGrid, int x, int z );`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L444) **field_declaration** `D3DXCOLOR GetEditColor ();`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L446) **field_declaration** `void TileColorChange_MAIN ( LPDIRECT3DDEVICEQ pd3dDevice, GRID_XZ& sGrid, int x, int z );`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L447) **field_declaration** `void CheckTileUSE_MAIN ( LPDIRECT3DDEVICEQ pd3dDevice, GRID_XZ& sGrid );`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L451) **field_declaration** `void SetPiece ( D3DXVECTOR3& vPickRayOrig, D3DXVECTOR3& vPickRayDir );`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L452) **field_declaration** `void SetPiece ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L456) **field_declaration** `void SaveTileData ( const char* pName );`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L457) **field_declaration** `void LoadTileData ( const char* pName );`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L458) **field_declaration** `void NewTileData ();`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L460) **field_declaration** `void EditMode ();`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L464) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L465) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bGame );`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L466) **field_declaration** `HRESULT Render_PieceEDIT ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L469) **field_declaration** `void LoadSet ( char *pFileName, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L470) **field_declaration** `void SaveSet ( char *pFileName );`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L473) **declaration** `DxMapEditMan(void);`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L474) **declaration** `~DxMapEditMan(void);`

## Conditional compilation and directives
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L15) `#define USE_LENGTH 0x0001`

## Function list
- [L22–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L22-L26) `MAPEDIT_PROPERTY() : m_dwGrid(8)` → [`MAPEDIT_PROPERTY`](../../../symbols/73.md#sym-73710144bb250b94bca79a8a044c6bdfa24123ab)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L48) `static void SetPathData ( char* szPath )` → [`SetPathData`](../../../symbols/8d.md#sym-8d66e14465c323638e0ec43bdf535f072f9e484a)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L49) `static char* GetPathData ()` → [`GetPathData`](../../../symbols/ed.md#sym-ed3b4b8a2f7539664e09c84a0c8749f0ec2663da)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L51) `static void SetPathTex ( char* szPath )` → [`SetPathTex`](../../../symbols/a2.md#sym-a2e67b657deb57b997ee5653097dfd391feb20c5)
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L52) `static char* GetPathTex ()` → [`GetPathTex`](../../../symbols/ad.md#sym-ad0e6327ce4ced44a3553c3f1850040040bbb103)
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L75) `void SetProperty ( MAPEDIT_PROPERTY& sProperty )` → [`SetProperty`](../../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L76) `MAPEDIT_PROPERTY& GetProperty ()` → [`GetProperty`](../../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86)
- [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L105-L108) `EDITDATA()` → [`EDITDATA`](../../../symbols/5b.md#sym-5b906db3560677a8183955229eb1e0652ed1184f)
- [L116–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L116-L120) `TILING_EDIT() : fScale(1.0f)` → [`TILING_EDIT`](../../../symbols/0f.md#sym-0f8d7fabad75dd504bc0ba4873b078b19e8e9e0e)
- [L145–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L145-L153) `GRID() : nBaseX(0), nBaseZ(0), nBigX(0), nBigZ(0), nShortX(0), nShortZ(0)` → [`GRID`](../../../symbols/1e.md#sym-1e68f07de4c3a82a902779f2fd8f5bc3295ad7cc)
- [L189–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L189-L195) `BASE() : pVB(NULL), pIB(NULL), pVertex(NULL), pTile(NULL)` → [`BASE`](../../../symbols/a3.md#sym-a3b357a3e395e43fcfb19bb13f3c1b5179279593)
- [L196–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L196-L203) `~BASE()` → [`~BASE`](../../../symbols/4f.md#sym-4f50e58513a80b9da7ad8634edf1fec2264ea858)
- [L219–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L219-L226) `QuadBase() : pBase(NULL), nID_X(0), nID_Z(0), vMax(0.f,0.f,0.f), vMin(0.f,0.f,0.f)` → [`QuadBase`](../../../symbols/7a.md#sym-7a89f9b15d25ac2191aa5388ecdb54039a5c0ab6)
- [L228–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L228-L232) `~QuadBase()` → [`~QuadBase`](../../../symbols/80.md#sym-80a25a23f899ca48f95257d0bbb569801a71f162)
- [L234–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L234-L237) `virtual void GetQUADSize ( D3DXVECTOR3 &_vMax, D3DXVECTOR3 &_vMin )` → [`GetQUADSize`](../../../symbols/56.md#sym-56ca0bf238b1ce75656a1ff971eae79497255fa6)
- [L239–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L239-L242) `virtual void GetQUADSize ( int& nX, int& nZ )` → [`GetQUADSize`](../../../symbols/56.md#sym-56ca0bf238b1ce75656a1ff971eae79497255fa6)
- [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L244-L247) `inline virtual BOOL IsDetectDivision ( const D3DXVECTOR3 &vDivMax, const D3DXVECTOR3 &vDivMin )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L249-L252) `virtual BOOL IsDetectDivision ( const int &nMaxX, const int &nMaxZ, const int &nMinX, const int &nMinZ )` → [`IsDetectDivision`](../../../symbols/2d.md#sym-2d006c0c2da7b27b8fd5feb142463cbc1b79c503)
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L254) `virtual OBJQUAD* GetNext ()` → [`GetNext`](../../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88)
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L283) `DxPieceMan* GetPieceMan()` → [`GetPieceMan`](../../../symbols/a4.md#sym-a40c448704bdf580eb81945cef70b215e9c60c2e)
- [L292–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L292-L297) `LOADING_THREAD () : dwThreadID ( UINT_MAX ), hThread ( NULL ), hEventTerminate ( NULL )` → [`LOADING_THREAD`](../../../symbols/15.md#sym-15a05e3a0bfdba02e1f25be127232132c2ab30ef)
- [L304–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L304-L309) `DATA() : bEnable(FALSE), bDelete(FALSE), pd3dDevice(NULL)` → [`DATA`](../../../symbols/58.md#sym-580393f5a94fb469585f5dd2a6859a4aab899f37)
- [L375–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L375-L384) `virtual HRESULT CleanUp ()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)

### MAPEDIT_PROPERTY — [L22–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L22-L26)

`MAPEDIT_PROPERTY() : m_dwGrid(8)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L25) **assignment_expression** `m_dwFlag = 0L`

### SetPathData — [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L48)

`static void SetPathData ( char* szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L48) **call_expression** `StringCchCopy( m_szPathData, MAX_PATH, szPath )`

### GetPathData — [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L49)

`static char* GetPathData ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L49) **return_statement** `return m_szPathData;`

### SetPathTex — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L51)

`static void SetPathTex ( char* szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L51) **call_expression** `StringCchCopy( m_szPathTex, MAX_PATH, szPath )`

### GetPathTex — [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L52)

`static char* GetPathTex ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L52) **return_statement** `return m_szPathTex;`

### SetProperty — [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L75)

`void SetProperty ( MAPEDIT_PROPERTY& sProperty )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L75) **assignment_expression** `m_sProperty = sProperty`

### GetProperty — [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L76)

`MAPEDIT_PROPERTY& GetProperty ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L76) **return_statement** `return m_sProperty;`

### EDITDATA — [L105–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L105-L108)

`EDITDATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L107) **assignment_expression** `sState = EMVS_NONE`

### TILING_EDIT — [L116–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L116-L120)

`TILING_EDIT() : fScale(1.0f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L119) **assignment_expression** `cName = "<string>"`

### GRID — [L145–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L145-L153)

`GRID() : nBaseX(0), nBaseZ(0), nBigX(0), nBigZ(0), nShortX(0), nShortZ(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### BASE — [L189–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L189-L195)

`BASE() : pVB(NULL), pIB(NULL), pVertex(NULL), pTile(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~BASE — [L196–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L196-L203)

`~BASE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L198) **call_expression** `SAFE_RELEASE ( pVB )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L199) **call_expression** `SAFE_RELEASE ( pIB )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L201) **call_expression** `SAFE_DELETE_ARRAY ( pVertex )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L202) **call_expression** `SAFE_DELETE_ARRAY ( pTile )`

### QuadBase — [L219–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L219-L226)

`QuadBase() : pBase(NULL), nID_X(0), nID_Z(0), vMax(0.f,0.f,0.f), vMin(0.f,0.f,0.f)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~QuadBase — [L228–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L228-L232)

`~QuadBase()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L230) **call_expression** `SAFE_DELETE(pBase)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L231) **call_expression** `SAFE_DELETE(pNext)`

### GetQUADSize — [L234–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L234-L237)

`virtual void GetQUADSize ( D3DXVECTOR3 &_vMax, D3DXVECTOR3 &_vMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L236) **assignment_expression** `_vMax = vMax`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L236) **assignment_expression** `_vMin = vMin`

### GetQUADSize — [L239–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L239-L242)

`virtual void GetQUADSize ( int& nX, int& nZ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L241) **assignment_expression** `nX = nID_X`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L241) **assignment_expression** `nZ = nID_Z`

### IsDetectDivision — [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L244-L247)

`inline virtual BOOL IsDetectDivision ( const D3DXVECTOR3 &vDivMax, const D3DXVECTOR3 &vDivMin )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L246) **binary_expression** `(vMax+vMin)/2`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L246) **binary_expression** `vMax+vMin`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L246) **call_expression** `NSQUADTREE::IsWithInPoint ( vDivMax, vDivMin, (vMax+vMin)/2 )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L246) **return_statement** `return NSQUADTREE::IsWithInPoint ( vDivMax, vDivMin, (vMax+vMin)/2 );`

### IsDetectDivision — [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L249-L252)

`virtual BOOL IsDetectDivision ( const int &nMaxX, const int &nMaxZ, const int &nMinX, const int &nMinZ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L251) **call_expression** `NSQUADTREE::IsCollisionPoint ( nMaxX, nMaxZ, nMinX, nMinZ, nID_X, nID_Z )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L251) **return_statement** `return NSQUADTREE::IsCollisionPoint ( nMaxX, nMaxZ, nMinX, nMinZ, nID_X, nID_Z );`

### GetNext — [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L254)

`virtual OBJQUAD* GetNext ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L254) **return_statement** `return pNext;`

### GetPieceMan — [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L283)

`DxPieceMan* GetPieceMan()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L283) **return_statement** `return &m_sPieceMan;`

### LOADING_THREAD — [L292–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L292-L297)

`LOADING_THREAD () : dwThreadID ( UINT_MAX ), hThread ( NULL ), hEventTerminate ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DATA — [L304–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L304-L309)

`DATA() : bEnable(FALSE), bDelete(FALSE), pd3dDevice(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CleanUp — [L375–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L375-L384)

`virtual HRESULT CleanUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L379) **call_expression** `DeleteDeviceObjects()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L381) **call_expression** `FinalCleanup()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L383) **return_statement** `return S_OK;`

## Call-name cross-reference candidates
- [`DeleteDeviceObjects`](../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L379)
- [`FinalCleanup`](../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L381)
- [`IsCollisionPoint`](../../../symbols/c8.md#sym-c809a845b659a996c79b3ec8d54596c7df53ede4): [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L251)
- [`IsWithInPoint`](../../../symbols/64.md#sym-6495633a2e0868b760cdc675032dbcde11dd88c1): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L246)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L230), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L231)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L201), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L202)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L198), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L199)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L48), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L51)

## Lexical fallback (review macro or parser coverage)
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L96) `EMVS_LOCK = 0,`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L97) `EMVS_NONE = 1,`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L183) `VERTEX* pVertex;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L184) `TILE* pTile;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L214) `BASE* pBase;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L216) `QuadBase* pNext;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L258) `virtual HRESULT FrameMove ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV, BOOL bGame );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L259) `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME *pCV );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L261) `BASE* GetBase ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L272) `void NewFile ( const char* pName );`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L273) `void SaveFile ( const char* pName, BOOL bThread );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L274) `BASE* LoadFile ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bThread );`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L277) `QuadBase* m_pQuadList;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L278) `OBJQUADNode* m_pQuadTree;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L389) `static void ModifyNormal ( VERTEX* pVertex, DWORD x, DWORD z );`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L390) `static D3DXVECTOR3 ModifyNormalPart ( VERTEX* pVertex, int x, int z, int x1, int y1, int x2, int y2 );`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L420) `void CloneSrc2Dest ( LPDIRECT3DDEVICEQ pd3dDevice, EDITDATA* pEditData, GRID_XZ& sGrid );`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L421) `void CloneDest2Src ( LPDIRECT3DDEVICEQ pd3dDevice, EDITDATA* pEditData, GRID_XZ& sGrid );`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L422) `void SetEditDataNormal ( EDITDATA* pEditData );`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L425) `void Set_Tile_VB ( BASE* pBase, D3DXVECTOR3& vMax, D3DXVECTOR3& vMin );`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L428) `void CloneVertexList ( EDITDATA* pEditData );`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L429) `void SetVertexCurve_MAIN ( EDITDATA* pEditData );`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L430) `void ModifyVertex ( EDITDATA* pEditData, GRID_XZ& sGrid );`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L437) `void ModifyTexUV_RENDER_PART ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3* vPos, D3DXVECTOR3* vDir, int x1, int z1, int x2, int z2 );`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L439) `void SetTileData ( const char* pName );`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L440) `void DelTileData ( const char* pName );`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L456) `void SaveTileData ( const char* pName );`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L457) `void LoadTileData ( const char* pName );`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L469) `void LoadSet ( char *pFileName, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L470) `void SaveSet ( char *pFileName );`

## Parser issue locations
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h#L317) ERROR
