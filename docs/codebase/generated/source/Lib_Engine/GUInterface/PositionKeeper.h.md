# RanSource/Lib_Engine/GUInterface/PositionKeeper.h

Source: [RanSource/Lib_Engine/GUInterface/PositionKeeper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h)

- Encoding: `utf-8-sig`; lines: 46
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L2) `UIDataType.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/UIDataType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L4) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L6) **class_specifier** `CUIControl`
- [L8–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L8-L46) **class_specifier** `CPositionKeeper`
- [L11–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L11-L21) **struct_specifier** `SPOSCONTROL`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L13) **field_declaration** `BOOL bSetFlag;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L14) **field_declaration** `CUIControl * pControl;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L15) **field_declaration** `UIRECT uiRect;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L25) **type_definition** `typedef std::map<UIGUID,SPOSCONTROL> POSITION_MAP;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L26) **type_definition** `typedef POSITION_MAP::iterator POSITION_MAP_ITER;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L27) **type_definition** `typedef POSITION_MAP::const_iterator POSITION_MAP_CITER;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L30) **declaration** `CPositionKeeper ();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L31) **declaration** `virtual ~CPositionKeeper ();`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L34) **field_declaration** `BOOL RegisterControl( const UIGUID& cID, CUIControl * pControl);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L35) **field_declaration** `BOOL SetPosition( const UIGUID& cID, const UIRECT& rcPos );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L36) **field_declaration** `BOOL IsSetPosition( const UIGUID& cID );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L37) **field_declaration** `BOOL ResetPosition( const UIGUID& cID );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L38) **field_declaration** `BOOL GetPosition( const UIGUID& cID, UIRECT& rcPos );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L45) **field_declaration** `POSITION_MAP m_mapPosition;`

## Function list
- [L17–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L17-L20) `SPOSCONTROL() : bSetFlag( FALSE ) , pControl( NULL )` → [`SPOSCONTROL`](../../../symbols/ad.md#sym-adb49062fad2c9e802df911f2e83a117ea439014)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L41) `void Clear()` → [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L42) `POSITION_MAP& GetPositionMap()` → [`GetPositionMap`](../../../symbols/9d.md#sym-9d09949526d1c99e0722c37f282d1d7f38db0542)

### SPOSCONTROL — [L17–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L17-L20)

`SPOSCONTROL() : bSetFlag( FALSE ) , pControl( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Clear — [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L41)

`void Clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L41) **call_expression** `m_mapPosition.clear ()`

### GetPositionMap — [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L42)

`POSITION_MAP& GetPositionMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L42) **return_statement** `return m_mapPosition;`

## Call-name cross-reference candidates
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L41)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L14) `CUIControl * pControl;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h#L34) `BOOL RegisterControl( const UIGUID& cID, CUIControl * pControl);`
