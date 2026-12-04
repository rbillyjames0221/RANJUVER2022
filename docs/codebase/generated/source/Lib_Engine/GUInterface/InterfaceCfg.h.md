# RanSource/Lib_Engine/GUInterface/InterfaceCfg.h

Source: [RanSource/Lib_Engine/GUInterface/InterfaceCfg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h)

- Encoding: `utf-8-sig`; lines: 69
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L4) `uicontrol.h` — relative-casefold: [RanSource/Lib_Engine/GUInterface/UIControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L6-L7) **preproc_def** `#define STRING_NUM_128 128`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L8) **type_definition** `typedef std::map<TSTRING, INTERFACE_CFG*> MAP_UI_CFG;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L9) **type_definition** `typedef std::map<TSTRING, INTERFACE_CFG*>::iterator ITER_MAP_UI_CFG;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L10) **type_definition** `typedef std::map<TSTRING, INTERFACE_CFG*>::const_iterator CITER_MAP_UI_CFG;`
- [L12–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L12-L69) **class_specifier** `CInterfaceCfg`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L15) **field_declaration** `CMapStringToString m_TextMap;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L16) **field_declaration** `TCHAR m_szPath[MAX_PATH];`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L18) **field_declaration** `UIRECT m_rcControlPos;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L19) **field_declaration** `UIRECT m_rcTexturePos;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L20) **field_declaration** `UIRECT m_rcFlipTexturePos;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L21) **field_declaration** `UIRECT m_rcExPos;`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L23) **field_declaration** `TCHAR m_szTextureName[ STRING_NUM_128 ];`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L24) **field_declaration** `TCHAR m_szFlipTextureName[ STRING_NUM_128 ];`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L26) **field_declaration** `MAP_UI_CFG m_mapUICfg;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L29) **declaration** `CInterfaceCfg(void);`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L32) **declaration** `virtual ~CInterfaceCfg(void);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L35) **field_declaration** `BOOL ArrangeInfo( const TCHAR *keyvalue, INTERFACE_CFG & uiCfg );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L36) **field_declaration** `BOOL ArrangeInfo( const TCHAR *keyvalue );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L37) **field_declaration** `BOOL ArrangeFlipInfo(/*const*/ TCHAR *keyvalue);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L38) **field_declaration** `BOOL ArrangeExInfo(/*const*/ TCHAR *keyvalue);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L40) **field_declaration** `BOOL LoadText( const TCHAR * filename, BOOL bDECODE=FALSE );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L41) **field_declaration** `CString GetText( const TCHAR *keyvalue );`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L42) **field_declaration** `CString GetText( CString keyvalue );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L43) **field_declaration** `BOOL GetText( const TCHAR *keyvalue, CString &Text );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L44) **field_declaration** `BOOL GetText( CString keyvalue, CString &Text );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L49) **field_declaration** `TCHAR* GetTextureName(TCHAR *keyvalue);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L52) **field_declaration** `TCHAR* GetFlipTextureName(TCHAR *keyvalue);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L56) **field_declaration** `TCHAR* GetTextureName();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L59) **field_declaration** `TCHAR* GetFlipTextureName();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L62) **field_declaration** `void Reset();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L68) **field_declaration** `static CInterfaceCfg& GetInstance();`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L6) `#define STRING_NUM_128 128`

## Function list
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L54) `UIRECT GetPosition()` → [`GetPosition`](../../../symbols/2e.md#sym-2e5b7ed23375f6dd2f716f60dcb89e1ef6ef9214)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L55) `UIRECT GetTexturePosition()` → [`GetTexturePosition`](../../../symbols/5e.md#sym-5e5573c08e0b5360a87407977004b0248e3063d4)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L58) `UIRECT GetFlipTexturePosition()` → [`GetFlipTexturePosition`](../../../symbols/aa.md#sym-aaf6f2053415c02f43c0f975a6041fe86624df02)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L61) `UIRECT GetExPosition()` → [`GetExPosition`](../../../symbols/13.md#sym-13ad67bda8c14e4a359cb8b2935baf7bdb20b997)
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L64) `TCHAR* GetPath ()` → [`GetPath`](../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L65) `void SetPath( TCHAR* szPath )` → [`SetPath`](../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)

### GetPosition — [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L54)

`UIRECT GetPosition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L54) **return_statement** `return m_rcControlPos;`

### GetTexturePosition — [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L55)

`UIRECT GetTexturePosition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L55) **return_statement** `return m_rcTexturePos;`

### GetFlipTexturePosition — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L58)

`UIRECT GetFlipTexturePosition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L58) **return_statement** `return m_rcFlipTexturePos;`

### GetExPosition — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L61)

`UIRECT GetExPosition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L61) **return_statement** `return m_rcExPos;`

### GetPath — [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L64)

`TCHAR* GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L64) **return_statement** `return m_szPath;`

### SetPath — [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L65)

`void SetPath( TCHAR* szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L65) **call_expression** `StringCchCopy( m_szPath, MAX_PATH, szPath )`

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L65)

## Lexical fallback (review macro or parser coverage)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L8) `typedef std::map<TSTRING, INTERFACE_CFG*> MAP_UI_CFG;`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L9) `typedef std::map<TSTRING, INTERFACE_CFG*>::iterator ITER_MAP_UI_CFG;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L10) `typedef std::map<TSTRING, INTERFACE_CFG*>::const_iterator CITER_MAP_UI_CFG;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L35) `BOOL ArrangeInfo( const TCHAR *keyvalue, INTERFACE_CFG & uiCfg );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L36) `BOOL ArrangeInfo( const TCHAR *keyvalue );`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L37) `BOOL ArrangeFlipInfo( TCHAR *keyvalue);`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L38) `BOOL ArrangeExInfo( TCHAR *keyvalue);`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L40) `BOOL LoadText( const TCHAR * filename, BOOL bDECODE=FALSE );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L41) `CString GetText( const TCHAR *keyvalue );`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L43) `BOOL GetText( const TCHAR *keyvalue, CString &Text );`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L49) `TCHAR* GetTextureName(TCHAR *keyvalue);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L52) `TCHAR* GetFlipTextureName(TCHAR *keyvalue);`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L56) `TCHAR* GetTextureName();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h#L59) `TCHAR* GetFlipTextureName();`
