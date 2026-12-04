# RanSource/Lib_Client/G-Logic/GLCDMDefine.h

Source: [RanSource/Lib_Client/G-Logic/GLCDMDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h)

- Encoding: `cp949`; lines: 186
- Parsed function definitions: 15; syntax errors: 3
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L2) `GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L5-L6) **preproc_def** `#define RANKING_NUM 10`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L6-L7) **preproc_def** `#define CLUB_NAME 10`
- [L8–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L8-L18) **struct_specifier** `SCDM_TIME`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L10) **field_declaration** `DWORD dwWeekDay;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L11) **field_declaration** `DWORD dwStartTime;`
- [L20–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L20-L54) **struct_specifier** `SCDM_RANK_EX`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L22) **field_declaration** `WORD wClubRanking;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L23) **field_declaration** `WORD wKillNum;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L24) **field_declaration** `WORD wDeathNum;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L25) **field_declaration** `char szClubName[CLUB_NAME+1];`
- [L56–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L56-L108) **struct_specifier** `SCDM_RANK_INFO`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L58) **field_declaration** `int nIndex;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L59) **field_declaration** `DWORD dwClubID;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L60) **field_declaration** `WORD wClubRanking;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L61) **field_declaration** `WORD wKillNum;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L62) **field_declaration** `WORD wDeathNum;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L63) **field_declaration** `char szClubName[CLUB_NAME+1];`
- [L110–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L110-L162) **struct_specifier** `SCDM_RANK`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L112) **field_declaration** `int nIndex;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L113) **field_declaration** `WORD wClubRanking;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L114) **field_declaration** `char szClubName[CLUB_NAME+1];`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L117) **field_declaration** `WORD wKillNum;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L118) **field_declaration** `WORD wDeathNum;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L164) **type_definition** `typedef std::vector<SCDM_RANK_INFO> CDM_RANK_INFO_VEC;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L165) **type_definition** `typedef CDM_RANK_INFO_VEC::iterator CDM_RANK_INFO_VEC_ITER;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L167) **type_definition** `typedef std::vector<SCDM_RANK> CDM_RANK_VEC;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L168) **type_definition** `typedef CDM_RANK_VEC::iterator CDM_RANK_VEC_ITER;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L170) **type_definition** `typedef std::map<DWORD,SCDM_RANK_INFO> CDM_RANK_INFO_MAP;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L171) **type_definition** `typedef CDM_RANK_INFO_MAP::iterator CDM_RANK_INFO_MAP_ITER;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L173) **type_definition** `typedef std::set<DWORD> CDM_AWARD_CHAR;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L174) **type_definition** `typedef CDM_AWARD_CHAR::iterator CDM_AWARD_CHAR_ITER;`
- [L176–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L176-L186) **struct_specifier** `SCDM_AWARD_ITEM`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L178) **field_declaration** `SNATIVEID nAwardItem[4];`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L179) **field_declaration** `DWORD dwAwardLimit;`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L5) `#define RANKING_NUM 10`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L6) `#define CLUB_NAME 10`

