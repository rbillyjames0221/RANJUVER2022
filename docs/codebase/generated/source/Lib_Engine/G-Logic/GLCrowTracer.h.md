# RanSource/Lib_Engine/G-Logic/GLCrowTracer.h

Source: [RanSource/Lib_Engine/G-Logic/GLCrowTracer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h)

- Encoding: `utf-8-sig`; lines: 15
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L3) `GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L7) **class_specifier** `DxSkinChar`
- [L8–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L8-L15) **class_specifier** `GLCrowTracer`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L11) **field_declaration** `virtual BOOL IsVisibleCV ( const STARGETID & sTargetID ) = 0;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L12) **field_declaration** `virtual D3DXVECTOR3 GetTargetPos ( const STARGETID &sTargetID ) = 0;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L13) **field_declaration** `virtual DxSkinChar* GetSkinChar ( const STARGETID &sTargetID ) = 0;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L14) **field_declaration** `virtual float GetCrowDir ( const STARGETID &sTargetID ) = 0;`

## Function list
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L5) `inline D3DXVECTOR3 VERROR()` → [`VERROR`](../../../symbols/fe.md#sym-fed0e1e42db38fe38cbb12f3942e531d171e7b6c)

### VERROR — [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L5)

`inline D3DXVECTOR3 VERROR()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L5) **call_expression** `D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX)`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L5) **return_statement** `return D3DXVECTOR3(FLT_MAX,FLT_MAX,FLT_MAX);`

## Call-name cross-reference candidates
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L5)

## Lexical fallback (review macro or parser coverage)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L11) `virtual BOOL IsVisibleCV ( const STARGETID & sTargetID ) = 0;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L12) `virtual D3DXVECTOR3 GetTargetPos ( const STARGETID &sTargetID ) = 0;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L13) `virtual DxSkinChar* GetSkinChar ( const STARGETID &sTargetID ) = 0;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h#L14) `virtual float GetCrowDir ( const STARGETID &sTargetID ) = 0;`
