# RanSource/Lib_Engine/TextTexture/TextUtil.h

Source: [RanSource/Lib_Engine/TextTexture/TextUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h)

- Encoding: `utf-8-sig`; lines: 79
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L2) `list` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L4) `map` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L6) **class_specifier** `CD3DFontX`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L7) **class_specifier** `CTextGroup`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L8) **class_specifier** `CTextTexture`
- [L15–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L15-L79) **class_specifier** `CTextUtil`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L18) **type_definition** `typedef std::list< CTextGroup* > GROUP_LIST;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L20) **type_definition** `typedef std::multimap< INT, CTextTexture* > TEXTURE_MAP;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L21) **type_definition** `typedef TEXTURE_MAP::iterator TEXTURE_ITOR;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L22) **type_definition** `typedef std::pair< TEXTURE_ITOR, TEXTURE_ITOR > TEXTURE_RANGE;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L25) **field_declaration** `static BOOL m_bUsage;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L26) **field_declaration** `static BOOL m_bUsageRenderQueue;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L27) **field_declaration** `static BOOL m_bBlurFilter;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L28) **field_declaration** `static INT m_iSpaceSize;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L29) **field_declaration** `static INT m_iSpaceSizeHalf;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L32) **field_declaration** `static CTextUtil* m_cpTextUtil;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L34) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L35) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pSavedSB;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L36) **field_declaration** `LPDIRECT3DSTATEBLOCK9 m_pTextureSB;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L38) **field_declaration** `INT m_iTextureSizeSmall;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L39) **field_declaration** `INT m_iTextureSizeBig;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L41) **field_declaration** `DWORD m_dwLastTick;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L43) **field_declaration** `GROUP_LIST m_listGroup;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L44) **field_declaration** `TEXTURE_MAP m_mmapTexture;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L47) **declaration** `CTextUtil();`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L48) **declaration** `virtual ~CTextUtil();`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L50) **field_declaration** `VOID OneTimeSceneInit();`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L51) **field_declaration** `VOID InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice, SIZE* sizeTexture );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L52) **field_declaration** `VOID RestoreDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L53) **field_declaration** `VOID FrameMove();`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L54) **field_declaration** `VOID Render( BOOL bPrev );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L55) **field_declaration** `VOID InvalidateDeviceObjects();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L56) **field_declaration** `VOID DeleteDeviceObjects();`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L58) **field_declaration** `VOID ClearData();`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L60) **field_declaration** `VOID PushText( const TCHAR* strText, CD3DFontX* pFont );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L61) **field_declaration** `BOOL DrawText( const TCHAR* strText, CD3DFontX* pFont, D3DCOLOR dwColor, FLOAT fX, FLOAT fY );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L63) **field_declaration** `CTextGroup* CreateTextGroup( CD3DFontX* pFont );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L64) **field_declaration** `CTextGroup* GetTextGroup( CD3DFontX* pFont );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L66) **field_declaration** `CTextTexture* CreateTextTexture( INT iHeight );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L68) **field_declaration** `BOOL IsTextureBig( INT iFontSize );`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L69) **field_declaration** `INT GetTextureSize( INT iFontSize );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L70) **field_declaration** `VOID SaveTextureToFile( TCHAR* pszPath );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L77) **field_declaration** `static CTextUtil* Get();`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L78) **field_declaration** `static VOID CleanUp();`

## Function list
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L73) `LPDIRECT3DDEVICEQ GetDevice()` → [`GetDevice`](../../../symbols/cc.md#sym-cc9500c0735f2f829a26d6b5b9e05ef798c5328e)
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L74) `DWORD GetLastTick()` → [`GetLastTick`](../../../symbols/45.md#sym-45b1b7e849a0e55b1d707997d744fbc628092dc2)

### GetDevice — [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L73)

`LPDIRECT3DDEVICEQ GetDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L73) **return_statement** `return m_pd3dDevice;`

### GetLastTick — [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L74)

`DWORD GetLastTick()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L74) **return_statement** `return m_dwLastTick;`

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L18) `typedef std::list< CTextGroup* > GROUP_LIST;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L20) `typedef std::multimap< INT, CTextTexture* > TEXTURE_MAP;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L32) `static CTextUtil* m_cpTextUtil;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L51) `VOID InitDeviceObjects( LPDIRECT3DDEVICEQ pd3dDevice, SIZE* sizeTexture );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L60) `VOID PushText( const TCHAR* strText, CD3DFontX* pFont );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L61) `BOOL DrawText( const TCHAR* strText, CD3DFontX* pFont, D3DCOLOR dwColor, FLOAT fX, FLOAT fY );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L63) `CTextGroup* CreateTextGroup( CD3DFontX* pFont );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L64) `CTextGroup* GetTextGroup( CD3DFontX* pFont );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L66) `CTextTexture* CreateTextTexture( INT iHeight );`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L70) `VOID SaveTextureToFile( TCHAR* pszPath );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h#L77) `static CTextUtil* Get();`
