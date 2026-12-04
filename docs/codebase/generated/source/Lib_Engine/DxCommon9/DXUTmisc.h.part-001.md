# RanSource/Lib_Engine/DxCommon9/DXUTmisc.h — part 1

[Back to file index](DXUTmisc.h.md)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L10-L11) **preproc_def** `#define DXUT_MISC_H`
- [L17–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L17-L55) **class_specifier** `CGrowableArray`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L29) **field_declaration** `HRESULT SetSize( int nNewMaxSize );`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L30) **field_declaration** `HRESULT Add( const TYPE& value );`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L31) **field_declaration** `HRESULT Insert( int nIndex, const TYPE& value );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L32) **field_declaration** `HRESULT SetAt( int nIndex, const TYPE& value );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L40) **field_declaration** `int IndexOf( const TYPE& value, int nIndex, int nNumElements );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L44) **field_declaration** `int LastIndexOf( const TYPE& value, int nIndex, int nNumElements );`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L46) **field_declaration** `HRESULT Remove( int nIndex );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L50) **field_declaration** `TYPE* m_pData;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L51) **field_declaration** `int m_nSize;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L52) **field_declaration** `int m_nMaxSize;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L54) **field_declaration** `HRESULT SetSizeInternal( int nNewMaxSize );`
- [L62–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L62-L84) **class_specifier** `CDXUTTimer`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L65) **declaration** `CDXUTTimer();`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L67) **field_declaration** `void Reset();`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L68) **field_declaration** `void Start();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L69) **field_declaration** `void Stop();`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L70) **field_declaration** `void Advance();`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L71) **field_declaration** `double GetAbsoluteTime();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L72) **field_declaration** `double GetTime();`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L73) **field_declaration** `double GetElapsedTime();`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L74) **field_declaration** `bool IsStopped();`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L77) **field_declaration** `bool m_bUsingQPF;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L78) **field_declaration** `bool m_bTimerStopped;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L79) **field_declaration** `LONGLONG m_llQPFTicksPerSec;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L81) **field_declaration** `LONGLONG m_llStopTime;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L82) **field_declaration** `LONGLONG m_llLastElapsedTime;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L83) **field_declaration** `LONGLONG m_llBaseTime;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L86) **declaration** `CDXUTTimer* DXUTGetGlobalTimer();`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L94) **enum_specifier** `DXUTCACHE_SOURCELOCATION`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L94) **enumerator** `DXUTCACHE_LOCATION_FILE`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L94) **enumerator** `DXUTCACHE_LOCATION_RESOURCE`
- [L96–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L96-L110) **struct_specifier** `DXUTCache_Texture`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L98) **field_declaration** `DXUTCACHE_SOURCELOCATION Location;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L99) **field_declaration** `WCHAR wszSource[MAX_PATH];`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L100) **field_declaration** `HMODULE hSrcModule;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L101) **field_declaration** `UINT Width;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L102) **field_declaration** `UINT Height;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L103) **field_declaration** `UINT Depth;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L104) **field_declaration** `UINT MipLevels;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L105) **field_declaration** `DWORD Usage;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L106) **field_declaration** `D3DFORMAT Format;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L107) **field_declaration** `D3DPOOL Pool;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L108) **field_declaration** `D3DRESOURCETYPE Type;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L109) **field_declaration** `IDirect3DBaseTexture9 *pTexture;`
- [L112–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L112-L115) **struct_specifier** `DXUTCache_Font`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L114) **field_declaration** `ID3DXFont *pFont;`
- [L117–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L117-L124) **struct_specifier** `DXUTCache_Effect`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L119) **field_declaration** `DXUTCACHE_SOURCELOCATION Location;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L120) **field_declaration** `WCHAR wszSource[MAX_PATH];`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L121) **field_declaration** `HMODULE hSrcModule;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L122) **field_declaration** `DWORD dwFlags;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L123) **field_declaration** `ID3DXEffect *pEffect;`
- [L127–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L127-L166) **class_specifier** `CDXUTResourceCache`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L130) **declaration** `~CDXUTResourceCache();`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L132) **field_declaration** `HRESULT CreateTextureFromFile( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, LPDIRECT3DTEXTUREQ *ppTexture );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L133) **field_declaration** `HRESULT CreateTextureFromFileEx( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, UINT Width, UINT Height, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DTEXTUREQ *ppTexture );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L134) **field_declaration** `HRESULT CreateTextureFromResource( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, LPDIRECT3DTEXTUREQ *ppTexture );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L135) **field_declaration** `HRESULT CreateTextureFromResourceEx( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, UINT Width, UINT Height, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DTEXTUREQ *ppTexture );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L136) **field_declaration** `HRESULT CreateCubeTextureFromFile( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, LPDIRECT3DCUBETEXTURE9 *ppCubeTexture );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L137) **field_declaration** `HRESULT CreateCubeTextureFromFileEx( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, UINT Size, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DCUBETEXTURE9 *ppCubeTexture );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L138) **field_declaration** `HRESULT CreateCubeTextureFromResource( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, LPDIRECT3DCUBETEXTURE9 *ppCubeTexture );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L139) **field_declaration** `HRESULT CreateCubeTextureFromResourceEx( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, UINT Size, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DCUBETEXTURE9 *ppCubeTexture );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L140) **field_declaration** `HRESULT CreateVolumeTextureFromFile( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, LPDIRECT3DVOLUMETEXTURE9 *ppVolumeTexture );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L141) **field_declaration** `HRESULT CreateVolumeTextureFromFileEx( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, UINT Width, UINT Height, UINT Depth, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DVOLUMETEXTURE9 *ppTexture );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L142) **field_declaration** `HRESULT CreateVolumeTextureFromResource( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, LPDIRECT3DVOLUMETEXTURE9 *ppVolumeTexture );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L143) **field_declaration** `HRESULT CreateVolumeTextureFromResourceEx( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, UINT Width, UINT Height, UINT Depth, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DVOLUMETEXTURE9 *ppVolumeTexture );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L144) **field_declaration** `HRESULT CreateFont( LPDIRECT3DDEVICEQ pDevice, UINT Height, UINT Width, UINT Weight, UINT MipLevels, BOOL Italic, DWORD CharSet, DWORD OutputPrecision, DWORD Quality, DWORD PitchAndFamily, LPCWSTR pFacename, LPD3DXFONT *ppFont );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L145) **field_declaration** `HRESULT CreateFontIndirect( LPDIRECT3DDEVICEQ pDevice, CONST D3DXFONT_DESCW *pDesc, LPD3DXFONT *ppFont );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L146) **field_declaration** `HRESULT CreateEffectFromFile( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, const D3DXMACRO *pDefines, LPD3DXINCLUDE pInclude, DWORD Flags, LPD3DXEFFECTPOOL pPool, LPD3DXEFFECT *ppEffect, LPD3DXBUFFER *ppCompilationErrors );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L147) **field_declaration** `HRESULT CreateEffectFromResource( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, const D3DXMACRO *pDefines, LPD3DXINCLUDE pInclude, DWORD Flags, LPD3DXEFFECTPOOL pPool, LPD3DXEFFECT *ppEffect, LPD3DXBUFFER *ppCompilationErrors );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L150) **field_declaration** `HRESULT OnCreateDevice( IDirect3DDevice9 *pd3dDevice );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L151) **field_declaration** `HRESULT OnResetDevice( IDirect3DDevice9 *pd3dDevice );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L152) **field_declaration** `HRESULT OnLostDevice();`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L153) **field_declaration** `HRESULT OnDestroyDevice();`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L156) **declaration** `CDXUTResourceCache& DXUTGetGlobalResourceCache();`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L157) **declaration** `HRESULT DXUTInitialize3DEnvironment();`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L158) **declaration** `HRESULT DXUTReset3DEnvironment();`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L159) **declaration** `void DXUTCleanup3DEnvironment( bool bReleaseSettings );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L163) **field_declaration** `CGrowableArray< DXUTCache_Texture > m_TextureCache;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L164) **field_declaration** `CGrowableArray< DXUTCache_Effect > m_EffectCache;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L165) **field_declaration** `CGrowableArray< DXUTCache_Font > m_FontCache;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L168) **declaration** `CDXUTResourceCache& DXUTGetGlobalResourceCache();`
- [L172–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L172-L223) **class_specifier** `CD3DArcBall`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L175) **declaration** `CD3DArcBall();`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L178) **field_declaration** `void Reset();`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L184) **field_declaration** `void OnBegin( int nX, int nY );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L185) **field_declaration** `void OnMove( int nX, int nY );`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L186) **field_declaration** `void OnEnd();`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L189) **field_declaration** `LRESULT HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L199) **field_declaration** `static D3DXQUATERNION QuatFromBallPoints( const D3DXVECTOR3 &vFrom, const D3DXVECTOR3 &vTo );`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L203) **field_declaration** `D3DXMATRIXA16 m_mRotation;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L204) **field_declaration** `D3DXMATRIXA16 m_mTranslation;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L205) **field_declaration** `D3DXMATRIXA16 m_mTranslationDelta;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L207) **field_declaration** `POINT m_Offset;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L208) **field_declaration** `INT m_nWidth;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L209) **field_declaration** `INT m_nHeight;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L210) **field_declaration** `D3DXVECTOR2 m_vCenter;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L211) **field_declaration** `FLOAT m_fRadius;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L212) **field_declaration** `FLOAT m_fRadiusTranslation;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L214) **field_declaration** `D3DXQUATERNION m_qDown;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L215) **field_declaration** `D3DXQUATERNION m_qNow;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L216) **field_declaration** `bool m_bDrag;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L218) **field_declaration** `POINT m_ptLastMouse;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L219) **field_declaration** `D3DXVECTOR3 m_vDownPt;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L220) **field_declaration** `D3DXVECTOR3 m_vCurrentPt;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L222) **field_declaration** `D3DXVECTOR3 ScreenToVector( float fScreenPtX, float fScreenPtY );`
- [L229–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L229-L241) **enum_specifier** `D3DUtil_CameraKeys`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L231) **enumerator** `CAM_STRAFE_LEFT = 0`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L232) **enumerator** `CAM_STRAFE_RIGHT`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L233) **enumerator** `CAM_MOVE_FORWARD`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L234) **enumerator** `CAM_MOVE_BACKWARD`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L235) **enumerator** `CAM_MOVE_UP`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L236) **enumerator** `CAM_MOVE_DOWN`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L237) **enumerator** `CAM_RESET`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L238) **enumerator** `CAM_CONTROLDOWN`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L239) **enumerator** `CAM_MAX_KEYS`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L240) **enumerator** `CAM_UNKNOWN = 0xFF`
- [L243–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L243-L244) **preproc_def** `#define KEY_WAS_DOWN_MASK 0x80`
- [L244–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L244-L245) **preproc_def** `#define KEY_IS_DOWN_MASK 0x01`
- [L246–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L246-L247) **preproc_def** `#define MOUSE_LEFT_BUTTON 0x01`
- [L247–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L247-L248) **preproc_def** `#define MOUSE_MIDDLE_BUTTON 0x02`
- [L248–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L248-L249) **preproc_def** `#define MOUSE_RIGHT_BUTTON 0x04`
- [L249–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L249-L250) **preproc_def** `#define MOUSE_WHEEL 0x08`
- [L257–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L257-L348) **class_specifier** `CBaseCamera`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L260) **declaration** `CBaseCamera();`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L263) **field_declaration** `virtual LRESULT HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L264) **field_declaration** `virtual void FrameMove( FLOAT fElapsedTime ) = 0;`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L267) **field_declaration** `virtual void Reset();`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L268) **field_declaration** `virtual void SetViewParams( D3DXVECTOR3* pvEyePt, D3DXVECTOR3* pvLookatPt );`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L269) **field_declaration** `virtual void SetProjParams( FLOAT fFOV, FLOAT fAspect, FLOAT fNearPlane, FLOAT fFarPlane );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L295) **field_declaration** `virtual D3DUtil_CameraKeys MapKey( UINT nKey );`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L299) **field_declaration** `void ConstrainToBoundary( D3DXVECTOR3* pV );`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L300) **field_declaration** `void UpdateMouseDelta( float fElapsedTime );`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L301) **field_declaration** `void UpdateVelocity( float fElapsedTime );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L303) **field_declaration** `D3DXMATRIX m_mView;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L304) **field_declaration** `D3DXMATRIX m_mProj;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L306) **field_declaration** `BYTE m_aKeys[CAM_MAX_KEYS];`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L307) **field_declaration** `POINT m_ptLastMousePosition;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L308) **field_declaration** `bool m_bMouseLButtonDown;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L309) **field_declaration** `bool m_bMouseMButtonDown;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L310) **field_declaration** `bool m_bMouseRButtonDown;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L311) **field_declaration** `int m_nCurrentButtonMask;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L312) **field_declaration** `int m_nMouseWheelDelta;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L313) **field_declaration** `D3DXVECTOR2 m_vMouseDelta;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L314) **field_declaration** `float m_fFramesToSmoothMouseData;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L316) **field_declaration** `D3DXVECTOR3 m_vDefaultEye;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L317) **field_declaration** `D3DXVECTOR3 m_vDefaultLookAt;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L318) **field_declaration** `D3DXVECTOR3 m_vEye;`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L319) **field_declaration** `D3DXVECTOR3 m_vLookAt;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L320) **field_declaration** `float m_fCameraYawAngle;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L321) **field_declaration** `float m_fCameraPitchAngle;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L323) **field_declaration** `RECT m_rcDrag;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L324) **field_declaration** `D3DXVECTOR3 m_vVelocity;`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L325) **field_declaration** `bool m_bMovementDrag;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L326) **field_declaration** `D3DXVECTOR3 m_vVelocityDrag;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L327) **field_declaration** `FLOAT m_fDragTimer;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L328) **field_declaration** `FLOAT m_fTotalDragTimeToZero;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L329) **field_declaration** `D3DXVECTOR2 m_vRotVelocity;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L331) **field_declaration** `float m_fFOV;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L332) **field_declaration** `float m_fAspect;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L333) **field_declaration** `float m_fNearPlane;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L334) **field_declaration** `float m_fFarPlane;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L336) **field_declaration** `float m_fRotationScaler;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L337) **field_declaration** `float m_fMoveScaler;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L339) **field_declaration** `bool m_bInvertPitch;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L340) **field_declaration** `bool m_bEnablePositionMovement;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L341) **field_declaration** `bool m_bEnableYAxisMovement;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L343) **field_declaration** `bool m_bClipToBoundary;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L344) **field_declaration** `D3DXVECTOR3 m_vMinBoundary;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L345) **field_declaration** `D3DXVECTOR3 m_vMaxBoundary;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L347) **field_declaration** `bool m_bResetCursorAfterMove;`
- [L357–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L357-L380) **class_specifier** `CFirstPersonCamera`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L360) **declaration** `CFirstPersonCamera();`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L363) **field_declaration** `virtual void FrameMove( FLOAT fElapsedTime );`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L366) **field_declaration** `void SetRotateButtons( bool bLeft, bool bMiddle, bool bRight );`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L377) **field_declaration** `D3DXMATRIX m_mCameraWorld;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L379) **field_declaration** `int m_nActiveButtonMask;`
- [L386–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L386-L435) **class_specifier** `CModelViewerCamera`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L389) **declaration** `CModelViewerCamera();`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L392) **field_declaration** `virtual LRESULT HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L393) **field_declaration** `virtual void FrameMove( FLOAT fElapsedTime );`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L397) **field_declaration** `virtual void SetDragRect( RECT &rc );`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L398) **field_declaration** `void Reset();`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L399) **field_declaration** `void SetViewParams( D3DXVECTOR3* pvEyePt, D3DXVECTOR3* pvLookatPt );`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L414) **field_declaration** `CD3DArcBall m_WorldArcBall;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L415) **field_declaration** `CD3DArcBall m_ViewArcBall;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L416) **field_declaration** `D3DXVECTOR3 m_vModelCenter;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L417) **field_declaration** `D3DXMATRIX m_mModelLastRot;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L418) **field_declaration** `D3DXMATRIX m_mModelRot;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L419) **field_declaration** `D3DXMATRIX m_mWorld;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L421) **field_declaration** `int m_nRotateModelButtonMask;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L422) **field_declaration** `int m_nZoomButtonMask;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L423) **field_declaration** `int m_nRotateCameraButtonMask;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L425) **field_declaration** `bool m_bAttachCameraToModel;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L426) **field_declaration** `bool m_bLimitPitch;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L427) **field_declaration** `float m_fRadius;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L428) **field_declaration** `float m_fDefaultRadius;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L429) **field_declaration** `float m_fMinRadius;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L430) **field_declaration** `float m_fMaxRadius;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L431) **field_declaration** `bool m_bDragSinceLastUpdate;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L433) **field_declaration** `D3DXMATRIX m_mCameraRotLast;`
- [L441–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L441-L462) **class_specifier** `CDXUTTextHelper`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L444) **declaration** `CDXUTTextHelper( ID3DXFont* pFont, ID3DXSprite* pSprite, int nLineHeight );`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L449) **field_declaration** `void Begin();`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L450) **field_declaration** `HRESULT DrawFormattedTextLine( const WCHAR* strMsg, ... );`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L451) **field_declaration** `HRESULT DrawTextLine( const WCHAR* strMsg );`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L452) **field_declaration** `HRESULT DrawFormattedTextLine( RECT &rc, DWORD dwFlags, const WCHAR* strMsg, ... );`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L453) **field_declaration** `HRESULT DrawTextLine( RECT &rc, DWORD dwFlags, const WCHAR* strMsg );`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L454) **field_declaration** `void End();`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L457) **field_declaration** `ID3DXFont* m_pFont;`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L458) **field_declaration** `ID3DXSprite* m_pSprite;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L459) **field_declaration** `D3DXCOLOR m_clr;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L460) **field_declaration** `POINT m_pt;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L461) **field_declaration** `int m_nLineHeight;`
- [L468–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L468-L500) **class_specifier** `CDXUTLineManager`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L471) **declaration** `CDXUTLineManager();`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L472) **declaration** `~CDXUTLineManager();`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L474) **field_declaration** `HRESULT OnCreatedDevice( IDirect3DDevice9* pd3dDevice );`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L475) **field_declaration** `HRESULT OnResetDevice();`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L476) **field_declaration** `HRESULT OnRender();`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L477) **field_declaration** `HRESULT OnLostDevice();`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L478) **field_declaration** `HRESULT OnDeletedDevice();`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L480) **field_declaration** `HRESULT AddLine( int* pnLineID, D3DXVECTOR2* pVertexList, DWORD dwVertexListCount, D3DCOLOR Color, float fWidth, float fScaleRatio, bool bAntiAlias );`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L481) **field_declaration** `HRESULT AddRect( int* pnLineID, RECT rc, D3DCOLOR Color, float fWidth, float fScaleRatio, bool bAntiAlias );`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L482) **field_declaration** `HRESULT RemoveLine( int nLineID );`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L483) **field_declaration** `HRESULT RemoveAllLines();`
- [L486–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L486-L495) **struct_specifier** `LINE_NODE`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L488) **field_declaration** `int nLineID;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L489) **field_declaration** `D3DCOLOR Color;`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L490) **field_declaration** `float fWidth;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L491) **field_declaration** `bool bAntiAlias;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L492) **field_declaration** `float fScaleRatio;`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L493) **field_declaration** `D3DXVECTOR2* pVertexList;`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L494) **field_declaration** `DWORD dwVertexListCount;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L497) **field_declaration** `CGrowableArray<LINE_NODE*> m_LinesList;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L498) **field_declaration** `IDirect3DDevice9* m_pd3dDevice;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L499) **field_declaration** `ID3DXLine* m_pD3DXLine;`
- [L507–543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L507-L543) **class_specifier** `CDXUTDirectionWidget`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L510) **declaration** `CDXUTDirectionWidget();`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L512) **field_declaration** `static HRESULT StaticOnCreateDevice( IDirect3DDevice9* pd3dDevice );`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L513) **field_declaration** `HRESULT OnResetDevice( const D3DSURFACE_DESC* pBackBufferSurfaceDesc );`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L514) **field_declaration** `HRESULT OnRender( D3DXCOLOR color, const D3DXMATRIX* pmView, const D3DXMATRIX* pmProj, const D3DXVECTOR3* pEyePt );`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L515) **field_declaration** `LRESULT HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L516) **field_declaration** `static void StaticOnLostDevice();`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L517) **field_declaration** `static void StaticOnDestroyDevice();`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L529) **field_declaration** `HRESULT UpdateLightDir();`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L531) **field_declaration** `D3DXMATRIXA16 m_mRot;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L532) **field_declaration** `D3DXMATRIXA16 m_mRotSnapshot;`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L533) **field_declaration** `static IDirect3DDevice9* s_pd3dDevice;`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L534) **field_declaration** `static ID3DXEffect* s_pEffect;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L535) **field_declaration** `static ID3DXMesh* s_pMesh;`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L537) **field_declaration** `float m_fRadius;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L538) **field_declaration** `int m_nRotateMask;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L539) **field_declaration** `CD3DArcBall m_ArcBall;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L540) **field_declaration** `D3DXVECTOR3 m_vDefaultDir;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L541) **field_declaration** `D3DXVECTOR3 m_vCurrentDir;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L542) **field_declaration** `D3DXMATRIX m_mView;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L549) **declaration** `void DXUTDisplaySwitchingToREFWarning();`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L554) **declaration** `HRESULT DXUTFindDXSDKMediaFileCch( WCHAR* strDestPath, int cchDest, LPCWSTR strFilename );`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L555) **declaration** `HRESULT DXUTSetMediaSearchPath( LPCWSTR strPath );`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L556) **declaration** `LPCWSTR DXUTGetMediaSearchPath();`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L563) **declaration** `LPCWSTR DXUTD3DFormatToString( D3DFORMAT format, bool bWithPrefix );`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L569) **declaration** `D3DXMATRIX DXUTGetCubeMapViewMatrix( DWORD dwFace );`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L576) **declaration** `void DXUTOutputDebugStringW( LPCWSTR strMsg, ... );`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L577) **declaration** `void DXUTOutputDebugStringA( LPCSTR strMsg, ... );`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L578) **declaration** `HRESULT WINAPI DXUTTrace( const CHAR* strFile, DWORD dwLine, HRESULT hr, const WCHAR* strMsg, bool bPopMsgBox );`
- [L581–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L581-L582) **preproc_def** `#define DXUTOutputDebugString DXUTOutputDebugStringW`
- [L583–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L583-L584) **preproc_def** `#define DXUTOutputDebugString DXUTOutputDebugStringA`
- [L589–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L589-L590) **preproc_function_def** `#define DXUT_ERR(str,hr) DXUTTrace( __FILE__, (DWORD)__LINE__, hr, str, false )`
- [L590–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L590-L591) **preproc_function_def** `#define DXUT_ERR_MSGBOX(str,hr) DXUTTrace( __FILE__, (DWORD)__LINE__, hr, str, true )`
- [L591–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L591-L592) **preproc_def** `#define DXUTTRACE DXUTOutputDebugString`
- [L593–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L593-L594) **preproc_function_def** `#define DXUT_ERR(str,hr) (hr)`
- [L594–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L594-L595) **preproc_function_def** `#define DXUT_ERR_MSGBOX(str,hr) (hr)`
- [L595–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L595-L596) **preproc_def** `#define DXUTTRACE (__noop)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L605) **declaration** `int WINAPI DXUT_Dynamic_D3DPERF_BeginEvent( D3DCOLOR col, LPCWSTR wszName );`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L606) **declaration** `int WINAPI DXUT_Dynamic_D3DPERF_EndEvent( void );`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L607) **declaration** `void WINAPI DXUT_Dynamic_D3DPERF_SetMarker( D3DCOLOR col, LPCWSTR wszName );`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L608) **declaration** `void WINAPI DXUT_Dynamic_D3DPERF_SetRegion( D3DCOLOR col, LPCWSTR wszName );`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L609) **declaration** `BOOL WINAPI DXUT_Dynamic_D3DPERF_QueryRepeatFrame( void );`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L610) **declaration** `void WINAPI DXUT_Dynamic_D3DPERF_SetOptions( DWORD dwOptions );`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L611) **declaration** `DWORD WINAPI DXUT_Dynamic_D3DPERF_GetStatus( void );`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L623) **declaration** `const D3DCOLOR DXUT_PERFEVENTCOLOR = D3DCOLOR_XRGB(200,100,100);`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L624) **declaration** `const D3DCOLOR DXUT_PERFEVENTCOLOR2 = D3DCOLOR_XRGB(100,200,100);`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L625) **declaration** `const D3DCOLOR DXUT_PERFEVENTCOLOR3 = D3DCOLOR_XRGB(100,100,200);`
- [L639–640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L639-L640) **preproc_function_def** `#define DXUT_BeginPerfEvent( color, pstrMessage ) DXUT_Dynamic_D3DPERF_BeginEvent( color, pstrMessage )`
- [L640–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L640-L641) **preproc_function_def** `#define DXUT_EndPerfEvent() DXUT_Dynamic_D3DPERF_EndEvent()`
- [L641–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L641-L642) **preproc_function_def** `#define DXUT_SetPerfMarker( color, pstrMessage ) DXUT_Dynamic_D3DPERF_SetMarker( color, pstrMessage )`
- [L644–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L644-L645) **preproc_function_def** `#define DXUT_BeginPerfEvent( color, pstrMessage ) (__noop)`
- [L645–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L645-L646) **preproc_function_def** `#define DXUT_EndPerfEvent() (__noop)`
- [L646–647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L646-L647) **preproc_function_def** `#define DXUT_SetPerfMarker( color, pstrMessage ) (__noop)`
- [L656–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L656-L661) **class_specifier** `CDXUTPerfEventGenerator`
- [L894–895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L894-L895) **declaration** `VOID D3DUtil_InitMaterial( D3DMATERIALQ& mtrl, FLOAT r, FLOAT g, FLOAT b, FLOAT a );`
- [L902–903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L902-L903) **declaration** `VOID D3DUtil_InitLight( D3DLIGHTQ& light, D3DLIGHTTYPE ltType, FLOAT x=0.0f, FLOAT y=0.0f, FLOAT z=0.0f );`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L909) **declaration** `D3DXMATRIX D3DUtil_GetCubeMapViewMatrix( DWORD dwFace );`


## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L9) `#ifndef DXUT_MISC_H`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L10) `#define DXUT_MISC_H`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L243) `#define KEY_WAS_DOWN_MASK 0x80`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L244) `#define KEY_IS_DOWN_MASK 0x01`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L246) `#define MOUSE_LEFT_BUTTON 0x01`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L247) `#define MOUSE_MIDDLE_BUTTON 0x02`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L248) `#define MOUSE_RIGHT_BUTTON 0x04`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L249) `#define MOUSE_WHEEL 0x08`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L580) `#ifdef UNICODE`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L581) `#define DXUTOutputDebugString DXUTOutputDebugStringW`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L582) `#else`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L583) `#define DXUTOutputDebugString DXUTOutputDebugStringA`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L584) `#endif`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L588) `#if defined(DEBUG) \| defined(_DEBUG)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L589) `#define DXUT_ERR(str,hr) DXUTTrace( __FILE__, (DWORD)__LINE__, hr, str, false )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L590) `#define DXUT_ERR_MSGBOX(str,hr) DXUTTrace( __FILE__, (DWORD)__LINE__, hr, str, true )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L591) `#define DXUTTRACE DXUTOutputDebugString`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L592) `#else`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L593) `#define DXUT_ERR(str,hr) (hr)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L594) `#define DXUT_ERR_MSGBOX(str,hr) (hr)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L595) `#define DXUTTRACE (__noop)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L596) `#endif`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L637) `#ifdef PROFILE`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L639) `#define DXUT_BeginPerfEvent( color, pstrMessage ) DXUT_Dynamic_D3DPERF_BeginEvent( color, pstrMessage )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L640) `#define DXUT_EndPerfEvent() DXUT_Dynamic_D3DPERF_EndEvent()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L641) `#define DXUT_SetPerfMarker( color, pstrMessage ) DXUT_Dynamic_D3DPERF_SetMarker( color, pstrMessage )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L642) `#else`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L644) `#define DXUT_BeginPerfEvent( color, pstrMessage ) (__noop)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L645) `#define DXUT_EndPerfEvent() (__noop)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L646) `#define DXUT_SetPerfMarker( color, pstrMessage ) (__noop)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L647) `#endif`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L911) `#endif`


