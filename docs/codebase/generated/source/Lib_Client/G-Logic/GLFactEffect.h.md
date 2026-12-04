# RanSource/Lib_Client/G-Logic/GLFactEffect.h

Source: [RanSource/Lib_Client/G-Logic/GLFactEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h)

- Encoding: `utf-8-sig`; lines: 31
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L7) `./GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L9) `./GLCharDefine.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L10) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L11) `../../Lib_Engine/Meshs/DxSkinChar.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L2-L3) **preproc_def** `#define GLFACTEFFECT_H_`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L16) **declaration** `void NewBlowEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, EMSTATE_BLOW emBLOW, const D3DXMATRIX &_matTrans, D3DXVECTOR3 &_vDir );`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L17) **declaration** `void DeleteBlowEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, EMSTATE_BLOW emBLOW );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L18) **declaration** `void DeleteBlowSingleEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSTATEBLOW *_sSTATEBLOWS );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L20) **declaration** `void NewSkillFactEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, const SNATIVEID &nidSKILL, const D3DXMATRIX &_matTrans, D3DXVECTOR3 &_vDir );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L21) **declaration** `void DeleteSkillFactEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, const SNATIVEID &nidSKILL );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L23) **declaration** `HRESULT UpdateSkillEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L25) **declaration** `HRESULT ReNewEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS, const D3DXMATRIX &_matTrans, D3DXVECTOR3 &_vDir );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L27) **declaration** `HRESULT DeleteEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L28) **declaration** `HRESULT DeleteAllEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS );`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L1) `#ifndef GLFACTEFFECT_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L2) `#define GLFACTEFFECT_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L6) `#endif`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L31) `#endif`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L4) **binary_expression** `_MSC_VER > 1000`

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L16) `void NewBlowEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, EMSTATE_BLOW emBLOW, const D3DXMATRIX &_matTrans, D3DXVECTOR3 &_vDir );`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L17) `void DeleteBlowEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, EMSTATE_BLOW emBLOW );`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L18) `void DeleteBlowSingleEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSTATEBLOW *_sSTATEBLOWS );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L20) `void NewSkillFactEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, const SNATIVEID &nidSKILL, const D3DXMATRIX &_matTrans, D3DXVECTOR3 &_vDir );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L21) `void DeleteSkillFactEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, const SNATIVEID &nidSKILL );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L23) `HRESULT UpdateSkillEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L25) `HRESULT ReNewEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS, const D3DXMATRIX &_matTrans, D3DXVECTOR3 &_vDir );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L27) `HRESULT DeleteEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS );`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLFactEffect.h#L28) `HRESULT DeleteAllEffect( const STARGETID &_sTarID, DxSkinChar* _pSkinChar, SSKILLFACT *_sSKILLFACT, SSTATEBLOW *_sSTATEBLOWS );`
