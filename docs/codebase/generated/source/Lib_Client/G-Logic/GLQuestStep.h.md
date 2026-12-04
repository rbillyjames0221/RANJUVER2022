# RanSource/Lib_Client/G-Logic/GLQuestStep.h

Source: [RanSource/Lib_Client/G-Logic/GLQuestStep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h)

- Encoding: `cp949`; lines: 226
- Parsed function definitions: 25; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L7) `../../Lib_Engine/Common/BaseStream.h` — relative-casefold: [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L10) `../../Lib_Engine/Common/StringFile.h` — relative-exact: [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L11) `../../Lib_Engine/Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L12) `../../Lib_Engine/Common/STRINGUTILS.h` — relative-casefold: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L13) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L14) `vector` — external/unresolved
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L16) `./GLItem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L17) `./GLQuestGenItem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLQuestGenItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestGenItem.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L2-L3) **preproc_def** `#define GLQUEST_STEP_H_`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L20) **type_definition** `typedef std::vector<SGENQUESTITEM> GENMOBITEMARRAY;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L21) **type_definition** `typedef GENMOBITEMARRAY::iterator GENMOBITEMARRAY_ITER;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L23) **type_definition** `typedef std::vector<SITEMCUSTOM> INVENQARRAY;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L24) **type_definition** `typedef INVENQARRAY::iterator INVENQARRAY_ITER;`
- [L26–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L26-L48) **struct_specifier** `GLQUEST_PROGRESS_MAP`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L28) **field_declaration** `SNATIVEID nidMAP;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L29) **field_declaration** `WORD wPosX;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L30) **field_declaration** `WORD wPosY;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L31) **field_declaration** `DWORD dwGateID;`
- [L51–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L51-L224) **struct_specifier** `GLQUEST_STEP`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L53) **enumerator** `VERSION = 0x0201`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L55) **field_declaration** `std::string m_strTITLE;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L56) **field_declaration** `std::string m_strCOMMENT;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L59) **field_declaration** `DWORD m_dwNID_MOBKILL;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L60) **field_declaration** `DWORD m_dwNUM_MOBKILL;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L61) **field_declaration** `std::string m_strOBJ_MOBKILL;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L64) **field_declaration** `GENMOBITEMARRAY m_vecMOBGEN_QITEM;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L65) **field_declaration** `std::string m_strOBJ_MOBGEN_QITEM;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L68) **field_declaration** `DWORD m_dwNID_NPCTALK;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L69) **field_declaration** `std::string m_strOBJ_NPCTALK;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L73) **field_declaration** `SNATIVEID m_sMAPID_REACH;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L74) **field_declaration** `WORD m_wPOSX_REACH;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L75) **field_declaration** `WORD m_wPOSY_REACH;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L76) **field_declaration** `WORD m_wRADIUS_REACH;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L77) **field_declaration** `std::string m_strOBJ_REACH_ZONE;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L80) **field_declaration** `WORD m_wLevel;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L83) **field_declaration** `DWORD m_dwNID_NPCGUARD;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L84) **field_declaration** `std::string m_strOBJ_NPCGUARD;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L87) **field_declaration** `SNATIVEID m_sMAPID_DEFENSE;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L88) **field_declaration** `WORD m_wPOSX_DEFENSE;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L89) **field_declaration** `WORD m_wPOSY_DEFENSE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L90) **field_declaration** `WORD m_wRADIUS_DEFENSE;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L91) **field_declaration** `float m_fDEFENSE_TIME;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L92) **field_declaration** `std::string m_strOBJ_DEFENSE_ZONE;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L95) **field_declaration** `INVENQARRAY m_vecGIFT_QITEM;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L96) **field_declaration** `DWQARRAY m_vecRESET_QITEM;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L98) **field_declaration** `GLQUEST_PROGRESS_MAP m_stepMoveMap;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L200) **field_declaration** `bool LOAD_0001 ( basestream &SFile );`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L201) **field_declaration** `bool LOAD_0002 ( basestream &SFile );`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L202) **field_declaration** `bool LOAD_0003 ( basestream &SFile );`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L203) **field_declaration** `bool LOAD_0004 ( basestream &SFile );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L204) **field_declaration** `bool LOAD_0005 ( basestream &SFile );`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L205) **field_declaration** `bool LOAD_0006 ( basestream &SFile );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L206) **field_declaration** `bool LOAD_0007 ( basestream &SFile );`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L207) **field_declaration** `bool LOAD_0008 ( basestream &SFile );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L208) **field_declaration** `bool LOAD_0009 ( basestream &SFile );`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L209) **field_declaration** `bool LOAD_0010 ( basestream &SFile );`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L210) **field_declaration** `bool LOAD_0011 ( basestream &SFile );`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L211) **field_declaration** `bool LOAD_0012 ( basestream &SFile );`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L212) **field_declaration** `bool LOAD_0013 ( basestream &SFile );`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L213) **field_declaration** `bool LOAD_0200 ( basestream &SFile );`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L214) **field_declaration** `bool LOAD_0201 ( basestream &SFile );`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L216) **field_declaration** `bool LOAD ( basestream &SFile );`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L217) **field_declaration** `bool SAVE ( CSerialFile &SFile );`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L219) **field_declaration** `GLQUEST_STEP& operator= ( const GLQUEST_STEP &rVALUE );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L221) **field_declaration** `void RESETITEM_ERASE ( DWORD dwIndex );`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L222) **field_declaration** `void MOBGENITEM_ERASE ( DWORD dwIndex );`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L223) **field_declaration** `void GIFTITEM_ERASE ( DWORD dwIndex );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L1) `#ifndef GLQUEST_STEP_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L2) `#define GLQUEST_STEP_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L6) `#endif`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L226) `#endif`