## Function list
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L20) `CGrowableArray()` → [`CGrowableArray`](../../../symbols/bd.md#sym-bdfcce9d710194fe403f1c9ccf49d5d62b8b3ff6)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21) `CGrowableArray( const CGrowableArray<TYPE>& a )` → [`CGrowableArray`](../../../symbols/bd.md#sym-bdfcce9d710194fe403f1c9ccf49d5d62b8b3ff6)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L22) `~CGrowableArray()` → [`~CGrowableArray`](../../../symbols/3a.md#sym-3a2f999365c729bcd9d359be01493901bbf0426e)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L24) `const TYPE& operator[]( int nIndex ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L25) `TYPE& operator[]( int nIndex )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) `CGrowableArray& operator=( const CGrowableArray<TYPE>& a )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33) `TYPE& GetAt( int nIndex )` → [`GetAt`](../../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L34) `int GetSize() const` → [`GetSize`](../../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L35) `TYPE* GetData()` → [`GetData`](../../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L36) `bool Contains( const TYPE& value )` → [`Contains`](../../../symbols/33.md#sym-33e15d008d511f3101566a2e25203ef2a3f605a0)
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L38) `int IndexOf( const TYPE& value )` → [`IndexOf`](../../../symbols/5a.md#sym-5a6993815939eacc80042a5460570c9a24002f6b)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L39) `int IndexOf( const TYPE& value, int iStart )` → [`IndexOf`](../../../symbols/5a.md#sym-5a6993815939eacc80042a5460570c9a24002f6b)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42) `int LastIndexOf( const TYPE& value )` → [`LastIndexOf`](../../../symbols/ef.md#sym-ef5190318878be6ef9763f3174ebb59e3d5c96db)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L43) `int LastIndexOf( const TYPE& value, int nIndex )` → [`LastIndexOf`](../../../symbols/ef.md#sym-ef5190318878be6ef9763f3174ebb59e3d5c96db)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L47) `void RemoveAll()` → [`RemoveAll`](../../../symbols/09.md#sym-09b81c3e50114384e489a7eec0867b66ab171497)
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L161) `CDXUTResourceCache()` → [`CDXUTResourceCache`](../../../symbols/0d.md#sym-0dfc8296fbee3fd8fc0bd8c489710d67469257a6)
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L179) `void SetTranslationRadius( FLOAT fRadiusTranslation )` → [`SetTranslationRadius`](../../../symbols/b4.md#sym-b4a647d2f35967c170d7727622b6e87ba451b3e0)
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) `void SetWindow( INT nWidth, INT nHeight, FLOAT fRadius = 0.9f )` → [`SetWindow`](../../../symbols/f8.md#sym-f843cc0840754b07cf6d1369f457c81f96b1de94)
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L181) `void SetOffset( INT nX, INT nY )` → [`SetOffset`](../../../symbols/28.md#sym-28805a7672fc154a4f073716ec1b484614eb211f)
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L192) `const D3DXMATRIX* GetRotationMatrix()` → [`GetRotationMatrix`](../../../symbols/97.md#sym-9797919a3ea5be4e25bdfb48de513e0fcf9a91a7)
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L193) `const D3DXMATRIX* GetTranslationMatrix() const` → [`GetTranslationMatrix`](../../../symbols/15.md#sym-158a25a65ff58067d13ef7f5d81a381000eda8c7)
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L194) `const D3DXMATRIX* GetTranslationDeltaMatrix() const` → [`GetTranslationDeltaMatrix`](../../../symbols/c9.md#sym-c9934e4113529df19bd5816051c96a5ee45d5d0d)
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L195) `bool IsBeingDragged() const` → [`IsBeingDragged`](../../../symbols/b6.md#sym-b6c9142b71b2bf472342e6c50418d6a7d3387062)
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L196) `D3DXQUATERNION GetQuatNow() const` → [`GetQuatNow`](../../../symbols/06.md#sym-0694ca2a00c0deec5f1b97c7c9f3a2c5ac3f6248)
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L197) `void SetQuatNow( D3DXQUATERNION q )` → [`SetQuatNow`](../../../symbols/05.md#sym-05b2ca10ebf2ee024e2b0795cc029bed42f37db7)
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L272) `virtual void SetDragRect( RECT &rc )` → [`SetDragRect`](../../../symbols/06.md#sym-06adaadcbd3e3a64d2ee5b193360f91bce2d19a7)
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L273) `void SetInvertPitch( bool bInvertPitch )` → [`SetInvertPitch`](../../../symbols/bb.md#sym-bbedcad5127619112ce2579d0de3e0a2a21233e3)
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L274) `void SetDrag( bool bMovementDrag, FLOAT fTotalDragTimeToZero = 0.25f )` → [`SetDrag`](../../../symbols/c8.md#sym-c84e884d52903ce4a59a6a9e1826c322d4c13bec)
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L275) `void SetEnableYAxisMovement( bool bEnableYAxisMovement )` → [`SetEnableYAxisMovement`](../../../symbols/84.md#sym-84353a5d4aed4d7636f62a87fad350ffaeff74cd)
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L276) `void SetEnablePositionMovement( bool bEnablePositionMovement )` → [`SetEnablePositionMovement`](../../../symbols/24.md#sym-24a8eb5c83d7881e11f4263d15df4bb07d34e33a)
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277) `void SetClipToBoundary( bool bClipToBoundary, D3DXVECTOR3* pvMinBoundary, D3DXVECTOR3* pvMaxBoundary )` → [`SetClipToBoundary`](../../../symbols/d2.md#sym-d2489ca35ee07af436d37b536b284cfd8fa82dfe)
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L278) `void SetScalers( FLOAT fRotationScaler = 0.01f, FLOAT fMoveScaler = 5.0f )` → [`SetScalers`](../../../symbols/9f.md#sym-9feca49f76f63613ed6e5b5160c4110d5d7cb8ba)
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L279) `void SetNumberOfFramesToSmoothMouseData( int nFrames )` → [`SetNumberOfFramesToSmoothMouseData`](../../../symbols/84.md#sym-84b185bc2cdf5dccfc7203a7a72412194f862561)
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L280) `void SetResetCursorAfterMove( bool bResetCursorAfterMove )` → [`SetResetCursorAfterMove`](../../../symbols/5e.md#sym-5e65f4520262dc36378ccf8a27a00b50dff6e0d3)
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L283) `const D3DXMATRIX* GetViewMatrix() const` → [`GetViewMatrix`](../../../symbols/41.md#sym-4159b50ce470032a15aea1ff02f42edb026f873c)
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L284) `const D3DXMATRIX* GetProjMatrix() const` → [`GetProjMatrix`](../../../symbols/9f.md#sym-9f8f1d436e6548b80a5352a59e8a8c2e0024ae9d)
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L285) `const D3DXVECTOR3* GetEyePt() const` → [`GetEyePt`](../../../symbols/76.md#sym-7645c80361c992300d07c9734dbf7861e57e25c7)
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L286) `const D3DXVECTOR3* GetLookAtPt() const` → [`GetLookAtPt`](../../../symbols/03.md#sym-03e083d42c83c86efd69c95ce61d665488c59d5f)
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L288) `bool IsBeingDragged() const` → [`IsBeingDragged`](../../../symbols/b6.md#sym-b6c9142b71b2bf472342e6c50418d6a7d3387062)
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L289) `bool IsMouseLButtonDown() const` → [`IsMouseLButtonDown`](../../../symbols/0b.md#sym-0b928a0bcec82d1ca234124c07649ea230816228)
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L290) `bool IsMouseMButtonDown() const` → [`IsMouseMButtonDown`](../../../symbols/c7.md#sym-c7cce678ef3b0502623e9b5eebc8b439eb19c7a1)
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L291) `bool IsMouseRButtonDown() const` → [`IsMouseRButtonDown`](../../../symbols/08.md#sym-080bc39bcb7d880f4ddc03389ee600514213aa92)
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L296) `bool IsKeyDown( BYTE key ) const` → [`IsKeyDown`](../../../symbols/c0.md#sym-c0a9b9d99b8ecb15424275bb6aa097216f744eb4)
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L297) `bool WasKeyDown( BYTE key ) const` → [`WasKeyDown`](../../../symbols/ae.md#sym-ae413fdfa74084d2977952c5a74e96835d97c786)
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L369) `D3DXMATRIX* GetWorldMatrix()` → [`GetWorldMatrix`](../../../symbols/f7.md#sym-f7e391b378aa2c395849b541d65727a665bc57d8)
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L371) `const D3DXVECTOR3* GetWorldRight() const` → [`GetWorldRight`](../../../symbols/03.md#sym-0351f9e06f9858f9fd36d9c27bf1650d9f499010)
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L372) `const D3DXVECTOR3* GetWorldUp() const` → [`GetWorldUp`](../../../symbols/9e.md#sym-9e5cb0c508bd6763680dab2256ae300b61deb3e3)
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L373) `const D3DXVECTOR3* GetWorldAhead() const` → [`GetWorldAhead`](../../../symbols/20.md#sym-206e58ef778330db02ad2966dcf81c701a8c7f9b)
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L374) `const D3DXVECTOR3* GetEyePt() const` → [`GetEyePt`](../../../symbols/76.md#sym-7645c80361c992300d07c9734dbf7861e57e25c7)
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L400) `void SetButtonMasks( int nRotateModelButtonMask = MOUSE_LEFT_BUTTON, int nZoomButtonMask = MOUSE_WHEEL, int nRotateCameraButtonMask = MOUSE_RIGHT_BUTTON )` → [`SetButtonMasks`](../../../symbols/e1.md#sym-e10b713d014c349003ff1a96801b034d9e662fc6)
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L401) `void SetAttachCameraToModel( bool bEnable = false )` → [`SetAttachCameraToModel`](../../../symbols/a0.md#sym-a0517b26f52aa8d1e736435596dfbdfba3cf0219)
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L402) `void SetWindow( int nWidth, int nHeight, float fArcballRadius=0.9f )` → [`SetWindow`](../../../symbols/f8.md#sym-f843cc0840754b07cf6d1369f457c81f96b1de94)
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L403) `void SetRadius( float fDefaultRadius=5.0f, float fMinRadius=1.0f, float fMaxRadius=FLT_MAX )` → [`SetRadius`](../../../symbols/3d.md#sym-3d5abdecd8018ae2f92a0315f7cf5a2b51799b38)
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L404) `void SetModelCenter( D3DXVECTOR3 vModelCenter )` → [`SetModelCenter`](../../../symbols/34.md#sym-343c42b7462905bfddd7fd546627a60cc6ce342c)
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L405) `void SetLimitPitch( bool bLimitPitch )` → [`SetLimitPitch`](../../../symbols/38.md#sym-38f92a7aa8f81264174ef1dec5806ec30ccb6ba4)
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L406) `void SetViewQuat( D3DXQUATERNION q )` → [`SetViewQuat`](../../../symbols/47.md#sym-47032aaf642a36963517b6fe03ed9a28e4f605da)
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L407) `void SetWorldQuat( D3DXQUATERNION q )` → [`SetWorldQuat`](../../../symbols/bd.md#sym-bd894383bf212e117e1801d3ee4cf085f9225803)
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L410) `const D3DXMATRIX* GetWorldMatrix() const` → [`GetWorldMatrix`](../../../symbols/f7.md#sym-f7e391b378aa2c395849b541d65727a665bc57d8)
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L411) `void SetWorldMatrix( D3DXMATRIX &mWorld )` → [`SetWorldMatrix`](../../../symbols/7c.md#sym-7cd7b6072882d6f0334ecb6b7ef2f874ee563d24)
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L446) `void SetInsertionPos( int x, int y )` → [`SetInsertionPos`](../../../symbols/0e.md#sym-0e1af8dcec8a80accd29006c093dddc0c6360481)
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L447) `void SetForegroundColor( D3DXCOLOR clr )` → [`SetForegroundColor`](../../../symbols/61.md#sym-61d278241d2a381af7014527ebb9346f8615a57b)
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L519) `D3DXVECTOR3 GetLightDirection()` → [`GetLightDirection`](../../../symbols/4f.md#sym-4fa733a92aee85d9d6c278008a82788a7c8b2b09)
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L520) `void SetLightDirection( D3DXVECTOR3 vDir )` → [`SetLightDirection`](../../../symbols/fd.md#sym-fd186d46dacb7d8e478a33db4acece67295d58a8)
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L521) `void SetButtonMask( int nRotate = MOUSE_RIGHT_BUTTON )` → [`SetButtonMask`](../../../symbols/8f.md#sym-8fad799a71929a8a75f61dbfcea30e56bd3fbdc6)
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L523) `float GetRadius()` → [`GetRadius`](../../../symbols/02.md#sym-02dcb218b6350ad094e47de3fde50365838d8e37)
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L524) `void SetRadius( float fRadius )` → [`SetRadius`](../../../symbols/3d.md#sym-3d5abdecd8018ae2f92a0315f7cf5a2b51799b38)
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L526) `bool IsBeingDragged()` → [`IsBeingDragged`](../../../symbols/b6.md#sym-b6c9142b71b2bf472342e6c50418d6a7d3387062)
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L659) `CDXUTPerfEventGenerator( D3DCOLOR color, LPCWSTR pstrMessage )` → [`CDXUTPerfEventGenerator`](../../../symbols/3b.md#sym-3b39658db2aabea491e643ff1ab2d62291b7b334)
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L660) `~CDXUTPerfEventGenerator( void )` → [`~CDXUTPerfEventGenerator`](../../../symbols/38.md#sym-38f103bb65a1f90e427eff2b98fb2c8785dff371)
- [L669–704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L669-L704) `HRESULT CGrowableArray<TYPE>::SetSizeInternal( int nNewMaxSize )` → [`SetSizeInternal`](../../../symbols/91.md#sym-91b366a4f93648f35a23372a7f28bf6cc755c8c6)
- [L709–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L709-L734) `HRESULT CGrowableArray<TYPE>::SetSize( int nNewMaxSize )` → [`SetSize`](../../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)
- [L739–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L739-L753) `HRESULT CGrowableArray<TYPE>::Add( const TYPE& value )` → [`Add`](../../../symbols/61.md#sym-61cc55aa0453184734c3fa0b621eda6fa874bd83)
- [L758–785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L758-L785) `HRESULT CGrowableArray<TYPE>::Insert( int nIndex, const TYPE& value )` → [`Insert`](../../../symbols/95.md#sym-95802daab3a23990338179f72248350c1434cf39)
- [L790–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L790-L802) `HRESULT CGrowableArray<TYPE>::SetAt( int nIndex, const TYPE& value )` → [`SetAt`](../../../symbols/ab.md#sym-ab45ab5dc02319e756864ed9483f5c239dcd2d80)
- [L812–833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L812-L833) `int CGrowableArray<TYPE>::IndexOf( const TYPE& value, int iStart, int nNumElements )` → [`IndexOf`](../../../symbols/5a.md#sym-5a6993815939eacc80042a5460570c9a24002f6b)
- [L842–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L842-L863) `int CGrowableArray<TYPE>::LastIndexOf( const TYPE& value, int iEnd, int nNumElements )` → [`LastIndexOf`](../../../symbols/ef.md#sym-ef5190318878be6ef9763f3174ebb59e3d5c96db)
- [L869–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L869-L886) `HRESULT CGrowableArray<TYPE>::Remove( int nIndex )` → [`Remove`](../../../symbols/e9.md#sym-e963907dac5cd5c017869b4c96c18021c9bd058b)


### CGrowableArray — [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L20)

`CGrowableArray()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L20) **assignment_expression** `m_nMaxSize = 0`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L20) **assignment_expression** `m_nSize = 0`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L20) **assignment_expression** `m_pData = NULL`


### CGrowableArray — [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21)

`CGrowableArray( const CGrowableArray<TYPE>& a )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21) **binary_expression** `i < a.m_nSize`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21) **call_expression** `Add( a.m_pData[i] )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21) **for_statement** `for( int i=0; i < a.m_nSize; i++ )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21) **init_declarator** `i=0`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21) **update_expression** `i++`


### ~CGrowableArray — [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L22)

`~CGrowableArray()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L22) **call_expression** `RemoveAll()`


### operator[] — [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L24)

`const TYPE& operator[]( int nIndex ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L24) **call_expression** `GetAt( nIndex )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L24) **return_statement** `return GetAt( nIndex );`


### operator[] — [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L25)

`TYPE& operator[]( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L25) **call_expression** `GetAt( nIndex )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L25) **return_statement** `return GetAt( nIndex );`


### operator= — [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27)

`CGrowableArray& operator=( const CGrowableArray<TYPE>& a )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **binary_expression** `i < a.m_nSize`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **binary_expression** `this == &a`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **call_expression** `Add( a.m_pData[i] )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **call_expression** `RemoveAll()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **for_statement** `for( int i=0; i < a.m_nSize; i++ )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **if_statement** `if( this == &a )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **init_declarator** `i=0`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **return_statement** `return *this;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27) **update_expression** `i++`


### GetAt — [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33)

`TYPE& GetAt( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33) **binary_expression** `nIndex < m_nSize`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33) **binary_expression** `nIndex >= 0`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33) **binary_expression** `nIndex >= 0 && nIndex < m_nSize`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33) **call_expression** `assert( nIndex >= 0 && nIndex < m_nSize )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L33) **return_statement** `return m_pData[nIndex];`


### GetSize — [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L34)

`int GetSize() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L34) **return_statement** `return m_nSize;`


