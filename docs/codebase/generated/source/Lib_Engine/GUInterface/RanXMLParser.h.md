# RanSource/Lib_Engine/GUInterface/RanXMLParser.h

Source: [RanSource/Lib_Engine/GUInterface/RanXMLParser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h)

- Encoding: `utf-8-sig`; lines: 34
- Parsed function definitions: 1; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L2) `tinyxml.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/tinyxml.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L4) `GameTextLoader.h` — relative-exact: [RanSource/Lib_Engine/GUInterface/GameTextLoader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/GameTextLoader.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L7-L8) **preproc_def** `#define MAX_TEXTLEN 1024`
- [L9–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L9-L34) **class_specifier** `CRanXMLParser`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L11) **field_declaration** `TiXmlDocument m_XmlDoc;`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L12) **field_declaration** `CString m_strLang;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L15) **declaration** `CRanXMLParser( CString & strLang );`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L16) **declaration** `~CRanXMLParser();`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L19) **field_declaration** `BOOL _ParseWORD( STRFLAG & pData );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L20) **field_declaration** `BOOL _ParseSENTENSE( STRFLAG & pData );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L21) **field_declaration** `BOOL _ParseNUMBER( STRFLAG & pData );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L24) **field_declaration** `BOOL IsValidData( const void * szValue, const TCHAR * szMsg, int nCount, const TCHAR * szID = _T("<string>") );`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L25) **field_declaration** `BOOL IsValidData( const TCHAR * szValue, const TCHAR * szMsg, int nCount, const TCHAR * szID = _T("<string>") );`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L27) **field_declaration** `BOOL Parse_XML( STRFLAG & pData, const char* lpszFilename );`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L7) `#define MAX_TEXTLEN 1024`

## Function list
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L29-L33) `BOOL Parse( STRFLAG & pData, const char* lpszFilename )` → [`Parse`](../../../symbols/b7.md#sym-b7e45a36ff3610e06a3801fd14fa6c1e6b89312f)

### Parse — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L29-L33)

`BOOL Parse( STRFLAG & pData, const char* lpszFilename )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L31) **call_expression** `ASSERT( lpszFilename )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L32) **call_expression** `Parse_XML( pData, lpszFilename )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L32) **return_statement** `return Parse_XML( pData, lpszFilename );`

## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L24) **call_expression** `_T("<string>")`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L25) **call_expression** `_T("<string>")`

## Call-name cross-reference candidates
- [`ASSERT`](../../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L31)
- [`Parse_XML`](../../../symbols/1d.md#sym-1d3981c603f594cfd02b10074945664d96112b1a): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L32)
- [`_T`](../../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L24), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L25)

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L27) `BOOL Parse_XML( STRFLAG & pData, const char* lpszFilename );`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h#L29) `BOOL Parse( STRFLAG & pData, const char* lpszFilename )`