## Function list
- [L33–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L33-L39) `GLQUEST_PROGRESS_MAP() : nidMAP(false), wPosX(USHRT_MAX), wPosY(USHRT_MAX), dwGateID(0)` → [`GLQUEST_PROGRESS_MAP`](../../../symbols/1e.md#sym-1e92e4a5fc91e996eed091b80a88d8be9efd1534)
- [L41–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L41-L47) `void Init()` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L100–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L100-L131) `GLQUEST_STEP () : m_strTITLE("<string>"), m_strCOMMENT("<string>"), m_dwNID_MOBKILL(UINT_MAX), m_dwNUM_MOBKILL(0), m_strOBJ_MOBKILL("<string>"), m_strOBJ_MOBGEN_QITEM("<string>"), m_dwNID_NPCTALK(UINT_MAX), m_strOBJ_NPCTALK("<string>"), m_sMAPID_REACH(false), m_wPOSX_REACH(0), m_wPOSY_REACH(0), m_wRADIUS_REACH(60), m_strOBJ_REACH_ZONE("<string>"), m_wLevel(USHRT_MAX), m_dwNID_NPCGUARD(UINT_MAX), m_strOBJ_NPCGUARD("<string>"), m_sMAPID_DEFENSE(false), m_wPOSX_DEFENSE(0), m_wPOSY_DEFENSE(0), m_wRADIUS_DEFENSE(0), m_fDEFENSE_TIME(0.0f), m_strOBJ_DEFENSE_ZONE("<string>")` → [`GLQUEST_STEP`](../../../symbols/93.md#sym-930ccc7b9ee9f6a078b554aaf69a4ce0a132dd2c)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L133) `const char* GetTITLE () const` → [`GetTITLE`](../../../symbols/dd.md#sym-dde8364981b4cf7e2611d1b6b6dd5f9612168567)
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L134) `const char* GetCOMMENT () const` → [`GetCOMMENT`](../../../symbols/82.md#sym-82217c5663023b5f144d07ca920a4e497a83f1f6)
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L136) `const char* GetOBJ_NPCTALK () const` → [`GetOBJ_NPCTALK`](../../../symbols/27.md#sym-274f355f729e02b991b0050a897ba58aa329afa6)
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L137) `const char* GetOBJ_MOBGEN_QITEM () const` → [`GetOBJ_MOBGEN_QITEM`](../../../symbols/7f.md#sym-7ff743d43799d93d4a4cb4ad64094088ed92c7aa)
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L138) `const char* GetOBJ_MOBKILL () const` → [`GetOBJ_MOBKILL`](../../../symbols/0a.md#sym-0a890decd1bd8c0bc98f583a63f0587e381d1590)
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L139) `const char* GetOBJ_NPCGUARD () const` → [`GetOBJ_NPCGUARD`](../../../symbols/3b.md#sym-3b242b5337800a5426fe62b747e743f90098dc77)
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L140) `const char* GetOBJ_REACH_ZONE () const` → [`GetOBJ_REACH_ZONE`](../../../symbols/a6.md#sym-a6f08ca5172e71df16a767aa1a0e366e6d556baf)
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L141) `const char* GetOBJ_DEFENSE_ZONE () const` → [`GetOBJ_DEFENSE_ZONE`](../../../symbols/c0.md#sym-c0f3fd4fc07f10188e47596b425adda086fef46f)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L143) `bool IsNEED_NPCTALK () const` → [`IsNEED_NPCTALK`](../../../symbols/97.md#sym-9749b59a0fd29de5f13011ef5c658ac96b550714)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L144) `bool IsNEED_QITEM () const` → [`IsNEED_QITEM`](../../../symbols/4b.md#sym-4b89a7b56c0b848d4b520538fe4e19f615b161e2)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L145) `bool IsNEED_MOBKILL () const` → [`IsNEED_MOBKILL`](../../../symbols/73.md#sym-736a6d82614f0d290dce278dbf9d436979928dd3)
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L146) `bool IsNEED_NPCGUARD () const` → [`IsNEED_NPCGUARD`](../../../symbols/ef.md#sym-efe434a4eb0d0af8a03d30ecf9798b89df87cc9e)
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L147) `bool IsNEED_REACHZONE () const` → [`IsNEED_REACHZONE`](../../../symbols/e1.md#sym-e149480c3c72c7f9732bac65582a0af5224454ac)
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L148) `bool IsNEED_DEFENSEZONE () const` → [`IsNEED_DEFENSEZONE`](../../../symbols/ec.md#sym-ec06c449bf488d496da10d017d652ff4006ad057)
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L149) `bool IsNEED_LEVEL () const` → [`IsNEED_LEVEL`](../../../symbols/bc.md#sym-bc69727986b3df0f8a9a1749106fe095208cde66)
- [L151–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L151-L155) `void RESET_NPCTALK ()` → [`RESET_NPCTALK`](../../../symbols/5f.md#sym-5f788561ce5daf357cf26e89b53cf6db31d42431)
- [L157–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L157-L161) `void RESET_MOBGEN_QITEM ()` → [`RESET_MOBGEN_QITEM`](../../../symbols/4e.md#sym-4ee1bbeb9319f3fbe8ecaf9f8a16395e9abd6219)
- [L163–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L163-L168) `void RESET_MOBKILL ()` → [`RESET_MOBKILL`](../../../symbols/42.md#sym-42aafc6b642a87079d16d6c80487ab54c789f421)
- [L170–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L170-L174) `void RESET_NPCGUARD ()` → [`RESET_NPCGUARD`](../../../symbols/84.md#sym-842fa125c925c1b5d780845454ddaca62a336567)
- [L176–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L176-L183) `void RESET_REACHZONE ()` → [`RESET_REACHZONE`](../../../symbols/95.md#sym-9511e3a57624c2c8df842eff64f57d1fb9ca789a)
- [L185–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L185-L193) `void RESET_DEFENSE ()` → [`RESET_DEFENSE`](../../../symbols/e1.md#sym-e1949a59ac2f8bd3a7c2c2f4e17d8c9d710e70f5)
- [L195–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L195-L198) `void RESET_LEVEL ()` → [`RESET_LEVEL`](../../../symbols/80.md#sym-80ed132200993071e3f3b1c6f8ef18c33cf249b7)

### GLQUEST_PROGRESS_MAP — [L33–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L33-L39)

`GLQUEST_PROGRESS_MAP() : nidMAP(false), wPosX(USHRT_MAX), wPosY(USHRT_MAX), dwGateID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Init — [L41–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L41-L47)

`void Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L43) **assignment_expression** `nidMAP = false`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L44) **assignment_expression** `wPosX = USHRT_MAX`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L45) **assignment_expression** `wPosY = USHRT_MAX`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L46) **assignment_expression** `dwGateID = 0`

### GLQUEST_STEP — [L100–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L100-L131)

`GLQUEST_STEP () : m_strTITLE("<string>"), m_strCOMMENT("<string>"), m_dwNID_MOBKILL(UINT_MAX), m_dwNUM_MOBKILL(0), m_strOBJ_MOBKILL("<string>"), m_strOBJ_MOBGEN_QITEM("<string>"), m_dwNID_NPCTALK(UINT_MAX), m_strOBJ_NPCTALK("<string>"), m_sMAPID_REACH(false), m_wPOSX_REACH(0), m_wPOSY_REACH(0), m_wRADIUS_REACH(60), m_strOBJ_REACH_ZONE("<string>"), m_wLevel(USHRT_MAX), m_dwNID_NPCGUARD(UINT_MAX), m_strOBJ_NPCGUARD("<string>"), m_sMAPID_DEFENSE(false), m_wPOSX_DEFENSE(0), m_wPOSY_DEFENSE(0), m_wRADIUS_DEFENSE(0), m_fDEFENSE_TIME(0.0f), m_strOBJ_DEFENSE_ZONE("<string>")`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetTITLE — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L133)

`const char* GetTITLE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L133) **call_expression** `m_strTITLE.c_str()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L133) **return_statement** `return m_strTITLE.c_str();`

### GetCOMMENT — [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L134)

`const char* GetCOMMENT () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L134) **call_expression** `m_strCOMMENT.c_str()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L134) **return_statement** `return m_strCOMMENT.c_str();`

### GetOBJ_NPCTALK — [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L136)

`const char* GetOBJ_NPCTALK () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L136) **call_expression** `m_strOBJ_NPCTALK.c_str()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L136) **return_statement** `return m_strOBJ_NPCTALK.c_str();`

