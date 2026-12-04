# RanSource/Lib_Engine/GUInterface/UIControlDefine.h

Source: [RanSource/Lib_Engine/GUInterface/UIControlDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h)

- Encoding: `cp949`; lines: 29
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L3) **declaration** `const long UI_DEFRESOLUTION = MAKELONG ( 600, 800 );`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L4) **declaration** `const float UI_FADETIME = 0.25f;`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L11) **declaration** `const WORD UI_FLAG_LEFT = 0x0000;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L12) **declaration** `const WORD UI_FLAG_RIGHT = 0x0001;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L13) **declaration** `const WORD UI_FLAG_CENTER_X = 0x0002;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L14) **declaration** `const WORD UI_FLAG_TOP = 0x0004;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L15) **declaration** `const WORD UI_FLAG_BOTTOM = 0x0008;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L16) **declaration** `const WORD UI_FLAG_CENTER_Y = 0x0010;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L19) **declaration** `const WORD UI_FLAG_XSIZE = 0x0020;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L20) **declaration** `const WORD UI_FLAG_YSIZE = 0x0040;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L23) **declaration** `const WORD UI_FLAG_XSIZE_PROPORTION = 0x0080;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L24) **declaration** `const WORD UI_FLAG_YSIZE_PROPORTION = 0x0100;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L26) **declaration** `const WORD UI_FLAG_DEFAULT = UI_FLAG_LEFT \| UI_FLAG_TOP;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L28) **declaration** `BOOL CHECK_ALIGN_FLAG( WORD wFlag );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L29) **declaration** `WORD GET_ALIGN_FLAG( const TCHAR * szAlignX, const TCHAR * szAlignY, const TCHAR * szSizeX, const TCHAR * szSizeY );`

## Global, member initializer and inline expression evidence
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L3) **call_expression** `MAKELONG ( 600, 800 )`
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L3) **init_declarator** `UI_DEFRESOLUTION = MAKELONG ( 600, 800 )`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L4) **init_declarator** `UI_FADETIME = 0.25f`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L11) **init_declarator** `UI_FLAG_LEFT = 0x0000`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L12) **init_declarator** `UI_FLAG_RIGHT = 0x0001`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L13) **init_declarator** `UI_FLAG_CENTER_X = 0x0002`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L14) **init_declarator** `UI_FLAG_TOP = 0x0004`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L15) **init_declarator** `UI_FLAG_BOTTOM = 0x0008`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L16) **init_declarator** `UI_FLAG_CENTER_Y = 0x0010`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L19) **init_declarator** `UI_FLAG_XSIZE = 0x0020`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L20) **init_declarator** `UI_FLAG_YSIZE = 0x0040`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L23) **init_declarator** `UI_FLAG_XSIZE_PROPORTION = 0x0080`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L24) **init_declarator** `UI_FLAG_YSIZE_PROPORTION = 0x0100`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L26) **binary_expression** `UI_FLAG_LEFT \| UI_FLAG_TOP`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L26) **init_declarator** `UI_FLAG_DEFAULT = UI_FLAG_LEFT \| UI_FLAG_TOP`

## Call-name cross-reference candidates
- [`MAKELONG`](../../../symbols/7c.md#sym-7c1bb785696660fca344eb05c7f6b27f66bd2d42): [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L3)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h#L29) `WORD GET_ALIGN_FLAG( const TCHAR * szAlignX, const TCHAR * szAlignY, const TCHAR * szSizeX, const TCHAR * szSizeY );`
