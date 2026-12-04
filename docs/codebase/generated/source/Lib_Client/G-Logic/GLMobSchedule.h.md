# RanSource/Lib_Client/G-Logic/GLMobSchedule.h

Source: [RanSource/Lib_Client/G-Logic/GLMobSchedule.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h)

- Encoding: `cp949`; lines: 370
- Parsed function definitions: 15; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L7) `map` — external/unresolved
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L9) `set` — external/unresolved
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L10) `../../Lib_Engine/Common/BaseStream.h` — relative-casefold: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L12) `../../Lib_Engine/DxCommon/DxMethods.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L13) `../../Lib_Engine/G-Logic/GLList.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLList.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L14) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L15) `../../Lib_Engine/NaviMesh/NavigationMesh.h` — relative-casefold: [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L2-L3) **preproc_def** `#define GLMOBSCHEDULE_H_`
- [L17–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L17-L23) **enum_specifier** `EMMOBACTIONS`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L19) **enumerator** `EMACTION_MOVE = 0`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L20) **enumerator** `EMACTION_ACTSTAY = 1`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L22) **enumerator** `EMACTION_SIZE = 2`
- [L25–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L25-L42) **struct_specifier** `SMOBACTION`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L27) **field_declaration** `const static DWORD VERSION;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L29) **field_declaration** `EMMOBACTIONS emAction;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L33) **field_declaration** `D3DXVECTOR3 vPos;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L34) **field_declaration** `float fLife;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L43) **type_definition** `typedef CGLLIST<SMOBACTION> MOBACTIONLIST;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L44) **type_definition** `typedef SGLNODE<SMOBACTION> MOBACTIONNODE;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L47) **class_specifier** `GLMobMan`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L48) **class_specifier** `CSerialFile`
- [L50–222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L50-L222) **class_specifier** `GLMobSchedule`
- [L53–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L53-L64) **enum_specifier** `EMFLAGS`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L55) **enumerator** `EM_EDIT = 1`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L56) **enumerator** `EM_MAXSZNAME = 65`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L57) **enumerator** `EM_MAXRENDPOS = 12`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L59) **enumerator** `EM_MINDISTFACTOR = 10`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L60) **enumerator** `EM_MAXDISTFACTOR = 100`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L62) **enumerator** `EM_RENDDISTSTART = 30`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L63) **enumerator** `EM_MAXRENDDISTRANGE = 14`
- [L66–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L66-L72) **enum_specifier** `EMVOLATFLAGS`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L68) **enumerator** `EM_ONCE = 0x0001`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L69) **enumerator** `EM_EXMODE = 0x0002`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L74) **field_declaration** `static const D3DXVECTOR3 m_vHIGHER;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L75) **field_declaration** `static const float m_fSPHERE_S1;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L76) **field_declaration** `static const float m_fSPHERE_S2;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L77) **field_declaration** `static const float m_fSPHERE_S3;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L79) **type_definition** `typedef std::vector<D3DXVECTOR3> VEC3ARRAY;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L80) **type_definition** `typedef VEC3ARRAY::iterator VEC3ARRAY_ITER;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L85) **enumerator** `VERSION = 0x0201`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L87) **field_declaration** `static BOOL m_bRENDACT;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L89) **field_declaration** `char m_szName[EM_MAXSZNAME];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L90) **field_declaration** `SNATIVEID m_CrowID;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L91) **field_declaration** `float m_fReGenTime;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L92) **field_declaration** `int m_nRegenHour;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L93) **field_declaration** `int m_nRegenMin;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L95) **field_declaration** `bool m_bDayOfWeek[7];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L96) **field_declaration** `CTime m_RegenTime;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L98) **field_declaration** `MOBACTIONLIST m_sMobActList;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L100) **field_declaration** `BOOL m_bLeaderMonster;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L101) **field_declaration** `std::string m_strGroupName;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L103) **field_declaration** `BOOL m_bRendGenPos;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L104) **field_declaration** `WORD m_wRendGenPosNum;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L105) **field_declaration** `VEC3ARRAY m_vectorRendGenPos;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L107) **field_declaration** `WORD m_wRendGenPosDist;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L109) **field_declaration** `DWORD m_dwPC_REGEN_GATEID;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L110) **field_declaration** `std::string m_strBUSLOCATION;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L113) **field_declaration** `int m_nExData1;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L114) **field_declaration** `int m_nExData2;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L115) **field_declaration** `DWORD m_dwExData1;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L118) **field_declaration** `void SetObjRotate90();`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L119) **field_declaration** `void ModifierSchList( D3DXVECTOR3* pOffset, NavigationMesh* pNaviMesh );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L121) **field_declaration** `bool GetUseRegenTime();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L122) **field_declaration** `bool IsRegen();`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L125) **field_declaration** `BOOL Load ( basestream &SFile );`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L126) **field_declaration** `BOOL Save ( CSerialFile &SFile );`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L128) **field_declaration** `BOOL Load_0100( basestream &SFile );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L129) **field_declaration** `BOOL Load_0101( basestream &SFile );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L130) **field_declaration** `BOOL Load_0102( basestream &SFile );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L131) **field_declaration** `BOOL Load_0103( basestream &SFile );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L132) **field_declaration** `BOOL Load_0104( basestream &SFile );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L133) **field_declaration** `BOOL Load_0105( basestream &SFile );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L134) **field_declaration** `BOOL Load_0106( basestream &SFile );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L135) **field_declaration** `BOOL Load_0107( basestream &SFile );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L136) **field_declaration** `BOOL Load_0108( basestream &SFile );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L137) **field_declaration** `BOOL Load_0109( basestream &SFile );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L138) **field_declaration** `BOOL Load_0200( basestream &SFile );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L139) **field_declaration** `BOOL Load_0201( basestream &SFile );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L143) **field_declaration** `BOOL GenerateRendGenPos ( NavigationMesh* pNaviMesh );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L144) **field_declaration** `BOOL IsCollision ( D3DXVECTOR3 vPoint1, D3DXVECTOR3 vPoint2 );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L146) **field_declaration** `HRESULT RenderGenPos ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwRenderColor = 0xffffffff );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L147) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv, DWORD dwRenderColor = 0xffffffff );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L150) **field_declaration** `void CalculateBox ();`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L154) **field_declaration** `DWORD m_dwVolatFlags;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L155) **field_declaration** `float m_fTimer;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L157) **field_declaration** `BOOL m_bALive;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L158) **field_declaration** `BOOL m_bGroub;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L159) **field_declaration** `DWORD m_dwGlobID;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L161) **field_declaration** `DWORD m_dwRendGenIndex;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L163) **field_declaration** `D3DXVECTOR3 m_vMax;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L164) **field_declaration** `D3DXVECTOR3 m_vMin;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L166) **field_declaration** `GLMobSchedule* m_pNext;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L169) **declaration** `GLMobSchedule(void);`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L170) **declaration** `~GLMobSchedule(void);`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L208) **field_declaration** `void operator= ( const GLMobSchedule &MobSch );`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L224) **type_definition** `typedef CGLLIST<GLMobSchedule*> MOBSCHEDULELIST;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L225) **type_definition** `typedef SGLNODE<GLMobSchedule*> MOBSCHEDULENODE;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L227) **type_definition** `typedef std::vector<GLMobSchedule*> VECSCHEDULE;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L228) **type_definition** `typedef VECSCHEDULE::iterator VECSCHEDULE_ITER;`
- [L231–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L231-L252) **struct_specifier** `GLMOBGROUB`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L233) **field_declaration** `float m_fTimer;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L234) **field_declaration** `DWORD m_dwRendGenIndex;`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L236) **field_declaration** `VECSCHEDULE m_vecSchedule;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L249) **field_declaration** `GLMOBGROUB& operator= ( const GLMOBGROUB& value );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L250) **field_declaration** `void ADD ( GLMobSchedule* pSch );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L251) **field_declaration** `void DEL ( GLMobSchedule* pSch );`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L254) **type_definition** `typedef std::map<DWORD,GLMOBGROUB> MAPMOBGROUB;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L255) **type_definition** `typedef MAPMOBGROUB::iterator MAPMOBGROUB_ITER;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L257) **class_specifier** `GLLandMan`
- [L258–363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L258-L363) **class_specifier** `GLMobScheduleMan`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L261) **type_definition** `typedef std::set<DWORD> MOBDESC;`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L262) **type_definition** `typedef std::set<DWORD>::iterator MOBDESC_ITER;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L265) **field_declaration** `const static DWORD VERSION;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L267) **field_declaration** `char m_szFileName[MAX_PATH];`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L268) **field_declaration** `MOBSCHEDULELIST m_GLMobSchList;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L269) **field_declaration** `MOBDESC m_setMobDesc;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L270) **field_declaration** `MAPMOBGROUB m_mapMobGroub;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L274) **field_declaration** `GLLandMan* m_pLandMan;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L277) **field_declaration** `SGLNODE<GLMobSchedule*>* FindMobSch ( const char *szName );`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L300) **field_declaration** `void AddMobSchGroub ( GLMobSchedule *pMobSch );`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L301) **field_declaration** `void DelMobSchGroub ( GLMobSchedule *pMobSch );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L303) **field_declaration** `BOOL DelMobSch ( const char *szName );`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L310) **field_declaration** `GLMobSchedule* GetCollisionMobSchedule ( D3DXVECTOR3 vPoint1, D3DXVECTOR3 vPoint2 );`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L313) **field_declaration** `void SetObjRotate90();`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L316) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L317) **field_declaration** `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L320) **field_declaration** `void SetLandMan ( GLLandMan* pLandMan );`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L321) **field_declaration** `void CleanUp ();`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L324) **field_declaration** `BOOL LoadFile ( basestream &SFile );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L325) **field_declaration** `BOOL SaveFile ( CSerialFile &SFile );`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L328) **declaration** `GLMobScheduleMan();`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L329) **declaration** `~GLMobScheduleMan();`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L367) **declaration** `extern std::string MOBACTIONS[EMACTION_SIZE];`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L1) `#ifndef GLMOBSCHEDULE_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L2) `#define GLMOBSCHEDULE_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L6) `#endif`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L370) `#endif`