### GetData — [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L35)

`TYPE* GetData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L35) **return_statement** `return m_pData;`


### Contains — [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L36)

`bool Contains( const TYPE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L36) **binary_expression** `-1 != IndexOf( value )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L36) **call_expression** `IndexOf( value )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L36) **return_statement** `return ( -1 != IndexOf( value ) );`


### IndexOf — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L38)

`int IndexOf( const TYPE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L38) **binary_expression** `m_nSize > 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L38) **call_expression** `IndexOf( value, 0, m_nSize )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L38) **conditional_expression** `( m_nSize > 0 ) ? IndexOf( value, 0, m_nSize ) : -1`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L38) **return_statement** `return ( m_nSize > 0 ) ? IndexOf( value, 0, m_nSize ) : -1;`


### IndexOf — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L39)

`int IndexOf( const TYPE& value, int iStart )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L39) **binary_expression** `m_nSize - iStart`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L39) **call_expression** `IndexOf( value, iStart, m_nSize - iStart )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L39) **return_statement** `return IndexOf( value, iStart, m_nSize - iStart );`


### LastIndexOf — [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42)

`int LastIndexOf( const TYPE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42) **binary_expression** `m_nSize > 0`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42) **binary_expression** `m_nSize-1`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42) **call_expression** `LastIndexOf( value, m_nSize-1, m_nSize )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42) **conditional_expression** `( m_nSize > 0 ) ? LastIndexOf( value, m_nSize-1, m_nSize ) : -1`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L42) **return_statement** `return ( m_nSize > 0 ) ? LastIndexOf( value, m_nSize-1, m_nSize ) : -1;`


### LastIndexOf — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L43)

`int LastIndexOf( const TYPE& value, int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L43) **binary_expression** `nIndex+1`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L43) **call_expression** `LastIndexOf( value, nIndex, nIndex+1 )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L43) **return_statement** `return LastIndexOf( value, nIndex, nIndex+1 );`


### RemoveAll — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L47)

`void RemoveAll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L47) **call_expression** `SetSize(0)`


