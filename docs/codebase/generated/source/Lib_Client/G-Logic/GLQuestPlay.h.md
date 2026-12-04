# RanSource/Lib_Client/G-Logic/GLQuestPlay.h

Source: [RanSource/Lib_Client/G-Logic/GLQuestPlay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h)

- Encoding: `utf-8-sig`; lines: 57
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L2) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L5) **class_specifier** `CByteStream`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L6) **class_specifier** `GLQUESTPROG`
- [L8–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L8-L57) **class_specifier** `GLQuestPlay`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L11) **enumerator** `VERSION = 0x0001`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L13) **type_definition** `typedef std::map<DWORD,GLQUESTPROG*> MAPQUEST;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L14) **type_definition** `typedef MAPQUEST::iterator MAPQUEST_ITER;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L15) **type_definition** `typedef MAPQUEST::const_iterator MAPQUEST_CITER;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L18) **field_declaration** `MAPQUEST m_mapQuestProc;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L19) **field_declaration** `MAPQUEST m_mapQuestEnd;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L26) **field_declaration** `bool GetReqREADING ( DWORD &dwNID );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L27) **field_declaration** `void ResetReqREADING ( DWORD dwNID );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L30) **field_declaration** `GLQUESTPROG* FindProc ( DWORD dwQuestID );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L31) **field_declaration** `GLQUESTPROG* FindEnd ( DWORD dwQuestID );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L34) **field_declaration** `bool InsertProc ( const GLQUESTPROG &sQuestProg );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L35) **field_declaration** `bool DeleteProc ( DWORD dwQuestID );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L38) **field_declaration** `bool InsertEnd ( const GLQUESTPROG &sQuestProg );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L39) **field_declaration** `bool DeleteEnd ( DWORD dwQuestID );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L42) **field_declaration** `HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L45) **field_declaration** `void DeleteAll ();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L48) **field_declaration** `GLQuestPlay& operator= ( GLQuestPlay& value );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L51) **field_declaration** `bool SET_BYBUFFER ( CByteStream &ByteStream ) const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L52) **field_declaration** `bool GET_BYBUFFER ( CByteStream &ByteStream );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L55) **declaration** `GLQuestPlay ();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L56) **declaration** `~GLQuestPlay ();`

## Function list
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L22) `GLQuestPlay::MAPQUEST& GetQuestProc ()` → [`GetQuestProc`](../../../symbols/f2.md#sym-f201f4f6f0133d35706eebe9168fe33ee1514515)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L23) `GLQuestPlay::MAPQUEST& GetQuestEnd ()` → [`GetQuestEnd`](../../../symbols/bd.md#sym-bd08d7fb5cd006f6932024c6ccbf453eeedcfeec)

### GetQuestProc — [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L22)

`GLQuestPlay::MAPQUEST& GetQuestProc ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L22) **return_statement** `return m_mapQuestProc;`

### GetQuestEnd — [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L23)

`GLQuestPlay::MAPQUEST& GetQuestEnd ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L23) **return_statement** `return m_mapQuestEnd;`

## Lexical fallback (review macro or parser coverage)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L11) `enum { VERSION = 0x0001, };`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L13) `typedef std::map<DWORD,GLQUESTPROG*> MAPQUEST;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L30) `GLQUESTPROG* FindProc ( DWORD dwQuestID );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestPlay.h#L31) `GLQUESTPROG* FindEnd ( DWORD dwQuestID );`