### GetOBJ_MOBGEN_QITEM — [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L137)

`const char* GetOBJ_MOBGEN_QITEM () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L137) **call_expression** `m_strOBJ_MOBGEN_QITEM.c_str()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L137) **return_statement** `return m_strOBJ_MOBGEN_QITEM.c_str();`

### GetOBJ_MOBKILL — [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L138)

`const char* GetOBJ_MOBKILL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L138) **call_expression** `m_strOBJ_MOBKILL.c_str()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L138) **return_statement** `return m_strOBJ_MOBKILL.c_str();`

### GetOBJ_NPCGUARD — [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L139)

`const char* GetOBJ_NPCGUARD () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L139) **call_expression** `m_strOBJ_NPCGUARD.c_str()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L139) **return_statement** `return m_strOBJ_NPCGUARD.c_str();`

### GetOBJ_REACH_ZONE — [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L140)

`const char* GetOBJ_REACH_ZONE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L140) **call_expression** `m_strOBJ_REACH_ZONE.c_str()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L140) **return_statement** `return m_strOBJ_REACH_ZONE.c_str();`

### GetOBJ_DEFENSE_ZONE — [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L141)

`const char* GetOBJ_DEFENSE_ZONE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L141) **call_expression** `m_strOBJ_DEFENSE_ZONE.c_str()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L141) **return_statement** `return m_strOBJ_DEFENSE_ZONE.c_str();`