### CDXUTResourceCache — [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L161)

`CDXUTResourceCache()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### SetTranslationRadius — [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L179)

`void SetTranslationRadius( FLOAT fRadiusTranslation )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L179) **assignment_expression** `m_fRadiusTranslation = fRadiusTranslation`


### SetWindow — [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180)

`void SetWindow( INT nWidth, INT nHeight, FLOAT fRadius = 0.9f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **assignment_expression** `m_fRadius = fRadius`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **assignment_expression** `m_nHeight = nHeight`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **assignment_expression** `m_nWidth = nWidth`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **assignment_expression** `m_vCenter = D3DXVECTOR2(m_nWidth/2.0f,m_nHeight/2.0f)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **binary_expression** `m_nHeight/2.0f`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **binary_expression** `m_nWidth/2.0f`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180) **call_expression** `D3DXVECTOR2(m_nWidth/2.0f,m_nHeight/2.0f)`


### SetOffset — [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L181)

`void SetOffset( INT nX, INT nY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L181) **assignment_expression** `m_Offset.x = nX`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L181) **assignment_expression** `m_Offset.y = nY`


### GetRotationMatrix — [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L192)

`const D3DXMATRIX* GetRotationMatrix()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L192) **call_expression** `D3DXMatrixRotationQuaternion(&m_mRotation, &m_qNow)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L192) **return_statement** `return D3DXMatrixRotationQuaternion(&m_mRotation, &m_qNow);`


### GetTranslationMatrix — [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L193)

`const D3DXMATRIX* GetTranslationMatrix() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L193) **return_statement** `return &m_mTranslation;`


