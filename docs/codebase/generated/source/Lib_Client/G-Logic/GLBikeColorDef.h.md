# RanSource/Lib_Client/G-Logic/GLBikeColorDef.h

Source: [RanSource/Lib_Client/G-Logic/GLBikeColorDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h)

- Encoding: `utf-8-sig`; lines: 70
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L11) `../../Lib_Engine/Meshs/DxPieceDefine.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxPieceDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxPieceDefine.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L13) `GLItemVehicle.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItemVehicle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemVehicle.h)

## Function list
- [L15–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L15-L51) `inline EMPIECECHAR BIKE_COLOR_SLOT_TO_PIECE ( BIKE_COLOR_SLOT_PART emSlot )` → [`BIKE_COLOR_SLOT_TO_PIECE`](../../../symbols/1b.md#sym-1b518117455c0c7e6f9e875e48fd2e44bbee1e2e)
- [L53–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L53-L70) `inline BOOL IS_BIKECOLOR_1( BIKE_COLOR_SLOT_PART emSlot )` → [`IS_BIKECOLOR_1`](../../../symbols/22.md#sym-22254cb32f423f2b71ee5ad23077e4419d95dba4)

### BIKE_COLOR_SLOT_TO_PIECE — [L15–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L15-L51)

`inline EMPIECECHAR BIKE_COLOR_SLOT_TO_PIECE ( BIKE_COLOR_SLOT_PART emSlot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L17) **switch_statement** `switch( emSlot )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L19) **case_statement** `case BIKE_COLOR_SLOT_PART_A1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L20) **case_statement** `case BIKE_COLOR_SLOT_PART_A2`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L21) **return_statement** `return PIECE_UPBODY;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L22) **break_statement** `break;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L24) **case_statement** `case BIKE_COLOR_SLOT_PART_B1`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L25) **case_statement** `case BIKE_COLOR_SLOT_PART_B2`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L26) **return_statement** `return PIECE_LOBODY;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L27) **break_statement** `break;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L29) **case_statement** `case BIKE_COLOR_SLOT_PART_C1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L30) **case_statement** `case BIKE_COLOR_SLOT_PART_C2`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L31) **return_statement** `return PIECE_GLOVE;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L32) **break_statement** `break;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L34) **case_statement** `case BIKE_COLOR_SLOT_PART_D1`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L35) **case_statement** `case BIKE_COLOR_SLOT_PART_D2`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L36) **return_statement** `return PIECE_RHAND;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L37) **break_statement** `break;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L39) **case_statement** `case BIKE_COLOR_SLOT_PART_E1`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L40) **case_statement** `case BIKE_COLOR_SLOT_PART_E2`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L41) **return_statement** `return PIECE_LHAND;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L42) **break_statement** `break;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L44) **case_statement** `case BIKE_COLOR_SLOT_PART_F1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L45) **case_statement** `case BIKE_COLOR_SLOT_PART_F2`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L46) **return_statement** `return PIECE_FOOT;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L47) **break_statement** `break;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L49) **case_statement** `default`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L49) **return_statement** `return PIECE_SIZE;`

### IS_BIKECOLOR_1 — [L53–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L53-L70)

`inline BOOL IS_BIKECOLOR_1( BIKE_COLOR_SLOT_PART emSlot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L55) **switch_statement** `switch( emSlot )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L57) **case_statement** `case BIKE_COLOR_SLOT_PART_A1`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L58) **case_statement** `case BIKE_COLOR_SLOT_PART_B1`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L59) **case_statement** `case BIKE_COLOR_SLOT_PART_C1`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L60) **case_statement** `case BIKE_COLOR_SLOT_PART_D1`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L61) **case_statement** `case BIKE_COLOR_SLOT_PART_E1`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L62) **case_statement** `case BIKE_COLOR_SLOT_PART_F1`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L63) **return_statement** `return TRUE;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L64) **break_statement** `break;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L66) **case_statement** `default`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L66) **return_statement** `return FALSE;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLBikeColorDef.h#L69) **return_statement** `return FALSE;`