## Function list
- [L37–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L37-L41) `SMOBACTION () : emAction(EMACTION_MOVE), vPos(0,0,0)` → [`SMOBACTION`](../../../symbols/ae.md#sym-ae5c32e9d29626769f48d8febe50b44be44cc41c)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L142) `void SetExMode()` → [`SetExMode`](../../../symbols/35.md#sym-3509ede613affecc0e9b79825ca9667133545bb7)
- [L173–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L173-L179) `void Reset ()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L181–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L181-L206) `void Clear ()` → [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L210–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L210-L221) `D3DXVECTOR3 GetRendGenPos ()` → [`GetRendGenPos`](../../../symbols/36.md#sym-361a67667c096d0855d553969d7dedd2d1715710)
- [L238–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L238-L242) `GLMOBGROUB () : m_fTimer(0), m_dwRendGenIndex(UINT_MAX)` → [`GLMOBGROUB`](../../../symbols/5b.md#sym-5b0ea8ecdc1798732a61a79a6746b7a1fd2b4f77)
- [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L244-L247) `GLMOBGROUB ( const GLMOBGROUB& value )` → [`GLMOBGROUB`](../../../symbols/5b.md#sym-5b0ea8ecdc1798732a61a79a6746b7a1fd2b4f77)
- [L279–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L279-L285) `void AddMobSchClone ( GLMobSchedule MobSch )` → [`AddMobSchClone`](../../../symbols/90.md#sym-90190b28664efecf8cca8b8fcf47d40a0eaac3ac)
- [L287–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L287-L290) `void AddMobSch ( GLMobSchedule *pMobSch )` → [`AddMobSch`](../../../symbols/7c.md#sym-7cd4d56c22d6eb9c00496b9b11b59ef1228a349c)
- [L292–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L292-L297) `void AddMobSch ( const GLMobSchedule &MobSch )` → [`AddMobSch`](../../../symbols/7c.md#sym-7cd4d56c22d6eb9c00496b9b11b59ef1228a349c)
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L304) `CGLLIST<GLMobSchedule*>* GetMobSchList ()` → [`GetMobSchList`](../../../symbols/eb.md#sym-ebbaf911b3cd01dc194c11aa0618a126bd863d93)
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L305) `MOBDESC& GetMobDesc ()` → [`GetMobDesc`](../../../symbols/ed.md#sym-ed1ada11f3b387b85326ab41709bd454c97507d1)
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L306) `MAPMOBGROUB& GetMobGroubMap ()` → [`GetMobGroubMap`](../../../symbols/24.md#sym-24e5c34e32e4f45cb5e6ccc7b80859304233fbc8)
- [L332–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L332-L342) `void Reset ()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L345–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L345-L362) `void operator= ( GLMobScheduleMan &MobSchMan )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SMOBACTION — [L37–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L37-L41)

`SMOBACTION () : emAction(EMACTION_MOVE), vPos(0,0,0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SetExMode — [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L142)

`void SetExMode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L142) **assignment_expression** `m_dwVolatFlags \|= EM_EXMODE`

### Reset — [L173–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L173-L179)

`void Reset ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L175) **assignment_expression** `m_fTimer = 0.0f`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L176) **assignment_expression** `m_bALive = FALSE`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L177) **assignment_expression** `m_dwGlobID = UINT_MAX`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L178) **assignment_expression** `m_RegenTime = 0`