### GetTranslationDeltaMatrix — [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L194)

`const D3DXMATRIX* GetTranslationDeltaMatrix() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L194) **return_statement** `return &m_mTranslationDelta;`


### IsBeingDragged — [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L195)

`bool IsBeingDragged() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L195) **return_statement** `return m_bDrag;`


### GetQuatNow — [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L196)

`D3DXQUATERNION GetQuatNow() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L196) **return_statement** `return m_qNow;`


### SetQuatNow — [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L197)

`void SetQuatNow( D3DXQUATERNION q )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L197) **assignment_expression** `m_qNow = q`


### SetDragRect — [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L272)

`virtual void SetDragRect( RECT &rc )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L272) **assignment_expression** `m_rcDrag = rc`


### SetInvertPitch — [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L273)

`void SetInvertPitch( bool bInvertPitch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L273) **assignment_expression** `m_bInvertPitch = bInvertPitch`


### SetDrag — [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L274)

`void SetDrag( bool bMovementDrag, FLOAT fTotalDragTimeToZero = 0.25f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L274) **assignment_expression** `m_bMovementDrag = bMovementDrag`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L274) **assignment_expression** `m_fTotalDragTimeToZero = fTotalDragTimeToZero`


### SetEnableYAxisMovement — [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L275)

`void SetEnableYAxisMovement( bool bEnableYAxisMovement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L275) **assignment_expression** `m_bEnableYAxisMovement = bEnableYAxisMovement`


### SetEnablePositionMovement — [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L276)

`void SetEnablePositionMovement( bool bEnablePositionMovement )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L276) **assignment_expression** `m_bEnablePositionMovement = bEnablePositionMovement`


### SetClipToBoundary — [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277)

`void SetClipToBoundary( bool bClipToBoundary, D3DXVECTOR3* pvMinBoundary, D3DXVECTOR3* pvMaxBoundary )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277) **assignment_expression** `m_bClipToBoundary = bClipToBoundary`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277) **assignment_expression** `m_vMaxBoundary = *pvMaxBoundary`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277) **assignment_expression** `m_vMinBoundary = *pvMinBoundary`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277) **if_statement** `if( pvMaxBoundary )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L277) **if_statement** `if( pvMinBoundary )`


### SetScalers — [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L278)

`void SetScalers( FLOAT fRotationScaler = 0.01f, FLOAT fMoveScaler = 5.0f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L278) **assignment_expression** `m_fMoveScaler = fMoveScaler`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L278) **assignment_expression** `m_fRotationScaler = fRotationScaler`


### SetNumberOfFramesToSmoothMouseData — [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L279)

`void SetNumberOfFramesToSmoothMouseData( int nFrames )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L279) **assignment_expression** `m_fFramesToSmoothMouseData = (float)nFrames`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L279) **binary_expression** `nFrames > 0`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L279) **cast_expression** `(float)nFrames`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L279) **if_statement** `if( nFrames > 0 )`


### SetResetCursorAfterMove — [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L280)

`void SetResetCursorAfterMove( bool bResetCursorAfterMove )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L280) **assignment_expression** `m_bResetCursorAfterMove = bResetCursorAfterMove`


### GetViewMatrix — [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L283)

`const D3DXMATRIX* GetViewMatrix() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L283) **return_statement** `return &m_mView;`


### GetProjMatrix — [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L284)

`const D3DXMATRIX* GetProjMatrix() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L284) **return_statement** `return &m_mProj;`


### GetEyePt — [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L285)

`const D3DXVECTOR3* GetEyePt() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L285) **return_statement** `return &m_vEye;`


### GetLookAtPt — [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L286)

`const D3DXVECTOR3* GetLookAtPt() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L286) **return_statement** `return &m_vLookAt;`


### IsBeingDragged — [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L288)

`bool IsBeingDragged() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L288) **binary_expression** `m_bMouseLButtonDown \|\| m_bMouseMButtonDown`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L288) **binary_expression** `m_bMouseLButtonDown \|\| m_bMouseMButtonDown \|\| m_bMouseRButtonDown`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L288) **return_statement** `return (m_bMouseLButtonDown \|\| m_bMouseMButtonDown \|\| m_bMouseRButtonDown);`


### IsMouseLButtonDown — [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L289)

`bool IsMouseLButtonDown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L289) **return_statement** `return m_bMouseLButtonDown;`


### IsMouseMButtonDown — [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L290)

`bool IsMouseMButtonDown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L290) **return_statement** `return m_bMouseMButtonDown;`


### IsMouseRButtonDown — [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L291)

`bool IsMouseRButtonDown() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L291) **return_statement** `return m_bMouseRButtonDown;`


### IsKeyDown — [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L296)

`bool IsKeyDown( BYTE key ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L296) **binary_expression** `(key & KEY_IS_DOWN_MASK) == KEY_IS_DOWN_MASK`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L296) **binary_expression** `key & KEY_IS_DOWN_MASK`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L296) **return_statement** `return( (key & KEY_IS_DOWN_MASK) == KEY_IS_DOWN_MASK );`


### WasKeyDown — [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L297)

`bool WasKeyDown( BYTE key ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L297) **binary_expression** `(key & KEY_WAS_DOWN_MASK) == KEY_WAS_DOWN_MASK`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L297) **binary_expression** `key & KEY_WAS_DOWN_MASK`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L297) **return_statement** `return( (key & KEY_WAS_DOWN_MASK) == KEY_WAS_DOWN_MASK );`


### GetWorldMatrix — [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L369)

`D3DXMATRIX* GetWorldMatrix()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L369) **return_statement** `return &m_mCameraWorld;`


### GetWorldRight — [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L371)

`const D3DXVECTOR3* GetWorldRight() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L371) **cast_expression** `(D3DXVECTOR3*)&m_mCameraWorld._11`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L371) **return_statement** `return (D3DXVECTOR3*)&m_mCameraWorld._11;`


### GetWorldUp — [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L372)

`const D3DXVECTOR3* GetWorldUp() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L372) **cast_expression** `(D3DXVECTOR3*)&m_mCameraWorld._21`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L372) **return_statement** `return (D3DXVECTOR3*)&m_mCameraWorld._21;`


### GetWorldAhead — [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L373)

`const D3DXVECTOR3* GetWorldAhead() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L373) **cast_expression** `(D3DXVECTOR3*)&m_mCameraWorld._31`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L373) **return_statement** `return (D3DXVECTOR3*)&m_mCameraWorld._31;`