## Function list
- [L13–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L13-L17) `SCDM_TIME () : dwWeekDay(0), dwStartTime(0)` → [`SCDM_TIME`](../../../symbols/74.md#sym-743e5aa611b6491af35414ca51fc6285e5eedecd)
- [L27–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L27-L33) `SCDM_RANK_EX() : wClubRanking(0) , wKillNum (0) , wDeathNum(0)` → [`SCDM_RANK_EX`](../../../symbols/8c.md#sym-8c8785a70b3ae546d0c0093c2d05e095140c3681)
- [L35–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L35-L42) `void Init()` → [`Init`](../../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L44-L52) `SCDM_RANK_EX& operator = ( const SCDM_RANK_EX& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L65–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L65-L73) `SCDM_RANK_INFO() : nIndex ( -1 ) , dwClubID( CLUB_NULL ) , wClubRanking(0) , wKillNum(0) , wDeathNum(0)` → [`SCDM_RANK_INFO`](../../../symbols/b3.md#sym-b3a9dec659321bfaa43c653937e4599a49410d85)
- [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L75-L78) `SCDM_RANK_INFO ( const SCDM_RANK_INFO &value )` → [`SCDM_RANK_INFO`](../../../symbols/b3.md#sym-b3a9dec659321bfaa43c653937e4599a49410d85)
- [L80–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L80-L91) `SCDM_RANK_INFO& operator = ( const SCDM_RANK_INFO& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L93–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L93-L99) `bool operator < ( const SCDM_RANK_INFO& sCdmRank )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L101–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L101-L107) `bool operator == ( const SCDM_RANK_INFO& sCdmRank )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L120–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L120-L127) `SCDM_RANK() : nIndex(-1) , wClubRanking (0) , wKillNum(0) , wDeathNum(0)` → [`SCDM_RANK`](../../../symbols/95.md#sym-95e868fe07d46d4bc3ab3239e0ee267bb99d5be7)
- [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L129-L132) `SCDM_RANK ( const SCDM_RANK &value )` → [`SCDM_RANK`](../../../symbols/95.md#sym-95e868fe07d46d4bc3ab3239e0ee267bb99d5be7)
- [L134–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L134-L144) `SCDM_RANK& operator = ( const SCDM_RANK& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L146-L149) `SCDM_RANK ( const SCDM_RANK_INFO &value )` → [`SCDM_RANK`](../../../symbols/95.md#sym-95e868fe07d46d4bc3ab3239e0ee267bb99d5be7)
- [L151–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L151-L161) `SCDM_RANK& operator = ( const SCDM_RANK_INFO& rvalue )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L181-L185) `SCDM_AWARD_ITEM() : dwAwardLimit(4)` → [`SCDM_AWARD_ITEM`](../../../symbols/7d.md#sym-7d1a7cf28bf56c1e3c5b24e2fb17cb8d86e14618)

### SCDM_TIME — [L13–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L13-L17)

`SCDM_TIME () : dwWeekDay(0), dwStartTime(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SCDM_RANK_EX — [L27–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L27-L33)

`SCDM_RANK_EX() : wClubRanking(0) , wKillNum (0) , wDeathNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L32) **binary_expression** `CLUB_NAME+1`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L32) **binary_expression** `sizeof(char) * (CLUB_NAME+1)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L32) **call_expression** `memset( szClubName, 0, sizeof(char) * (CLUB_NAME+1) )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L32) **sizeof_expression** `sizeof(char)`

### Init — [L35–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L35-L42)

`void Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L37) **assignment_expression** `wClubRanking = 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L38) **assignment_expression** `wKillNum = 0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L39) **assignment_expression** `wDeathNum = 0`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L41) **binary_expression** `CLUB_NAME+1`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L41) **call_expression** `StringCchCopy( szClubName, CLUB_NAME+1, "<string>" )`

### operator = — [L44–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L44-L52)

`SCDM_RANK_EX& operator = ( const SCDM_RANK_EX& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L46) **assignment_expression** `wClubRanking = rvalue.wClubRanking`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L47) **assignment_expression** `wKillNum = rvalue.wKillNum`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L48) **assignment_expression** `wDeathNum = rvalue.wDeathNum`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L49) **binary_expression** `CLUB_NAME+1`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L49) **call_expression** `StringCchCopy( szClubName, CLUB_NAME+1, rvalue.szClubName )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L51) **return_statement** `return *this;`

### SCDM_RANK_INFO — [L65–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L65-L73)

`SCDM_RANK_INFO() : nIndex ( -1 ) , dwClubID( CLUB_NULL ) , wClubRanking(0) , wKillNum(0) , wDeathNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L72) **binary_expression** `CLUB_NAME+1`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L72) **binary_expression** `sizeof(char) * (CLUB_NAME+1)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L72) **call_expression** `memset( szClubName, 0, sizeof(char) * (CLUB_NAME+1) )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L72) **sizeof_expression** `sizeof(char)`

### SCDM_RANK_INFO — [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L75-L78)

`SCDM_RANK_INFO ( const SCDM_RANK_INFO &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L80–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L80-L91)

`SCDM_RANK_INFO& operator = ( const SCDM_RANK_INFO& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L82) **assignment_expression** `nIndex = rvalue.nIndex`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L83) **assignment_expression** `dwClubID = rvalue.dwClubID`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L84) **assignment_expression** `wClubRanking = rvalue.wClubRanking`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L85) **binary_expression** `CLUB_NAME+1`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L85) **call_expression** `StringCchCopy( szClubName, CLUB_NAME+1, rvalue.szClubName )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L87) **assignment_expression** `wKillNum = rvalue.wKillNum`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L88) **assignment_expression** `wDeathNum = rvalue.wDeathNum`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L90) **return_statement** `return *this;`

### operator < — [L93–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L93-L99)

`bool operator < ( const SCDM_RANK_INFO& sCdmRank )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L95) **binary_expression** `wKillNum > sCdmRank.wKillNum`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L95) **if_statement** `if ( wKillNum > sCdmRank.wKillNum )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L95) **return_statement** `return true;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L96) **binary_expression** `wDeathNum < sCdmRank.wDeathNum`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L96) **binary_expression** `wKillNum == sCdmRank.wKillNum`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L96) **binary_expression** `wKillNum == sCdmRank.wKillNum && wDeathNum < sCdmRank.wDeathNum`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L96) **if_statement** `if ( wKillNum == sCdmRank.wKillNum && wDeathNum < sCdmRank.wDeathNum )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L96) **return_statement** `return true;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L98) **return_statement** `return false;`

