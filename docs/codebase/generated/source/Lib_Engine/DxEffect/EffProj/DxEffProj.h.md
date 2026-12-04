# RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h

Source: [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h)

- Encoding: `cp949`; lines: 30
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L2) `./DxEffProjGetItem.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjGetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjGetItem.h)

## Types, fields, declarations, enumerators and macros
- [L6–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L6-L30) **class_specifier** `DxEffProjMan`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L9) **field_declaration** `DxEffProjGetItem m_sGetItemEFF;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L15) **field_declaration** `void OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L16) **field_declaration** `void OnResetDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L17) **field_declaration** `void OnLostDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L18) **field_declaration** `void OnDestroyDevice();`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L21) **field_declaration** `void FrameMove( float fElapsedTime );`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L22) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L25) **declaration** `DxEffProjMan();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L26) **declaration** `~DxEffProjMan();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L29) **field_declaration** `static DxEffProjMan& GetInstance();`

## Function list
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L12) `void EnableGetItemEFF( BOOL bUse )` → [`EnableGetItemEFF`](../../../../symbols/c7.md#sym-c78205210bbd8943a899e7fdcd9da069443ea32f)

### EnableGetItemEFF — [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L12)

`void EnableGetItemEFF( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L12) **call_expression** `m_sGetItemEFF.EnableEFF( bUse )`

## Call-name cross-reference candidates
- [`EnableEFF`](../../../../symbols/87.md#sym-870830a138d8e8f60b57476757887f0bbfeb453e): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h#L12)