### GetEyePt — [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L374)

`const D3DXVECTOR3* GetEyePt() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L374) **cast_expression** `(D3DXVECTOR3*)&m_mCameraWorld._41`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L374) **return_statement** `return (D3DXVECTOR3*)&m_mCameraWorld._41;`


### SetButtonMasks — [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L400)

`void SetButtonMasks( int nRotateModelButtonMask = MOUSE_LEFT_BUTTON, int nZoomButtonMask = MOUSE_WHEEL, int nRotateCameraButtonMask = MOUSE_RIGHT_BUTTON )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L400) **assignment_expression** `m_nRotateCameraButtonMask = nRotateCameraButtonMask`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L400) **assignment_expression** `m_nRotateModelButtonMask = nRotateModelButtonMask`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L400) **assignment_expression** `m_nZoomButtonMask = nZoomButtonMask`


### SetAttachCameraToModel — [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L401)

`void SetAttachCameraToModel( bool bEnable = false )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L401) **assignment_expression** `m_bAttachCameraToModel = bEnable`


### SetWindow — [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L402)

`void SetWindow( int nWidth, int nHeight, float fArcballRadius=0.9f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L402) **call_expression** `m_ViewArcBall.SetWindow( nWidth, nHeight, fArcballRadius )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L402) **call_expression** `m_WorldArcBall.SetWindow( nWidth, nHeight, fArcballRadius )`


### SetRadius — [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L403)

`void SetRadius( float fDefaultRadius=5.0f, float fMinRadius=1.0f, float fMaxRadius=FLT_MAX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L403) **assignment_expression** `m_fDefaultRadius = m_fRadius = fDefaultRadius`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L403) **assignment_expression** `m_fMaxRadius = fMaxRadius`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L403) **assignment_expression** `m_fMinRadius = fMinRadius`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L403) **assignment_expression** `m_fRadius = fDefaultRadius`


### SetModelCenter — [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L404)

`void SetModelCenter( D3DXVECTOR3 vModelCenter )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L404) **assignment_expression** `m_vModelCenter = vModelCenter`


### SetLimitPitch — [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L405)

`void SetLimitPitch( bool bLimitPitch )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L405) **assignment_expression** `m_bLimitPitch = bLimitPitch`


### SetViewQuat — [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L406)

`void SetViewQuat( D3DXQUATERNION q )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L406) **assignment_expression** `m_bDragSinceLastUpdate = true`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L406) **call_expression** `m_ViewArcBall.SetQuatNow( q )`


### SetWorldQuat — [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L407)

`void SetWorldQuat( D3DXQUATERNION q )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L407) **assignment_expression** `m_bDragSinceLastUpdate = true`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L407) **call_expression** `m_WorldArcBall.SetQuatNow( q )`


### GetWorldMatrix — [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L410)

`const D3DXMATRIX* GetWorldMatrix() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L410) **return_statement** `return &m_mWorld;`


### SetWorldMatrix — [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L411)

`void SetWorldMatrix( D3DXMATRIX &mWorld )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L411) **assignment_expression** `m_bDragSinceLastUpdate = true`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L411) **assignment_expression** `m_mWorld = mWorld`


### SetInsertionPos — [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L446)

`void SetInsertionPos( int x, int y )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L446) **assignment_expression** `m_pt.x = x`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L446) **assignment_expression** `m_pt.y = y`


### SetForegroundColor — [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L447)

`void SetForegroundColor( D3DXCOLOR clr )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L447) **assignment_expression** `m_clr = clr`


### GetLightDirection — [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L519)

`D3DXVECTOR3 GetLightDirection()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L519) **return_statement** `return m_vCurrentDir;`


### SetLightDirection — [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L520)

`void SetLightDirection( D3DXVECTOR3 vDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L520) **assignment_expression** `m_vCurrentDir = vDir`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L520) **assignment_expression** `m_vDefaultDir = m_vCurrentDir = vDir`


### SetButtonMask — [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L521)

`void SetButtonMask( int nRotate = MOUSE_RIGHT_BUTTON )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L521) **assignment_expression** `m_nRotateMask = nRotate`


### GetRadius — [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L523)

`float GetRadius()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L523) **return_statement** `return m_fRadius;`


### SetRadius — [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L524)

`void SetRadius( float fRadius )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L524) **assignment_expression** `m_fRadius = fRadius`


### IsBeingDragged — [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L526)

`bool IsBeingDragged()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L526) **call_expression** `m_ArcBall.IsBeingDragged()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L526) **return_statement** `return m_ArcBall.IsBeingDragged();`


### CDXUTPerfEventGenerator — [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L659)

`CDXUTPerfEventGenerator( D3DCOLOR color, LPCWSTR pstrMessage )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L659) **call_expression** `DXUT_BeginPerfEvent( color, pstrMessage )`


### ~CDXUTPerfEventGenerator — [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L660)

`~CDXUTPerfEventGenerator( void )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L660) **call_expression** `DXUT_EndPerfEvent()`


### CGrowableArray<TYPE>::SetSizeInternal — [L669–704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L669-L704)

`HRESULT CGrowableArray<TYPE>::SetSizeInternal( int nNewMaxSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L671) **binary_expression** `nNewMaxSize < 0`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L671) **if_statement** `if( nNewMaxSize < 0 )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L673) **call_expression** `assert( false )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L674) **return_statement** `return E_INVALIDARG;`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L677) **binary_expression** `nNewMaxSize == 0`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L677) **if_statement** `if( nNewMaxSize == 0 )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L680) **if_statement** `if( m_pData )`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L682) **call_expression** `free( m_pData )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L683) **assignment_expression** `m_pData = NULL`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L686) **assignment_expression** `m_nMaxSize = 0`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L687) **assignment_expression** `m_nSize = 0`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L689) **binary_expression** `m_pData == NULL`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L689) **binary_expression** `m_pData == NULL \|\| nNewMaxSize > m_nMaxSize`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L689) **binary_expression** `nNewMaxSize > m_nMaxSize`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L689) **if_statement** `if( m_pData == NULL \|\| nNewMaxSize > m_nMaxSize )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L692) **binary_expression** `m_nMaxSize == 0`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L692) **conditional_expression** `( m_nMaxSize == 0 ) ? 16 : m_nMaxSize`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L692) **init_declarator** `nGrowBy = ( m_nMaxSize == 0 ) ? 16 : m_nMaxSize`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L693) **assignment_expression** `nNewMaxSize = __max( nNewMaxSize, m_nMaxSize + nGrowBy )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L693) **binary_expression** `m_nMaxSize + nGrowBy`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L693) **call_expression** `__max( nNewMaxSize, m_nMaxSize + nGrowBy )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L695) **binary_expression** `nNewMaxSize * sizeof(TYPE)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L695) **call_expression** `realloc( m_pData, nNewMaxSize * sizeof(TYPE) )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L695) **cast_expression** `(TYPE*) realloc( m_pData, nNewMaxSize * sizeof(TYPE) )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L695) **init_declarator** `* pDataNew = (TYPE*) realloc( m_pData, nNewMaxSize * sizeof(TYPE) )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L695) **sizeof_expression** `sizeof(TYPE)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L696) **binary_expression** `pDataNew == NULL`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L696) **if_statement** `if( pDataNew == NULL )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L697) **return_statement** `return E_OUTOFMEMORY;`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L699) **assignment_expression** `m_pData = pDataNew`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L700) **assignment_expression** `m_nMaxSize = nNewMaxSize`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L703) **return_statement** `return S_OK;`


### CGrowableArray<TYPE>::SetSize — [L709–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L709-L734)

`HRESULT CGrowableArray<TYPE>::SetSize( int nNewMaxSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L711) **init_declarator** `nOldSize = m_nSize`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L713) **binary_expression** `nOldSize > nNewMaxSize`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L713) **if_statement** `if( nOldSize > nNewMaxSize )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L717) **binary_expression** `i < nOldSize`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L717) **for_statement** `for( int i = nNewMaxSize; i < nOldSize; ++i )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L717) **init_declarator** `i = nNewMaxSize`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L717) **update_expression** `++i`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L718) **call_expression** `m_pData[i].~TYPE()`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L723) **call_expression** `SetSizeInternal( nNewMaxSize )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L723) **init_declarator** `hr = SetSizeInternal( nNewMaxSize )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L725) **binary_expression** `nOldSize < nNewMaxSize`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L725) **if_statement** `if( nOldSize < nNewMaxSize )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L729) **binary_expression** `i < nNewMaxSize`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L729) **for_statement** `for( int i = nOldSize; i < nNewMaxSize; ++i )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L729) **init_declarator** `i = nOldSize`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L729) **update_expression** `++i`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L730) **new_expression** `::new (&m_pData[i]) TYPE`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L733) **return_statement** `return hr;`


### CGrowableArray<TYPE>::Add — [L739–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L739-L753)

