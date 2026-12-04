# RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h

Source: [RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h)

- Encoding: `utf-8-sig`; lines: 77
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L7) `string` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L2-L3) **preproc_def** `#define GLMAPAXISINFO_H_`
- [L10–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L10-L75) **class_specifier** `GLMapAxisInfo`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L13) **field_declaration** `static std::string m_strRootPath;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L16) **field_declaration** `static void SetPath ( const char* szPath );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L19) **field_declaration** `std::string m_strMapTexture;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L21) **field_declaration** `int m_nMapSizeX, m_nMapSizeY;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L22) **field_declaration** `int m_nMapStartX, m_nMapStartY;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L24) **field_declaration** `D3DXVECTOR2 m_vecTextureSize;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L25) **field_declaration** `float m_fTextureMapPos[4];`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L28) **field_declaration** `D3DXVECTOR4 m_vecTexturePos;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L31) **field_declaration** `bool LoadFile ( const char *szFile );`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L34) **field_declaration** `void Convert2MapPos ( float fPosX, float fPosY, int &nMapPosX, int &nMapPosY ) const;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L35) **field_declaration** `void MapPos2MiniPos ( int nMapPosX, int nMapPosY, float &fPosX, float &fPosZ ) const;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L73) **declaration** `GLMapAxisInfo(void);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L74) **declaration** `~GLMapAxisInfo(void);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L1) `#ifndef GLMAPAXISINFO_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L2) `#define GLMAPAXISINFO_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L6) `#endif`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L77) `#endif`

## Function list
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L38) `int GetMapSizeX () const` → [`GetMapSizeX`](../../../symbols/f7.md#sym-f768cae7da1b7bbe255e0baae8d9643616fc7f6c)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L39) `int GetMapSizeY () const` → [`GetMapSizeY`](../../../symbols/32.md#sym-329228da046ffe406e50c0c6f5879c0abc4da786)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L41) `int GetMapStartX () const` → [`GetMapStartX`](../../../symbols/36.md#sym-36d513711ea4aecb768316ae768e82af6b1aefb5)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L42) `int GetMapStartY () const` → [`GetMapStartY`](../../../symbols/db.md#sym-db29639933a6f261652b452f236dd72ebbdab3e8)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L44) `const char* GetMinMapTex () const` → [`GetMinMapTex`](../../../symbols/64.md#sym-649583123dcffdf87a0aea79967ce1f973280855)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L45) `D3DXVECTOR2 GetMiniMapTexSize () const` → [`GetMiniMapTexSize`](../../../symbols/b8.md#sym-b864ea73651636c3231724ce64703592061b4167)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L46) `D3DXVECTOR4 GetMiniMapTexPos () const` → [`GetMiniMapTexPos`](../../../symbols/31.md#sym-317d6b427947212907d59795ea66814379ada858)
- [L49–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L49-L52) `GLMapAxisInfo ( GLMapAxisInfo &sVALUE )` → [`GLMapAxisInfo`](../../../symbols/7a.md#sym-7a0b8bde3b756f1c9b563e8aebd7e94d101a56f7)
- [L54–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L54-L70) `GLMapAxisInfo& operator= ( GLMapAxisInfo &sVALUE )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)

### GetMapSizeX — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L38)

`int GetMapSizeX () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L38) **return_statement** `return m_nMapSizeX;`

### GetMapSizeY — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L39)

`int GetMapSizeY () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L39) **return_statement** `return m_nMapSizeY;`

### GetMapStartX — [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L41)

`int GetMapStartX () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L41) **return_statement** `return m_nMapStartX;`

### GetMapStartY — [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L42)

`int GetMapStartY () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L42) **return_statement** `return m_nMapStartY;`

### GetMinMapTex — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L44)

`const char* GetMinMapTex () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L44) **call_expression** `m_strMapTexture.c_str()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L44) **return_statement** `return m_strMapTexture.c_str();`

### GetMiniMapTexSize — [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L45)

`D3DXVECTOR2 GetMiniMapTexSize () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L45) **return_statement** `return m_vecTextureSize;`

### GetMiniMapTexPos — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L46)

`D3DXVECTOR4 GetMiniMapTexPos () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L46) **return_statement** `return m_vecTexturePos;`

### GLMapAxisInfo — [L49–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L49-L52)

`GLMapAxisInfo ( GLMapAxisInfo &sVALUE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L51) **binary_expression** `0&&"<string>"`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L51) **call_expression** `GASSERT(0&&"<string>")`

### operator= — [L54–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L54-L70)

`GLMapAxisInfo& operator= ( GLMapAxisInfo &sVALUE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L57) **assignment_expression** `m_strMapTexture = sVALUE.m_strMapTexture`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L58) **assignment_expression** `m_nMapSizeX = sVALUE.m_nMapSizeX`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L59) **assignment_expression** `m_nMapSizeY = sVALUE.m_nMapSizeY`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L60) **assignment_expression** `m_nMapStartX = sVALUE.m_nMapStartX`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L61) **assignment_expression** `m_nMapStartY = sVALUE.m_nMapStartY`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L62) **assignment_expression** `m_vecTexturePos = sVALUE.m_vecTexturePos`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L63) **assignment_expression** `m_vecTextureSize = sVALUE.m_vecTextureSize`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L64) **assignment_expression** `m_fTextureMapPos[0] = sVALUE.m_fTextureMapPos[0]`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L65) **assignment_expression** `m_fTextureMapPos[1] = sVALUE.m_fTextureMapPos[1]`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L66) **assignment_expression** `m_fTextureMapPos[2] = sVALUE.m_fTextureMapPos[2]`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L67) **assignment_expression** `m_fTextureMapPos[3] = sVALUE.m_fTextureMapPos[3]`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L69) **return_statement** `return *this;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`GASSERT`](../../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L51)
- [`c_str`](../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L44)

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L16) `static void SetPath ( const char* szPath );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapAxisInfo.h#L31) `bool LoadFile ( const char *szFile );`