### Clear — [L181–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L181-L206)

`void Clear ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L183) **binary_expression** `sizeof(char) * (EM_MAXSZNAME)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L183) **call_expression** `memset(m_szName, 0, sizeof(char) * (EM_MAXSZNAME))`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L183) **sizeof_expression** `sizeof(char)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L184) **assignment_expression** `m_fReGenTime = 20.0f`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L187) **assignment_expression** `m_nRegenMin = 0`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L188) **assignment_expression** `m_nRegenHour = 0`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L190) **assignment_expression** `m_bDayOfWeek[0] = FALSE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L191) **assignment_expression** `m_bDayOfWeek[1] = FALSE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L192) **assignment_expression** `m_bDayOfWeek[2] = FALSE`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L193) **assignment_expression** `m_bDayOfWeek[3] = FALSE`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L194) **assignment_expression** `m_bDayOfWeek[4] = FALSE`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L195) **assignment_expression** `m_bDayOfWeek[5] = FALSE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L196) **assignment_expression** `m_bDayOfWeek[6] = FALSE`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L198) **call_expression** `m_sMobActList.DELALL ()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L200) **assignment_expression** `m_strGroupName = "<string>"`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L201) **assignment_expression** `m_bLeaderMonster = FALSE`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L203) **assignment_expression** `m_nExData1 = 0`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L204) **assignment_expression** `m_nExData2 = 0`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L205) **assignment_expression** `m_dwExData1 = 0`

### GetRendGenPos — [L210–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L210-L221)

`D3DXVECTOR3 GetRendGenPos ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L213) **assignment_expression** `vGenPos = m_pAffineParts->vTrans`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L213) **call_expression** `m_vectorRendGenPos.empty()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L213) **if_statement** `if ( m_vectorRendGenPos.empty() )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L216) **assignment_expression** `vGenPos = m_vectorRendGenPos[m_dwRendGenIndex++]`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L216) **update_expression** `m_dwRendGenIndex++`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L217) **assignment_expression** `m_dwRendGenIndex = 0`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L217) **binary_expression** `m_dwRendGenIndex >= m_vectorRendGenPos.size()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L217) **call_expression** `m_vectorRendGenPos.size()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L217) **if_statement** `if ( m_dwRendGenIndex >= m_vectorRendGenPos.size() )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L220) **return_statement** `return vGenPos;`

### GLMOBGROUB — [L238–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L238-L242)

`GLMOBGROUB () : m_fTimer(0), m_dwRendGenIndex(UINT_MAX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLMOBGROUB — [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L244-L247)

`GLMOBGROUB ( const GLMOBGROUB& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### AddMobSchClone — [L279–285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L279-L285)

`void AddMobSchClone ( GLMobSchedule MobSch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L281) **init_declarator** `* pNewMobSch = new GLMobSchedule`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L281) **new_expression** `new GLMobSchedule`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L282) **assignment_expression** `*pNewMobSch = MobSch`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L284) **call_expression** `m_GLMobSchList.ADDTAIL ( pNewMobSch )`

