# RanSource/Lib_Engine/GUInterface/UITextUtil.h

Source: [RanSource/Lib_Engine/GUInterface/UITextUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h)

- Encoding: `cp949`; lines: 54
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L15) **class_specifier** `CD3DFontPar`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L19) **declaration** `const DWORD LIGHTGREY = D3DCOLOR_ARGB(0xFF,0xD3,0xD3,0xD3);`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L20) **declaration** `const DWORD WHITESMOKE = D3DCOLOR_ARGB(0xFF,0xF5,0xF5,0xF5);`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L21) **declaration** `const DWORD WHITE = D3DCOLOR_ARGB(0xFF,0xFF,0xFF,0xFF);`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L22) **declaration** `const DWORD BLACK = D3DCOLOR_ARGB(0xFF,0x00,0x00,0x00);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L24) **declaration** `const DWORD DISABLE = D3DCOLOR_ARGB(0xFF,0xFF,0x00,0x00);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L25) **declaration** `const DWORD ENABLE = LIGHTGREY;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L29) **declaration** `const DWORD WINDOWTITLE = WHITESMOKE;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L32) **declaration** `BOOL IsDBCS ( const char c );`
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L34-L38) **struct_specifier** `SSTRING`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L36) **field_declaration** `CString strLine;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L37) **field_declaration** `bool bLASTLINE;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L39) **type_definition** `typedef std::vector<SSTRING> MULTILINETEXT;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L40) **type_definition** `typedef std::vector<CString> STRINGVECTOR;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L44) **declaration** `void ClearCRLFText ();`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L45) **declaration** `MULTILINETEXT& GetMLTextWithoutCRLF ( const CString& strOrigin, float fWidth, CD3DFontPar* pFont );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L48) **declaration** `MULTILINETEXT& GetMLTextWithCRLF ( const CString& strOrigin, float fWidth, CD3DFontPar* pFont );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L50) **declaration** `void ClearWordText ();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L51) **declaration** `STRINGVECTOR& GetWordText ( const CString& strOrigin );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L53) **declaration** `CString MAKE_MONEY_FORMAT ( const LONGLONG lnMoney, const int nUNIT, const CString& strUNIT_SYMBOL );`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L19) **call_expression** `D3DCOLOR_ARGB(0xFF,0xD3,0xD3,0xD3)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L19) **init_declarator** `LIGHTGREY = D3DCOLOR_ARGB(0xFF,0xD3,0xD3,0xD3)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L20) **call_expression** `D3DCOLOR_ARGB(0xFF,0xF5,0xF5,0xF5)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L20) **init_declarator** `WHITESMOKE = D3DCOLOR_ARGB(0xFF,0xF5,0xF5,0xF5)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L21) **call_expression** `D3DCOLOR_ARGB(0xFF,0xFF,0xFF,0xFF)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L21) **init_declarator** `WHITE = D3DCOLOR_ARGB(0xFF,0xFF,0xFF,0xFF)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L22) **call_expression** `D3DCOLOR_ARGB(0xFF,0x00,0x00,0x00)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L22) **init_declarator** `BLACK = D3DCOLOR_ARGB(0xFF,0x00,0x00,0x00)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L24) **call_expression** `D3DCOLOR_ARGB(0xFF,0xFF,0x00,0x00)`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L24) **init_declarator** `DISABLE = D3DCOLOR_ARGB(0xFF,0xFF,0x00,0x00)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L25) **init_declarator** `ENABLE = LIGHTGREY`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L29) **init_declarator** `WINDOWTITLE = WHITESMOKE`

## Call-name cross-reference candidates
- [`D3DCOLOR_ARGB`](../../../symbols/07.md#sym-071b1627084a8bf38d0598ae54f8db3d8e3ac176): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L19), [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L20), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L22), [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L24)

## Lexical fallback (review macro or parser coverage)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L45) `MULTILINETEXT& GetMLTextWithoutCRLF ( const CString& strOrigin, float fWidth, CD3DFontPar* pFont );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h#L48) `MULTILINETEXT& GetMLTextWithCRLF ( const CString& strOrigin, float fWidth, CD3DFontPar* pFont );`
