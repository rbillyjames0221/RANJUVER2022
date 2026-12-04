# RanSource/Lib_Client/G-Logic/PKRankData.h

Source: [RanSource/Lib_Client/G-Logic/PKRankData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h)

- Encoding: `utf-8-sig`; lines: 158
- Parsed function definitions: 9; syntax errors: 1
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L1) `GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L4) `set` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L5) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L9-L10) **preproc_def** `#define PKRANK_NUM 10`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L10-L11) **preproc_def** `#define PKNOTIF_NUM 10`
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L11-L12) **preproc_def** `#define HISTORY_TIMER 7`
- [L13–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L13-L68) **struct_specifier** `SPK_RANK`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L15) **field_declaration** `int nIndex;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L16) **field_declaration** `WORD wRank;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L17) **field_declaration** `DWORD dwCharID;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L18) **field_declaration** `char szCharName[CHAR_SZNAME];`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L19) **field_declaration** `BYTE cClass;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L20) **field_declaration** `BYTE cSchool;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L21) **field_declaration** `WORD wKills;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L22) **field_declaration** `WORD wDeaths;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L70) **type_definition** `typedef std::map< DWORD, SPK_RANK > PK_RANK_PLAYER_MAP;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L71) **type_definition** `typedef PK_RANK_PLAYER_MAP::iterator PK_RANK_PLAYER_MAP_ITER;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L73) **type_definition** `typedef std::vector<SPK_RANK> PK_RANK_PLAYER_VEC;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L74) **type_definition** `typedef PK_RANK_PLAYER_VEC::iterator PK_RANK_PLAYER_VEC_ITER;`
- [L77–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L77-L102) **struct_specifier** `SPK_RANK_SELF`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L79) **field_declaration** `DWORD dwCharID;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L80) **field_declaration** `WORD wRank;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L81) **field_declaration** `WORD wKills;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L82) **field_declaration** `WORD wDeaths;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L83) **field_declaration** `BOOL bValid;`
- [L104–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L104-L128) **struct_specifier** `SPK_HISTORY`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L106) **field_declaration** `DWORD dwKiller;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L107) **field_declaration** `DWORD dwKilled;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L108) **field_declaration** `char szCharKiller[CHAR_SZNAME];`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L109) **field_declaration** `char szCharKilled[CHAR_SZNAME];`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L110) **field_declaration** `BYTE cClassKiller;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L111) **field_declaration** `BYTE cClassKilled;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L112) **field_declaration** `BYTE cSchoolKiller;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L113) **field_declaration** `BYTE cSchoolKilled;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L114) **field_declaration** `float fTimer;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L130) **type_definition** `typedef std::vector<SPK_HISTORY> PK_HISTORY_VEC;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L131) **type_definition** `typedef PK_HISTORY_VEC::iterator PK_HISTORY_VEC_ITER;`
- [L134–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L134-L147) **struct_specifier** `SPK_REWARD`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L136) **field_declaration** `BOOL bEnable;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L137) **field_declaration** `SNATIVEID sITEMREWARD[PKRANK_NUM];`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L138) **field_declaration** `SNATIVEID sITEMREWARDETC;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L139) **field_declaration** `WORD wMinimumKill;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L9) `#define PKRANK_NUM 10`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L10) `#define PKNOTIF_NUM 10`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L11) `#define HISTORY_TIMER 7`

## Function list
- [L24–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L24-L34) `SPK_RANK() : nIndex( -1 ) , wRank( 0 ) , dwCharID( GAEAID_NULL ) , cClass( 0 ) , cSchool( 0 ) , wKills( 0 ) , wDeaths( 0 )` → [`SPK_RANK`](../../../symbols/29.md#sym-2971f9d84a81bc34a86f3d8807ce194082c4f4d5)
- [L36–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L36-L39) `SPK_RANK ( const SPK_RANK &value )` → [`SPK_RANK`](../../../symbols/29.md#sym-2971f9d84a81bc34a86f3d8807ce194082c4f4d5)
- [L41–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L41-L53) `SPK_RANK& operator = ( const SPK_RANK& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L55–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L55-L60) `bool operator < ( const SPK_RANK& sRank )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L62-L67) `bool operator == ( const SPK_RANK& sRank )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L85–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L85-L92) `SPK_RANK_SELF() : dwCharID( GAEAID_NULL ) , wRank( 0 ) , wKills( 0 ) , wDeaths( 0 ) , bValid( FALSE )` → [`SPK_RANK_SELF`](../../../symbols/e2.md#sym-e269ea1dd8092fb207b668899c561108c9ebf210)
- [L94–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L94-L101) `void RESET()` → [`RESET`](../../../symbols/99.md#sym-995f2d9ddfbe7ab63a2a7ddd59856b61ae272710)
- [L116–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L116-L127) `SPK_HISTORY() : dwKiller( GAEAID_NULL ) , dwKilled( GAEAID_NULL ) , cClassKiller( 0 ) , cClassKilled( 0 ) , cSchoolKiller( 0 ) , cSchoolKilled( 0 ) , fTimer( 0.0f )` → [`SPK_HISTORY`](../../../symbols/6b.md#sym-6b22dc341b9f6647535ed7c3779ab76846b9ea01)
- [L141–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L141-L146) `SPK_REWARD() : bEnable( FALSE ) , wMinimumKill(0)` → [`SPK_REWARD`](../../../symbols/ce.md#sym-cea1c6bf850270f58c7889bd0adb0647c9170fef)

### SPK_RANK — [L24–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L24-L34)

`SPK_RANK() : nIndex( -1 ) , wRank( 0 ) , dwCharID( GAEAID_NULL ) , cClass( 0 ) , cSchool( 0 ) , wKills( 0 ) , wDeaths( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L33) **binary_expression** `CHAR_SZNAME +1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L33) **binary_expression** `sizeof(char) * (CHAR_SZNAME +1)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L33) **call_expression** `memset( szCharName, 0, sizeof(char) * (CHAR_SZNAME +1) )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L33) **sizeof_expression** `sizeof(char)`

### SPK_RANK — [L36–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L36-L39)

`SPK_RANK ( const SPK_RANK &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L41–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L41-L53)