### AddMobSch — [L287–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L287-L290)

`void AddMobSch ( GLMobSchedule *pMobSch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L289) **call_expression** `m_GLMobSchList.ADDTAIL ( pMobSch )`

### AddMobSch — [L292–297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L292-L297)

`void AddMobSch ( const GLMobSchedule &MobSch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L294) **init_declarator** `*pMobSch = new GLMobSchedule`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L294) **new_expression** `new GLMobSchedule`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L295) **assignment_expression** `*pMobSch = MobSch`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L296) **call_expression** `m_GLMobSchList.ADDTAIL ( pMobSch )`

### GetMobSchList — [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L304)

`CGLLIST<GLMobSchedule*>* GetMobSchList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L304) **return_statement** `return &m_GLMobSchList;`

### GetMobDesc — [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L305)

`MOBDESC& GetMobDesc ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L305) **return_statement** `return m_setMobDesc;`

### GetMobGroubMap — [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L306)

`MAPMOBGROUB& GetMobGroubMap ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L306) **return_statement** `return m_mapMobGroub;`

### Reset — [L332–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L332-L342)

`void Reset ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L334) **init_declarator** `* pCur = m_GLMobSchList.m_pHead`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L335) **while_statement** `while ( pCur )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L337) **init_declarator** `* pMObSch = pCur->Data`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L338) **call_expression** `pMObSch->Reset()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L340) **assignment_expression** `pCur = pCur->pNext`

