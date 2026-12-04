# RanSource/Lib_Client/NpcTalk/NpcTalkData.h

Source: [RanSource/Lib_Client/NpcTalk/NpcTalkData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h)

- Encoding: `utf-8-sig`; lines: 82
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L11–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L11-L37) **struct_specifier** `SNPC_ITEM`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L13) **field_declaration** `DWORD dwItemID;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L14) **field_declaration** `WORD wItemNum;`
- [L39–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L39-L59) **struct_specifier** `SSkillCondition`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L41) **field_declaration** `DWORD dwNID;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L42) **field_declaration** `WORD wLevel;`
- [L62–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L62-L82) **struct_specifier** `SNPC_BUFF`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L64) **field_declaration** `DWORD dwID;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L65) **field_declaration** `WORD wLevel;`

## Function list
- [L16–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L16-L20) `SNPC_ITEM() : dwItemID(UINT_MAX) , wItemNum(1)` → [`SNPC_ITEM`](../../../symbols/24.md#sym-2460980cb664166a29a36f7314f2af919364d1cd)
- [L22–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L22-L26) `void Reset()` → [`Reset`](../../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L28-L31) `bool operator < ( const SNPC_ITEM& rvalue ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L33-L36) `bool operator == ( const SNPC_ITEM& rvalue ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L44-L48) `SSkillCondition () : dwNID(UINT_MAX), wLevel(0xFFFF)` → [`SSkillCondition`](../../../symbols/6c.md#sym-6c2e465e87bf8d2bfb9467fc5224201d439fd4e3)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L50-L53) `bool operator < ( const SSkillCondition& rvalue ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L55-L58) `bool operator == ( const SSkillCondition& rvalue ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L67–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L67-L71) `SNPC_BUFF() : dwID(UINT_MAX) , wLevel(1)` → [`SNPC_BUFF`](../../../symbols/b7.md#sym-b75580c68949e448c86a0679e9e3955255691569)
- [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L73-L76) `bool operator < ( const SNPC_BUFF& rvalue ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L78-L81) `bool operator == ( const SNPC_BUFF& rvalue ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### SNPC_ITEM — [L16–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L16-L20)

`SNPC_ITEM() : dwItemID(UINT_MAX) , wItemNum(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Reset — [L22–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L22-L26)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L24) **assignment_expression** `dwItemID = UINT_MAX`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L25) **assignment_expression** `wItemNum = 1`

### operator < — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L28-L31)

`bool operator < ( const SNPC_ITEM& rvalue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L30) **binary_expression** `dwItemID < rvalue.dwItemID`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L30) **return_statement** `return dwItemID < rvalue.dwItemID;`

### operator == — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L33-L36)

`bool operator == ( const SNPC_ITEM& rvalue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L35) **binary_expression** `dwItemID == rvalue.dwItemID`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L35) **return_statement** `return dwItemID == rvalue.dwItemID;`

### SSkillCondition — [L44–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L44-L48)

`SSkillCondition () : dwNID(UINT_MAX), wLevel(0xFFFF)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L50-L53)

`bool operator < ( const SSkillCondition& rvalue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L52) **binary_expression** `dwNID < rvalue.dwNID`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L52) **return_statement** `return dwNID < rvalue.dwNID;`

### operator == — [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L55-L58)

`bool operator == ( const SSkillCondition& rvalue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L57) **binary_expression** `dwNID == rvalue.dwNID`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L57) **return_statement** `return dwNID == rvalue.dwNID;`

### SNPC_BUFF — [L67–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L67-L71)

`SNPC_BUFF() : dwID(UINT_MAX) , wLevel(1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### operator < — [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L73-L76)

`bool operator < ( const SNPC_BUFF& rvalue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L75) **binary_expression** `dwID < rvalue.dwID`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L75) **return_statement** `return dwID < rvalue.dwID;`

### operator == — [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L78-L81)

`bool operator == ( const SNPC_BUFF& rvalue ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L80) **binary_expression** `dwID == rvalue.dwID`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L80) **return_statement** `return dwID == rvalue.dwID;`

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L33) `bool operator == ( const SNPC_ITEM& rvalue ) const`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L55) `bool operator == ( const SSkillCondition& rvalue ) const`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/NpcTalk/NpcTalkData.h#L78) `bool operator == ( const SNPC_BUFF& rvalue ) const`