`HRESULT CGrowableArray<TYPE>::Add( const TYPE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L742) **assignment_expression** `hr = SetSizeInternal( m_nSize + 1 )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L742) **binary_expression** `m_nSize + 1`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L742) **call_expression** `FAILED( hr = SetSizeInternal( m_nSize + 1 ) )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L742) **call_expression** `SetSizeInternal( m_nSize + 1 )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L742) **if_statement** `if( FAILED( hr = SetSizeInternal( m_nSize + 1 ) ) )`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L743) **return_statement** `return hr;`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L746) **new_expression** `::new (&m_pData[m_nSize]) TYPE`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L749) **assignment_expression** `m_pData[m_nSize] = value`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L750) **update_expression** `++m_nSize`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L752) **return_statement** `return S_OK;`


### CGrowableArray<TYPE>::Insert — [L758–785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L758-L785)

`HRESULT CGrowableArray<TYPE>::Insert( int nIndex, const TYPE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L763) **binary_expression** `nIndex < 0`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L763) **if_statement** `if( nIndex < 0 \|\| nIndex > m_nSize )`
- [L763–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L763-L764) **binary_expression** `nIndex < 0 \|\| nIndex > m_nSize`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L764) **binary_expression** `nIndex > m_nSize`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L766) **call_expression** `assert( false )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L767) **return_statement** `return E_INVALIDARG;`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L771) **assignment_expression** `hr = SetSizeInternal( m_nSize + 1 )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L771) **binary_expression** `m_nSize + 1`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L771) **call_expression** `FAILED( hr = SetSizeInternal( m_nSize + 1 ) )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L771) **call_expression** `SetSizeInternal( m_nSize + 1 )`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L771) **if_statement** `if( FAILED( hr = SetSizeInternal( m_nSize + 1 ) ) )`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L772) **return_statement** `return hr;`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L775) **binary_expression** `m_nSize - nIndex`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L775) **binary_expression** `nIndex+1`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L775) **binary_expression** `sizeof(TYPE) * (m_nSize - nIndex)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L775) **call_expression** `MoveMemory( &m_pData[nIndex+1], &m_pData[nIndex], sizeof(TYPE) * (m_nSize - nIndex) )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L775) **sizeof_expression** `sizeof(TYPE)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L778) **new_expression** `::new (&m_pData[nIndex]) TYPE`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L781) **assignment_expression** `m_pData[nIndex] = value`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L782) **update_expression** `++m_nSize`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L784) **return_statement** `return S_OK;`


### CGrowableArray<TYPE>::SetAt — [L790–802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L790-L802)

`HRESULT CGrowableArray<TYPE>::SetAt( int nIndex, const TYPE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L793) **binary_expression** `nIndex < 0`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L793) **if_statement** `if( nIndex < 0 \|\| nIndex >= m_nSize )`
- [L793–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L793-L794) **binary_expression** `nIndex < 0 \|\| nIndex >= m_nSize`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L794) **binary_expression** `nIndex >= m_nSize`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L796) **call_expression** `assert( false )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L797) **return_statement** `return E_INVALIDARG;`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L800) **assignment_expression** `m_pData[nIndex] = value`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L801) **return_statement** `return S_OK;`


### CGrowableArray<TYPE>::IndexOf — [L812–833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L812-L833)

`int CGrowableArray<TYPE>::IndexOf( const TYPE& value, int iStart, int nNumElements )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L815) **binary_expression** `iStart < 0`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L815) **if_statement** `if( iStart < 0 \|\| iStart >= m_nSize \|\| nNumElements < 0 \|\| iStart + nNumElements > m_nSize )`
- [L815–816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L815-L816) **binary_expression** `iStart < 0 \|\| iStart >= m_nSize`
- [L815–817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L815-L817) **binary_expression** `iStart < 0 \|\| iStart >= m_nSize \|\| nNumElements < 0`
- [L815–818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L815-L818) **binary_expression** `iStart < 0 \|\| iStart >= m_nSize \|\| nNumElements < 0 \|\| iStart + nNumElements > m_nSize`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L816) **binary_expression** `iStart >= m_nSize`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L817) **binary_expression** `nNumElements < 0`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L818) **binary_expression** `iStart + nNumElements`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L818) **binary_expression** `iStart + nNumElements > m_nSize`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L820) **call_expression** `assert( false )`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L821) **return_statement** `return -1;`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L825) **binary_expression** `i < (iStart + nNumElements)`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L825) **binary_expression** `iStart + nNumElements`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L825) **for_statement** `for( int i = iStart; i < (iStart + nNumElements); i++ )`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L825) **init_declarator** `i = iStart`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L825) **update_expression** `i++`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L827) **binary_expression** `value == m_pData[i]`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L827) **if_statement** `if( value == m_pData[i] )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L828) **return_statement** `return i;`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L832) **return_statement** `return -1;`


### CGrowableArray<TYPE>::LastIndexOf — [L842–863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L842-L863)

`int CGrowableArray<TYPE>::LastIndexOf( const TYPE& value, int iEnd, int nNumElements )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L845) **binary_expression** `iEnd < 0`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L845) **if_statement** `if( iEnd < 0 \|\| iEnd >= m_nSize \|\| nNumElements < 0 \|\| iEnd - nNumElements < 0 )`
- [L845–846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L845-L846) **binary_expression** `iEnd < 0 \|\| iEnd >= m_nSize`
- [L845–847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L845-L847) **binary_expression** `iEnd < 0 \|\| iEnd >= m_nSize \|\| nNumElements < 0`
- [L845–848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L845-L848) **binary_expression** `iEnd < 0 \|\| iEnd >= m_nSize \|\| nNumElements < 0 \|\| iEnd - nNumElements < 0`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L846) **binary_expression** `iEnd >= m_nSize`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L847) **binary_expression** `nNumElements < 0`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L848) **binary_expression** `iEnd - nNumElements`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L848) **binary_expression** `iEnd - nNumElements < 0`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L850) **call_expression** `assert( false )`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L851) **return_statement** `return -1;`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L855) **binary_expression** `i > (iEnd - nNumElements)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L855) **binary_expression** `iEnd - nNumElements`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L855) **for_statement** `for( int i = iEnd; i > (iEnd - nNumElements); i-- )`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L855) **init_declarator** `i = iEnd`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L855) **update_expression** `i--`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L857) **binary_expression** `value == m_pData[i]`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L857) **if_statement** `if( value == m_pData[i] )`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L858) **return_statement** `return i;`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L862) **return_statement** `return -1;`


### CGrowableArray<TYPE>::Remove — [L869–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L869-L886)

`HRESULT CGrowableArray<TYPE>::Remove( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L871) **binary_expression** `nIndex < 0`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L871) **if_statement** `if( nIndex < 0 \|\| nIndex >= m_nSize )`
- [L871–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L871-L872) **binary_expression** `nIndex < 0 \|\| nIndex >= m_nSize`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L872) **binary_expression** `nIndex >= m_nSize`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L874) **call_expression** `assert( false )`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L875) **return_statement** `return E_INVALIDARG;`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L879) **call_expression** `m_pData[nIndex].~TYPE()`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L882) **binary_expression** `m_nSize - (nIndex+1)`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L882) **binary_expression** `nIndex+1`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L882) **binary_expression** `sizeof(TYPE) * (m_nSize - (nIndex+1))`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L882) **call_expression** `MoveMemory( &m_pData[nIndex], &m_pData[nIndex+1], sizeof(TYPE) * (m_nSize - (nIndex+1)) )`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L882) **sizeof_expression** `sizeof(TYPE)`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L883) **update_expression** `--m_nSize`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L885) **return_statement** `return S_OK;`


## Global, member initializer and inline expression evidence
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L588) **binary_expression** `defined(DEBUG) \| defined(_DEBUG)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L604) **binary_expression** `IDirect3D9 * WINAPI DXUT_Dynamic_Direct3DCreate9(UINT SDKVersion)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L604) **call_expression** `DXUT_Dynamic_Direct3DCreate9(UINT SDKVersion)`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L623) **call_expression** `D3DCOLOR_XRGB(200,100,100)`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L623) **init_declarator** `DXUT_PERFEVENTCOLOR = D3DCOLOR_XRGB(200,100,100)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L624) **call_expression** `D3DCOLOR_XRGB(100,200,100)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L624) **init_declarator** `DXUT_PERFEVENTCOLOR2 = D3DCOLOR_XRGB(100,200,100)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L625) **call_expression** `D3DCOLOR_XRGB(100,100,200)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L625) **init_declarator** `DXUT_PERFEVENTCOLOR3 = D3DCOLOR_XRGB(100,100,200)`


## Call-name cross-reference candidates
- [`Add`](../../../symbols/61.md#sym-61cc55aa0453184734c3fa0b621eda6fa874bd83): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L21), [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L27)
- [`D3DCOLOR_XRGB`](../../../symbols/24.md#sym-2404ce4ddf3606ae7990d1a196f923d35979468e): [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L623), [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L624), [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L625)
- [`D3DXMatrixRotationQuaternion`](../../../symbols/4f.md#sym-4fefbdd58d935c57af98104eb9fe655cbb25ee62): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L192)
- [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L180)
- [`DXUT_BeginPerfEvent`](../../../symbols/54.md#sym-54e8d32f1c6521c1127a9b4848055cc75e4bce05): [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L659)
- [`DXUT_Dynamic_Direct3DCreate9`](../../../symbols/0d.md#sym-0df90889d766b6400c0e4d48b6bc793998d7a355): [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L604)
- [`DXUT_EndPerfEvent`](../../../symbols/86.md#sym-861c1865270ac4eb0c33ae5d86a2c960079302f4): [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L660)
- [`FAILED`](../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L742), [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h#L771)