### operator= — [L345–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L345-L362)

`void operator= ( GLMobScheduleMan &MobSchMan )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L347) **call_expression** `StringCchCopy ( m_szFileName, MAX_PATH, MobSchMan.m_szFileName )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L349) **call_expression** `m_GLMobSchList.DELALL ()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L350) **call_expression** `MobSchMan.GetMobSchList()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L350) **init_declarator** `* pCur = MobSchMan.GetMobSchList()->m_pHead`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L351) **while_statement** `while ( pCur )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L353) **init_declarator** `* pOldMObSch = pCur->Data`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L355) **init_declarator** `* pMobSch = new GLMobSchedule`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L355) **new_expression** `new GLMobSchedule`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L356) **assignment_expression** `*pMobSch = *pOldMObSch`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L358) **call_expression** `m_GLMobSchList.ADDTAIL ( pMobSch )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L360) **assignment_expression** `pCur = pCur->pNext`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`ADDTAIL`](../../../symbols/84.md#sym-8473e136098b2d6016a9851c72b3085e6047b59b): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L284), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L289), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L296), [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L358)
- [`DELALL`](../../../symbols/e4.md#sym-e418998eafa942c489ca5bf700fcc8d0148a6cc5): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L198), [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L349)
- [`GetMobSchList`](../../../symbols/eb.md#sym-ebbaf911b3cd01dc194c11aa0618a126bd863d93): [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L350)
- [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L338)
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L347)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L213)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L183)
- [`size`](../../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L217)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L19) `EMACTION_MOVE = 0,`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L20) `EMACTION_ACTSTAY = 1,`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L22) `EMACTION_SIZE = 2,`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L55) `EM_EDIT = 1,`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L56) `EM_MAXSZNAME = 65,`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L57) `EM_MAXRENDPOS = 12,`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L59) `EM_MINDISTFACTOR = 10,`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L60) `EM_MAXDISTFACTOR = 100,`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L62) `EM_RENDDISTSTART = 30,`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L63) `EM_MAXRENDDISTRANGE = 14,`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L68) `EM_ONCE = 0x0001,`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L69) `EM_EXMODE = 0x0002,`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L85) `enum { VERSION = 0x0201, };`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L119) `void ModifierSchList( D3DXVECTOR3* pOffset, NavigationMesh* pNaviMesh );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L143) `BOOL GenerateRendGenPos ( NavigationMesh* pNaviMesh );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L146) `HRESULT RenderGenPos ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwRenderColor = 0xffffffff );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L147) `HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, CLIPVOLUME &cv, DWORD dwRenderColor = 0xffffffff );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L166) `GLMobSchedule* m_pNext;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L214) `else`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L224) `typedef CGLLIST<GLMobSchedule*> MOBSCHEDULELIST;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L225) `typedef SGLNODE<GLMobSchedule*> MOBSCHEDULENODE;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L227) `typedef std::vector<GLMobSchedule*> VECSCHEDULE;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L250) `void ADD ( GLMobSchedule* pSch );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L251) `void DEL ( GLMobSchedule* pSch );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L274) `GLLandMan* m_pLandMan;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L277) `SGLNODE<GLMobSchedule*>* FindMobSch ( const char *szName );`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L287) `void AddMobSch ( GLMobSchedule *pMobSch )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L300) `void AddMobSchGroub ( GLMobSchedule *pMobSch );`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L301) `void DelMobSchGroub ( GLMobSchedule *pMobSch );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L303) `BOOL DelMobSch ( const char *szName );`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L310) `GLMobSchedule* GetCollisionMobSchedule ( D3DXVECTOR3 vPoint1, D3DXVECTOR3 vPoint2 );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L320) `void SetLandMan ( GLLandMan* pLandMan );`

## Parser issue locations
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMobSchedule.h#L246) ERROR