### operator == — [L101–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L101-L107)

`bool operator == ( const SCDM_RANK_INFO& sCdmRank )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L103) **binary_expression** `wDeathNum == sCdmRank.wDeathNum`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L103) **binary_expression** `wKillNum == sCdmRank.wKillNum`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L103) **binary_expression** `wKillNum == sCdmRank.wKillNum && wDeathNum == sCdmRank.wDeathNum`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L103) **if_statement** `if ( wKillNum == sCdmRank.wKillNum && wDeathNum == sCdmRank.wDeathNum )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L103) **return_statement** `return true;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L105) **return_statement** `return false;`

### SCDM_RANK — [L120–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L120-L127)

`SCDM_RANK() : nIndex(-1) , wClubRanking (0) , wKillNum(0) , wDeathNum(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L126) **binary_expression** `CLUB_NAME+1`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L126) **binary_expression** `sizeof(char) * (CLUB_NAME+1)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L126) **call_expression** `memset( szClubName, 0, sizeof(char) * (CLUB_NAME+1) )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L126) **sizeof_expression** `sizeof(char)`

### SCDM_RANK — [L129–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L129-L132)

`SCDM_RANK ( const SCDM_RANK &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L134–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L134-L144)

`SCDM_RANK& operator = ( const SCDM_RANK& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L136) **assignment_expression** `nIndex = rvalue.nIndex`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L137) **assignment_expression** `wClubRanking = rvalue.wClubRanking`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L138) **binary_expression** `CLUB_NAME+1`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L138) **call_expression** `StringCchCopy( szClubName, CLUB_NAME+1, rvalue.szClubName )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L140) **assignment_expression** `wKillNum = rvalue.wKillNum`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L141) **assignment_expression** `wDeathNum = rvalue.wDeathNum`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L143) **return_statement** `return *this;`

### SCDM_RANK — [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L146-L149)

`SCDM_RANK ( const SCDM_RANK_INFO &value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator = — [L151–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L151-L161)

`SCDM_RANK& operator = ( const SCDM_RANK_INFO& rvalue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L153) **assignment_expression** `nIndex = rvalue.nIndex`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L154) **assignment_expression** `wClubRanking = rvalue.wClubRanking`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L155) **binary_expression** `CLUB_NAME+1`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L155) **call_expression** `StringCchCopy( szClubName, CLUB_NAME+1, rvalue.szClubName )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L157) **assignment_expression** `wKillNum = rvalue.wKillNum`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L158) **assignment_expression** `wDeathNum = rvalue.wDeathNum`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L160) **return_statement** `return *this;`

### SCDM_AWARD_ITEM — [L181–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L181-L185)

`SCDM_AWARD_ITEM() : dwAwardLimit(4)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L184) **binary_expression** `sizeof( SNATIVEID ) * 4`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L184) **call_expression** `memset( nAwardItem, -1, sizeof( SNATIVEID ) * 4 )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L184) **sizeof_expression** `sizeof( SNATIVEID )`

## Global, member initializer and inline expression evidence
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L25) **binary_expression** `CLUB_NAME+1`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L63) **binary_expression** `CLUB_NAME+1`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L114) **binary_expression** `CLUB_NAME+1`

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L41), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L49), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L85), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L138), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L155)
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L32), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L72), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L126), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L184)

## Lexical fallback (review macro or parser coverage)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L44) `SCDM_RANK_EX& operator = ( const SCDM_RANK_EX& rvalue )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L66) `: nIndex ( -1 )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L80) `SCDM_RANK_INFO& operator = ( const SCDM_RANK_INFO& rvalue )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L101) `bool operator == ( const SCDM_RANK_INFO& sCdmRank )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L121) `: nIndex(-1)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L134) `SCDM_RANK& operator = ( const SCDM_RANK& rvalue )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L151) `SCDM_RANK& operator = ( const SCDM_RANK_INFO& rvalue )`

## Parser issue locations
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L77) ERROR
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L131) ERROR
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCDMDefine.h#L148) ERROR