### IsNEED_NPCTALK — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L143)

`bool IsNEED_NPCTALK () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L143) **binary_expression** `m_dwNID_NPCTALK!=UINT_MAX`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L143) **return_statement** `return (m_dwNID_NPCTALK!=UINT_MAX);`

### IsNEED_QITEM — [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L144)

`bool IsNEED_QITEM () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L144) **call_expression** `m_vecMOBGEN_QITEM.empty()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L144) **return_statement** `return (!m_vecMOBGEN_QITEM.empty());`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L144) **unary_expression** `!m_vecMOBGEN_QITEM.empty()`

### IsNEED_MOBKILL — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L145)

`bool IsNEED_MOBKILL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L145) **binary_expression** `m_dwNID_MOBKILL!=UINT_MAX`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L145) **return_statement** `return (m_dwNID_MOBKILL!=UINT_MAX);`

### IsNEED_NPCGUARD — [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L146)

`bool IsNEED_NPCGUARD () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L146) **binary_expression** `m_dwNID_NPCGUARD!=UINT_MAX`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L146) **return_statement** `return (m_dwNID_NPCGUARD!=UINT_MAX);`

### IsNEED_REACHZONE — [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L147)

`bool IsNEED_REACHZONE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L147) **binary_expression** `m_sMAPID_REACH!=SNATIVEID(false)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L147) **call_expression** `SNATIVEID(false)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L147) **return_statement** `return (m_sMAPID_REACH!=SNATIVEID(false));`

