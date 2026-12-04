# RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h

Source: [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h)

- Encoding: `cp949`; lines: 30
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L2) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L5) **class_specifier** `DxEffKeepMain`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L6) **class_specifier** `DxEffKeepDataMain`
- [L8–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L8-L30) **class_specifier** `DxEffKeepPlayer`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L11) **type_definition** `typedef std::map<TSTRING,DxEffKeepMain*> MAP_EFFKEEPMAIN;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L12) **type_definition** `typedef MAP_EFFKEEPMAIN::iterator MAP_EFFKEEPMAIN_ITER;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L14) **field_declaration** `MAP_EFFKEEPMAIN m_mapEff;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L17) **field_declaration** `void CreateEff( DxEffKeepDataMain* pEff );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L18) **field_declaration** `void DeleteEff( const TCHAR* pName );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L19) **field_declaration** `void Reset();`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L21) **field_declaration** `void CleanUp();`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L24) **field_declaration** `void FrameMove( float fElapsedTime, SKINEFFDATA& sSKINEFFDATA );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L25) **field_declaration** `void Render( const LPDIRECT3DDEVICEQ pd3dDevice );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L28) **declaration** `DxEffKeepPlayer();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L29) **declaration** `~DxEffKeepPlayer();`

## Lexical fallback (review macro or parser coverage)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L11) `typedef std::map<TSTRING,DxEffKeepMain*> MAP_EFFKEEPMAIN;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L17) `void CreateEff( DxEffKeepDataMain* pEff );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.h#L18) `void DeleteEff( const TCHAR* pName );`