`SPK_RANK& operator = ( const SPK_RANK& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L43) **assignment_expression** `nIndex = rvalue.nIndex`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L44) **assignment_expression** `wRank = rvalue.wRank`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L45) **assignment_expression** `dwCharID = rvalue.dwCharID`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L46) **assignment_expression** `cClass = rvalue.cClass`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L47) **assignment_expression** `cSchool = rvalue.cSchool`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L48) **assignment_expression** `wKills = rvalue.wKills`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L49) **assignment_expression** `wDeaths = rvalue.wDeaths`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L50) **binary_expression** `CHAR_SZNAME+1`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L50) **call_expression** `StringCchCopy( szCharName, CHAR_SZNAME+1, rvalue.szCharName )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L52) **return_statement** `return *this;`

### operator < — [L55–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L55-L60)

`bool operator < ( const SPK_RANK& sRank )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L57) **binary_expression** `wKills > sRank.wKills`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L57) **if_statement** `if ( wKills > sRank.wKills )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L57) **return_statement** `return true;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L58) **binary_expression** `wDeaths < sRank.wDeaths`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L58) **binary_expression** `wKills == sRank.wKills`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L58) **binary_expression** `wKills == sRank.wKills && wDeaths < sRank.wDeaths`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L58) **if_statement** `if ( wKills == sRank.wKills && wDeaths < sRank.wDeaths )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L58) **return_statement** `return true;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L59) **return_statement** `return false;`

### operator == — [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L62-L67)

`bool operator == ( const SPK_RANK& sRank )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L64) **binary_expression** `wDeaths == sRank.wDeaths`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L64) **binary_expression** `wKills == sRank.wKills`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L64) **binary_expression** `wKills == sRank.wKills && wDeaths == sRank.wDeaths`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L64) **if_statement** `if ( wKills == sRank.wKills && wDeaths == sRank.wDeaths )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L64) **return_statement** `return true;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L65) **return_statement** `return false;`

### SPK_RANK_SELF — [L85–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L85-L92)

`SPK_RANK_SELF() : dwCharID( GAEAID_NULL ) , wRank( 0 ) , wKills( 0 ) , wDeaths( 0 ) , bValid( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### RESET — [L94–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L94-L101)

`void RESET()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L96) **assignment_expression** `dwCharID = GAEAID_NULL`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L97) **assignment_expression** `wRank = 0`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L98) **assignment_expression** `wKills = 0`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L99) **assignment_expression** `wDeaths = 0`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L100) **assignment_expression** `bValid = FALSE`

### SPK_HISTORY — [L116–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L116-L127)

`SPK_HISTORY() : dwKiller( GAEAID_NULL ) , dwKilled( GAEAID_NULL ) , cClassKiller( 0 ) , cClassKilled( 0 ) , cSchoolKiller( 0 ) , cSchoolKilled( 0 ) , fTimer( 0.0f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L125) **binary_expression** `CHAR_SZNAME +1`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L125) **binary_expression** `sizeof(char) * (CHAR_SZNAME +1)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L125) **call_expression** `memset( szCharKiller, 0, sizeof(char) * (CHAR_SZNAME +1) )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L125) **sizeof_expression** `sizeof(char)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L126) **binary_expression** `CHAR_SZNAME +1`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L126) **binary_expression** `sizeof(char) * (CHAR_SZNAME +1)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L126) **call_expression** `memset( szCharKilled, 0, sizeof(char) * (CHAR_SZNAME +1) )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L126) **sizeof_expression** `sizeof(char)`

### SPK_REWARD — [L141–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L141-L146)

`SPK_REWARD() : bEnable( FALSE ) , wMinimumKill(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L50)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L33), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L126)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L25) `: nIndex( -1 )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L41) `SPK_RANK& operator = ( const SPK_RANK& rvalue )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L62) `bool operator == ( const SPK_RANK& sRank )`

## Parser issue locations
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/PKRankData.h#L38) ERROR