### IsNEED_DEFENSEZONE — [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L148)

`bool IsNEED_DEFENSEZONE () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L148) **binary_expression** `m_sMAPID_DEFENSE!=SNATIVEID(false)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L148) **call_expression** `SNATIVEID(false)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L148) **return_statement** `return (m_sMAPID_DEFENSE!=SNATIVEID(false));`

### IsNEED_LEVEL — [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L149)

`bool IsNEED_LEVEL () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L149) **binary_expression** `m_wLevel!=USHRT_MAX`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L149) **return_statement** `return (m_wLevel!=USHRT_MAX);`

### RESET_NPCTALK — [L151–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L151-L155)

`void RESET_NPCTALK ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L153) **assignment_expression** `m_strOBJ_NPCTALK = "<string>"`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L154) **assignment_expression** `m_dwNID_NPCTALK = UINT_MAX`

### RESET_MOBGEN_QITEM — [L157–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L157-L161)

`void RESET_MOBGEN_QITEM ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L159) **assignment_expression** `m_strOBJ_MOBGEN_QITEM = "<string>"`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L160) **call_expression** `m_vecMOBGEN_QITEM.clear()`

### RESET_MOBKILL — [L163–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L163-L168)

`void RESET_MOBKILL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L165) **assignment_expression** `m_strOBJ_MOBKILL = "<string>"`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L166) **assignment_expression** `m_dwNID_MOBKILL = UINT_MAX`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L167) **assignment_expression** `m_dwNUM_MOBKILL = 0`

### RESET_NPCGUARD — [L170–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L170-L174)

`void RESET_NPCGUARD ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L172) **assignment_expression** `m_strOBJ_NPCGUARD = "<string>"`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L173) **assignment_expression** `m_dwNID_NPCGUARD = UINT_MAX`

### RESET_REACHZONE — [L176–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L176-L183)

`void RESET_REACHZONE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L178) **assignment_expression** `m_strOBJ_REACH_ZONE = "<string>"`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L179) **assignment_expression** `m_sMAPID_REACH = SNATIVEID(false)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L179) **call_expression** `SNATIVEID(false)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L180) **assignment_expression** `m_wPOSX_REACH = (0)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L181) **assignment_expression** `m_wPOSY_REACH = (0)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L182) **assignment_expression** `m_wRADIUS_REACH = (60)`

### RESET_DEFENSE — [L185–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L185-L193)

`void RESET_DEFENSE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L187) **assignment_expression** `m_strOBJ_DEFENSE_ZONE = "<string>"`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L188) **assignment_expression** `m_sMAPID_DEFENSE = SNATIVEID(false)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L188) **call_expression** `SNATIVEID(false)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L189) **assignment_expression** `m_wPOSX_DEFENSE = (0)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L190) **assignment_expression** `m_wPOSY_DEFENSE = (0)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L191) **assignment_expression** `m_wRADIUS_DEFENSE = (0)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L192) **assignment_expression** `m_fDEFENSE_TIME = (0.0f)`

### RESET_LEVEL — [L195–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L195-L198)

`void RESET_LEVEL ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L197) **assignment_expression** `m_wLevel = USHRT_MAX`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`SNATIVEID`](../../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L147), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L148), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L179), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L188)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L133), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L134), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L136), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L137), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L138), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L139), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L140), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L141)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L160)
- [`empty`](../../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L144)

## Lexical fallback (review macro or parser coverage)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestStep.h#L53) `enum { VERSION = 0x0201, };`
