# RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp — part 2

[Back to file index](DXUTmisc.cpp.md)

- [L711–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L711-L719) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Size && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool && Entry.Type == D3DRTYPE_CUBETEXTURE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L712) **binary_expression** `Entry.hSrcModule == hSrcModule`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L713) **call_expression** `lstrcmpW( Entry.wszSource, pSrcResource )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L713) **unary_expression** `!lstrcmpW( Entry.wszSource, pSrcResource )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L714) **binary_expression** `Entry.Width == Size`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L715) **binary_expression** `Entry.MipLevels == MipLevels`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L716) **binary_expression** `Entry.Usage == Usage`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L717) **binary_expression** `Entry.Format == Format`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L718) **binary_expression** `Entry.Pool == Pool`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L719) **binary_expression** `Entry.Type == D3DRTYPE_CUBETEXTURE`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L722) **call_expression** `Entry.pTexture->QueryInterface( IID_IDirect3DCubeTexture9, (LPVOID*)ppCubeTexture )`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L722) **cast_expression** `(LPVOID*)ppCubeTexture`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L722) **return_statement** `return Entry.pTexture->QueryInterface( IID_IDirect3DCubeTexture9, (LPVOID*)ppCubeTexture );`
- [L729–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L729-L730) **assignment_expression** `hr = D3DXCreateCubeTextureFromResourceExW( pDevice, hSrcModule, pSrcResource, Size, MipLevels, Usage, Format, Pool, Filter, MipFilter, ColorKey, pSrcInfo, pPalette, ppCubeTexture )`
- [L729–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L729-L730) **call_expression** `D3DXCreateCubeTextureFromResourceExW( pDevice, hSrcModule, pSrcResource, Size, MipLevels, Usage, Format, Pool, Filter, MipFilter, ColorKey, pSrcInfo, pPalette, ppCubeTexture )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L731) **call_expression** `FAILED( hr )`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L731) **if_statement** `if( FAILED( hr ) )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L732) **return_statement** `return hr;`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L735) **assignment_expression** `NewEntry.Location = DXUTCACHE_LOCATION_RESOURCE`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L736) **assignment_expression** `NewEntry.hSrcModule = hSrcModule`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L737) **call_expression** `StringCchCopyW( NewEntry.wszSource, MAX_PATH, pSrcResource )`
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L738) **assignment_expression** `NewEntry.Width = Size`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L739) **assignment_expression** `NewEntry.MipLevels = MipLevels`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L740) **assignment_expression** `NewEntry.Usage = Usage`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L741) **assignment_expression** `NewEntry.Format = Format`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L742) **assignment_expression** `NewEntry.Pool = Pool`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L743) **assignment_expression** `NewEntry.Type = D3DRTYPE_CUBETEXTURE`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L744) **call_expression** `(*ppCubeTexture)->QueryInterface( IID_IDirect3DBaseTexture9, (LPVOID*)&NewEntry.pTexture )`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L744) **cast_expression** `(LPVOID*)&NewEntry.pTexture`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L746) **call_expression** `m_TextureCache.Add( NewEntry )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L747) **return_statement** `return S_OK;`


### CDXUTResourceCache::CreateVolumeTextureFromFile — [L752–757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L752-L757)

`HRESULT CDXUTResourceCache::CreateVolumeTextureFromFile( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, LPDIRECT3DVOLUMETEXTURE9 *ppVolumeTexture )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L754–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L754-L756) **call_expression** `CreateVolumeTextureFromFileEx( pDevice, pSrcFile, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, D3DFMT_UNKNOWN, D3DPOOL_MANAGED, D3DX_DEFAULT, D3DX_DEFAULT, 0, NULL, NULL, ppVolumeTexture )`
- [L754–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L754-L756) **return_statement** `return CreateVolumeTextureFromFileEx( pDevice, pSrcFile, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, D3DFMT_UNKNOWN, D3DPOOL_MANAGED, D3DX_DEFAULT, D3DX_DEFAULT, 0, NULL, NULL, ppVolumeTexture );`


### CDXUTResourceCache::CreateVolumeTextureFromFileEx — [L761–806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L761-L806)

`HRESULT CDXUTResourceCache::CreateVolumeTextureFromFileEx( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, UINT Width, UINT Height, UINT Depth, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DVOLUMETEXTURE9 *ppTexture )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L764) **binary_expression** `i < m_TextureCache.GetSize()`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L764) **call_expression** `m_TextureCache.GetSize()`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L764) **for_statement** `for( int i = 0; i < m_TextureCache.GetSize(); ++i )`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L764) **init_declarator** `i = 0`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L764) **update_expression** `++i`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L766) **init_declarator** `&Entry = m_TextureCache[i]`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767) **if_statement** `if( Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool && Entry.Type == D3DRTYPE_VOLUMETEXTURE )`
- [L767–768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L768) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile )`
- [L767–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L769) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width`
- [L767–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L770) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height`
- [L767–771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L771) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth`
- [L767–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L772) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels`
- [L767–773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L773) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage`
- [L767–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L774) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format`
- [L767–775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L775) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool`
- [L767–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L767-L776) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool && Entry.Type == D3DRTYPE_VOLUMETEXTURE`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L768) **call_expression** `lstrcmpW( Entry.wszSource, pSrcFile )`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L768) **unary_expression** `!lstrcmpW( Entry.wszSource, pSrcFile )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L769) **binary_expression** `Entry.Width == Width`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L770) **binary_expression** `Entry.Height == Height`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L771) **binary_expression** `Entry.Depth == Depth`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L772) **binary_expression** `Entry.MipLevels == MipLevels`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L773) **binary_expression** `Entry.Usage == Usage`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L774) **binary_expression** `Entry.Format == Format`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L775) **binary_expression** `Entry.Pool == Pool`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L776) **binary_expression** `Entry.Type == D3DRTYPE_VOLUMETEXTURE`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L779) **call_expression** `Entry.pTexture->QueryInterface( IID_IDirect3DVolumeTexture9, (LPVOID*)ppTexture )`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L779) **cast_expression** `(LPVOID*)ppTexture`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L779) **return_statement** `return Entry.pTexture->QueryInterface( IID_IDirect3DVolumeTexture9, (LPVOID*)ppTexture );`
- [L786–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L786-L787) **assignment_expression** `hr = D3DXCreateVolumeTextureFromFileExW( pDevice, pSrcFile, Width, Height, Depth, MipLevels, Usage, Format, Pool, Filter, MipFilter, ColorKey, pSrcInfo, pPalette, ppTexture )`
- [L786–787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L786-L787) **call_expression** `D3DXCreateVolumeTextureFromFileExW( pDevice, pSrcFile, Width, Height, Depth, MipLevels, Usage, Format, Pool, Filter, MipFilter, ColorKey, pSrcInfo, pPalette, ppTexture )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L788) **call_expression** `FAILED( hr )`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L788) **if_statement** `if( FAILED( hr ) )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L789) **return_statement** `return hr;`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L792) **assignment_expression** `NewEntry.Location = DXUTCACHE_LOCATION_FILE`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L793) **call_expression** `StringCchCopyW( NewEntry.wszSource, MAX_PATH, pSrcFile )`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L794) **assignment_expression** `NewEntry.Width = Width`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L795) **assignment_expression** `NewEntry.Height = Height`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L796) **assignment_expression** `NewEntry.Depth = Depth`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L797) **assignment_expression** `NewEntry.MipLevels = MipLevels`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L798) **assignment_expression** `NewEntry.Usage = Usage`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L799) **assignment_expression** `NewEntry.Format = Format`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L800) **assignment_expression** `NewEntry.Pool = Pool`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L801) **assignment_expression** `NewEntry.Type = D3DRTYPE_VOLUMETEXTURE`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L802) **call_expression** `(*ppTexture)->QueryInterface( IID_IDirect3DBaseTexture9, (LPVOID*)&NewEntry.pTexture )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L802) **cast_expression** `(LPVOID*)&NewEntry.pTexture`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L804) **call_expression** `m_TextureCache.Add( NewEntry )`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L805) **return_statement** `return S_OK;`


### CDXUTResourceCache::CreateVolumeTextureFromResource — [L810–815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L810-L815)

`HRESULT CDXUTResourceCache::CreateVolumeTextureFromResource( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, LPDIRECT3DVOLUMETEXTURE9 *ppVolumeTexture )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L812–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L812-L814) **call_expression** `CreateVolumeTextureFromResourceEx( pDevice, hSrcModule, pSrcResource, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, D3DFMT_UNKNOWN, D3DPOOL_MANAGED, D3DX_DEFAULT, D3DX_DEFAULT, 0, NULL, NULL, ppVolumeTexture )`
- [L812–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L812-L814) **return_statement** `return CreateVolumeTextureFromResourceEx( pDevice, hSrcModule, pSrcResource, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, D3DFMT_UNKNOWN, D3DPOOL_MANAGED, D3DX_DEFAULT, D3DX_DEFAULT, 0, NULL, NULL, ppVolumeTexture );`


### CDXUTResourceCache::CreateVolumeTextureFromResourceEx — [L819–866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L819-L866)

`HRESULT CDXUTResourceCache::CreateVolumeTextureFromResourceEx( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, UINT Width, UINT Height, UINT Depth, UINT MipLevels, DWORD Usage, D3DFORMAT Format, D3DPOOL Pool, DWORD Filter, DWORD MipFilter, D3DCOLOR ColorKey, D3DXIMAGE_INFO *pSrcInfo, PALETTEENTRY *pPalette, LPDIRECT3DVOLUMETEXTURE9 *ppVolumeTexture )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L822) **binary_expression** `i < m_TextureCache.GetSize()`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L822) **call_expression** `m_TextureCache.GetSize()`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L822) **for_statement** `for( int i = 0; i < m_TextureCache.GetSize(); ++i )`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L822) **init_declarator** `i = 0`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L822) **update_expression** `++i`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L824) **init_declarator** `&Entry = m_TextureCache[i]`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825) **if_statement** `if( Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool && Entry.Type == D3DRTYPE_VOLUMETEXTURE )`
- [L825–826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L826) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule`
- [L825–827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L827) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource )`
- [L825–828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L828) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width`
- [L825–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L829) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height`
- [L825–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L830) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth`
- [L825–831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L831) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels`
- [L825–832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L832) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage`
- [L825–833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L833) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format`
- [L825–834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L834) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool`
- [L825–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L825-L835) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.Width == Width && Entry.Height == Height && Entry.Depth == Depth && Entry.MipLevels == MipLevels && Entry.Usage == Usage && Entry.Format == Format && Entry.Pool == Pool && Entry.Type == D3DRTYPE_VOLUMETEXTURE`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L826) **binary_expression** `Entry.hSrcModule == hSrcModule`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L827) **call_expression** `lstrcmpW( Entry.wszSource, pSrcResource )`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L827) **unary_expression** `!lstrcmpW( Entry.wszSource, pSrcResource )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L828) **binary_expression** `Entry.Width == Width`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L829) **binary_expression** `Entry.Height == Height`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L830) **binary_expression** `Entry.Depth == Depth`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L831) **binary_expression** `Entry.MipLevels == MipLevels`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L832) **binary_expression** `Entry.Usage == Usage`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L833) **binary_expression** `Entry.Format == Format`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L834) **binary_expression** `Entry.Pool == Pool`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L835) **binary_expression** `Entry.Type == D3DRTYPE_VOLUMETEXTURE`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L838) **call_expression** `Entry.pTexture->QueryInterface( IID_IDirect3DVolumeTexture9, (LPVOID*)ppVolumeTexture )`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L838) **cast_expression** `(LPVOID*)ppVolumeTexture`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L838) **return_statement** `return Entry.pTexture->QueryInterface( IID_IDirect3DVolumeTexture9, (LPVOID*)ppVolumeTexture );`
- [L845–846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L845-L846) **assignment_expression** `hr = D3DXCreateVolumeTextureFromResourceExW( pDevice, hSrcModule, pSrcResource, Width, Height, Depth, MipLevels, Usage, Format, Pool, Filter, MipFilter, ColorKey, pSrcInfo, pPalette, ppVolumeTexture )`
- [L845–846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L845-L846) **call_expression** `D3DXCreateVolumeTextureFromResourceExW( pDevice, hSrcModule, pSrcResource, Width, Height, Depth, MipLevels, Usage, Format, Pool, Filter, MipFilter, ColorKey, pSrcInfo, pPalette, ppVolumeTexture )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L847) **call_expression** `FAILED( hr )`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L847) **if_statement** `if( FAILED( hr ) )`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L848) **return_statement** `return hr;`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L851) **assignment_expression** `NewEntry.Location = DXUTCACHE_LOCATION_RESOURCE`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L852) **assignment_expression** `NewEntry.hSrcModule = hSrcModule`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L853) **call_expression** `StringCchCopyW( NewEntry.wszSource, MAX_PATH, pSrcResource )`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L854) **assignment_expression** `NewEntry.Width = Width`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L855) **assignment_expression** `NewEntry.Height = Height`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L856) **assignment_expression** `NewEntry.Depth = Depth`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L857) **assignment_expression** `NewEntry.MipLevels = MipLevels`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L858) **assignment_expression** `NewEntry.Usage = Usage`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L859) **assignment_expression** `NewEntry.Format = Format`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L860) **assignment_expression** `NewEntry.Pool = Pool`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L861) **assignment_expression** `NewEntry.Type = D3DRTYPE_VOLUMETEXTURE`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L862) **call_expression** `(*ppVolumeTexture)->QueryInterface( IID_IDirect3DBaseTexture9, (LPVOID*)&NewEntry.pTexture )`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L862) **cast_expression** `(LPVOID*)&NewEntry.pTexture`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L864) **call_expression** `m_TextureCache.Add( NewEntry )`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L865) **return_statement** `return S_OK;`


### CDXUTResourceCache::CreateFont — [L870–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L870-L886)

`HRESULT CDXUTResourceCache::CreateFont( LPDIRECT3DDEVICEQ pDevice, UINT Height, UINT Width, UINT Weight, UINT MipLevels, BOOL Italic, DWORD CharSet, DWORD OutputPrecision, DWORD Quality, DWORD PitchAndFamily, LPCWSTR pFacename, LPD3DXFONT *ppFont )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L874) **assignment_expression** `Desc.Height = Height`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L875) **assignment_expression** `Desc.Width = Width`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L876) **assignment_expression** `Desc.Weight = Weight`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L877) **assignment_expression** `Desc.MipLevels = MipLevels`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L878) **assignment_expression** `Desc.Italic = Italic`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L879) **assignment_expression** `Desc.CharSet = (BYTE)CharSet`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L879) **cast_expression** `(BYTE)CharSet`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L880) **assignment_expression** `Desc.OutputPrecision = (BYTE)OutputPrecision`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L880) **cast_expression** `(BYTE)OutputPrecision`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L881) **assignment_expression** `Desc.Quality = (BYTE)Quality`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L881) **cast_expression** `(BYTE)Quality`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L882) **assignment_expression** `Desc.PitchAndFamily = (BYTE)PitchAndFamily`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L882) **cast_expression** `(BYTE)PitchAndFamily`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L883) **call_expression** `StringCchCopyW( Desc.FaceName, LF_FACESIZE, pFacename )`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L885) **call_expression** `CreateFontIndirect ( pDevice, &Desc, ppFont )`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L885) **return_statement** `return CreateFontIndirect ( pDevice, &Desc, ppFont );`


### CDXUTResourceCache::CreateFontIndirect — [L890–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L890-L931)

`HRESULT CDXUTResourceCache::CreateFontIndirect( LPDIRECT3DDEVICEQ pDevice, CONST D3DXFONT_DESCW *pDesc, LPD3DXFONT *ppFont )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L893) **binary_expression** `i < m_FontCache.GetSize()`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L893) **call_expression** `m_FontCache.GetSize()`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L893) **for_statement** `for( int i = 0; i < m_FontCache.GetSize(); ++i )`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L893) **init_declarator** `i = 0`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L893) **update_expression** `++i`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L895) **init_declarator** `&Entry = m_FontCache[i]`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897) **binary_expression** `Entry.Width == pDesc->Width`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897) **if_statement** `if( Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic && Entry.CharSet == pDesc->CharSet && Entry.OutputPrecision == pDesc->OutputPrecision && Entry.Quality == pDesc->Quality && Entry.PitchAndFamily == pDesc->PitchAndFamily && CompareStringW( LOCALE_USER_DEFAULT, NORM_IGNORECASE, Entry.FaceName, -1, pDesc->FaceName, -1 ) == CSTR_EQUAL )`
- [L897–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L898) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height`
- [L897–899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L899) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight`
- [L897–900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L900) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels`
- [L897–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L901) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic`
- [L897–902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L902) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic && Entry.CharSet == pDesc->CharSet`
- [L897–903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L903) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic && Entry.CharSet == pDesc->CharSet && Entry.OutputPrecision == pDesc->OutputPrecision`
- [L897–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L904) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic && Entry.CharSet == pDesc->CharSet && Entry.OutputPrecision == pDesc->OutputPrecision && Entry.Quality == pDesc->Quality`
- [L897–905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L905) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic && Entry.CharSet == pDesc->CharSet && Entry.OutputPrecision == pDesc->OutputPrecision && Entry.Quality == pDesc->Quality && Entry.PitchAndFamily == pDesc->PitchAndFamily`
- [L897–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L897-L908) **binary_expression** `Entry.Width == pDesc->Width && Entry.Height == pDesc->Height && Entry.Weight == pDesc->Weight && Entry.MipLevels == pDesc->MipLevels && Entry.Italic == pDesc->Italic && Entry.CharSet == pDesc->CharSet && Entry.OutputPrecision == pDesc->OutputPrecision && Entry.Quality == pDesc->Quality && Entry.PitchAndFamily == pDesc->PitchAndFamily && CompareStringW( LOCALE_USER_DEFAULT, NORM_IGNORECASE, Entry.FaceName, -1, pDesc->FaceName, -1 ) == CSTR_EQUAL`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L898) **binary_expression** `Entry.Height == pDesc->Height`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L899) **binary_expression** `Entry.Weight == pDesc->Weight`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L900) **binary_expression** `Entry.MipLevels == pDesc->MipLevels`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L901) **binary_expression** `Entry.Italic == pDesc->Italic`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L902) **binary_expression** `Entry.CharSet == pDesc->CharSet`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L903) **binary_expression** `Entry.OutputPrecision == pDesc->OutputPrecision`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L904) **binary_expression** `Entry.Quality == pDesc->Quality`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L905) **binary_expression** `Entry.PitchAndFamily == pDesc->PitchAndFamily`
- [L906–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L906-L908) **binary_expression** `CompareStringW( LOCALE_USER_DEFAULT, NORM_IGNORECASE, Entry.FaceName, -1, pDesc->FaceName, -1 ) == CSTR_EQUAL`
- [L906–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L906-L908) **call_expression** `CompareStringW( LOCALE_USER_DEFAULT, NORM_IGNORECASE, Entry.FaceName, -1, pDesc->FaceName, -1 )`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L911) **call_expression** `Entry.pFont->AddRef()`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L912) **assignment_expression** `*ppFont = Entry.pFont`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L913) **return_statement** `return S_OK;`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L920) **assignment_expression** `hr = D3DXCreateFontIndirectW( pDevice, pDesc, ppFont )`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L920) **call_expression** `D3DXCreateFontIndirectW( pDevice, pDesc, ppFont )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L921) **call_expression** `FAILED( hr )`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L921) **if_statement** `if( FAILED( hr ) )`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L922) **return_statement** `return hr;`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L925) **assignment_expression** `NewEntry = *pDesc`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L925) **cast_expression** `(D3DXFONT_DESCW &)NewEntry = *pDesc`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L926) **assignment_expression** `NewEntry.pFont = *ppFont`
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L927) **call_expression** `NewEntry.pFont->AddRef()`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L929) **call_expression** `m_FontCache.Add( NewEntry )`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L930) **return_statement** `return S_OK;`


### CDXUTResourceCache::CreateEffectFromFile — [L935–969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L935-L969)

`HRESULT CDXUTResourceCache::CreateEffectFromFile( LPDIRECT3DDEVICEQ pDevice, LPCWSTR pSrcFile, const D3DXMACRO *pDefines, LPD3DXINCLUDE pInclude, DWORD Flags, LPD3DXEFFECTPOOL pPool, LPD3DXEFFECT *ppEffect, LPD3DXBUFFER *ppCompilationErrors )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L938) **binary_expression** `i < m_EffectCache.GetSize()`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L938) **call_expression** `m_EffectCache.GetSize()`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L938) **for_statement** `for( int i = 0; i < m_EffectCache.GetSize(); ++i )`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L938) **init_declarator** `i = 0`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L938) **update_expression** `++i`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L940) **init_declarator** `&Entry = m_EffectCache[i]`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L942) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L942) **if_statement** `if( Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.dwFlags == Flags )`
- [L942–943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L942-L943) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile )`
- [L942–944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L942-L944) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_FILE && !lstrcmpW( Entry.wszSource, pSrcFile ) && Entry.dwFlags == Flags`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L943) **call_expression** `lstrcmpW( Entry.wszSource, pSrcFile )`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L943) **unary_expression** `!lstrcmpW( Entry.wszSource, pSrcFile )`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L944) **binary_expression** `Entry.dwFlags == Flags`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L947) **assignment_expression** `*ppEffect = Entry.pEffect`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L948) **call_expression** `(*ppEffect)->AddRef()`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L949) **return_statement** `return S_OK;`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L956) **assignment_expression** `hr = D3DXCreateEffectFromFileW( pDevice, pSrcFile, pDefines, pInclude, Flags, pPool, ppEffect, ppCompilationErrors )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L956) **call_expression** `D3DXCreateEffectFromFileW( pDevice, pSrcFile, pDefines, pInclude, Flags, pPool, ppEffect, ppCompilationErrors )`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L957) **call_expression** `FAILED( hr )`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L957) **if_statement** `if( FAILED( hr ) )`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L958) **return_statement** `return hr;`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L961) **assignment_expression** `NewEntry.Location = DXUTCACHE_LOCATION_FILE`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L962) **call_expression** `StringCchCopyW( NewEntry.wszSource, MAX_PATH, pSrcFile )`
- [L963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L963) **assignment_expression** `NewEntry.dwFlags = Flags`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L964) **assignment_expression** `NewEntry.pEffect = *ppEffect`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L965) **call_expression** `NewEntry.pEffect->AddRef()`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L967) **call_expression** `m_EffectCache.Add( NewEntry )`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L968) **return_statement** `return S_OK;`


### CDXUTResourceCache::CreateEffectFromResource — [L973–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L973-L1010)

`HRESULT CDXUTResourceCache::CreateEffectFromResource( LPDIRECT3DDEVICEQ pDevice, HMODULE hSrcModule, LPCWSTR pSrcResource, const D3DXMACRO *pDefines, LPD3DXINCLUDE pInclude, DWORD Flags, LPD3DXEFFECTPOOL pPool, LPD3DXEFFECT *ppEffect, LPD3DXBUFFER *ppCompilationErrors )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L976) **binary_expression** `i < m_EffectCache.GetSize()`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L976) **call_expression** `m_EffectCache.GetSize()`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L976) **for_statement** `for( int i = 0; i < m_EffectCache.GetSize(); ++i )`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L976) **init_declarator** `i = 0`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L976) **update_expression** `++i`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L978) **init_declarator** `&Entry = m_EffectCache[i]`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L980) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L980) **if_statement** `if( Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.dwFlags == Flags )`
- [L980–981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L980-L981) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule`
- [L980–982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L980-L982) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource )`
- [L980–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L980-L983) **binary_expression** `Entry.Location == DXUTCACHE_LOCATION_RESOURCE && Entry.hSrcModule == hSrcModule && !lstrcmpW( Entry.wszSource, pSrcResource ) && Entry.dwFlags == Flags`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L981) **binary_expression** `Entry.hSrcModule == hSrcModule`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L982) **call_expression** `lstrcmpW( Entry.wszSource, pSrcResource )`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L982) **unary_expression** `!lstrcmpW( Entry.wszSource, pSrcResource )`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L983) **binary_expression** `Entry.dwFlags == Flags`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L986) **assignment_expression** `*ppEffect = Entry.pEffect`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L987) **call_expression** `(*ppEffect)->AddRef()`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L988) **return_statement** `return S_OK;`
- [L995–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L995-L996) **assignment_expression** `hr = D3DXCreateEffectFromResourceW( pDevice, hSrcModule, pSrcResource, pDefines, pInclude, Flags, pPool, ppEffect, ppCompilationErrors )`
- [L995–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L995-L996) **call_expression** `D3DXCreateEffectFromResourceW( pDevice, hSrcModule, pSrcResource, pDefines, pInclude, Flags, pPool, ppEffect, ppCompilationErrors )`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L997) **call_expression** `FAILED( hr )`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L997) **if_statement** `if( FAILED( hr ) )`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L998) **return_statement** `return hr;`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1001) **assignment_expression** `NewEntry.Location = DXUTCACHE_LOCATION_RESOURCE`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1002) **assignment_expression** `NewEntry.hSrcModule = hSrcModule`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1003) **call_expression** `StringCchCopyW( NewEntry.wszSource, MAX_PATH, pSrcResource )`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1004) **assignment_expression** `NewEntry.dwFlags = Flags`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1005) **assignment_expression** `NewEntry.pEffect = *ppEffect`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1006) **call_expression** `NewEntry.pEffect->AddRef()`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1008) **call_expression** `m_EffectCache.Add( NewEntry )`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1009) **return_statement** `return S_OK;`


### CDXUTResourceCache::OnCreateDevice — [L1019–1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1019-L1022)

`HRESULT CDXUTResourceCache::OnCreateDevice( IDirect3DDevice9 *pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1021) **return_statement** `return S_OK;`


### CDXUTResourceCache::OnResetDevice — [L1026–1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1026-L1036)

`HRESULT CDXUTResourceCache::OnResetDevice( IDirect3DDevice9 *pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1029) **binary_expression** `i < m_EffectCache.GetSize()`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1029) **call_expression** `m_EffectCache.GetSize()`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1029) **for_statement** `for( int i = 0; i < m_EffectCache.GetSize(); ++i )`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1029) **init_declarator** `i = 0`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1029) **update_expression** `++i`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1030) **call_expression** `m_EffectCache[i].pEffect->OnResetDevice()`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1031) **binary_expression** `i < m_FontCache.GetSize()`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1031) **call_expression** `m_FontCache.GetSize()`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1031) **for_statement** `for( int i = 0; i < m_FontCache.GetSize(); ++i )`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1031) **init_declarator** `i = 0`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1031) **update_expression** `++i`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1032) **call_expression** `m_FontCache[i].pFont->OnResetDevice()`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1035) **return_statement** `return S_OK;`


### CDXUTResourceCache::OnLostDevice — [L1040–1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1040-L1057)

`HRESULT CDXUTResourceCache::OnLostDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1043) **binary_expression** `i < m_EffectCache.GetSize()`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1043) **call_expression** `m_EffectCache.GetSize()`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1043) **for_statement** `for( int i = 0; i < m_EffectCache.GetSize(); ++i )`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1043) **init_declarator** `i = 0`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1043) **update_expression** `++i`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1044) **call_expression** `m_EffectCache[i].pEffect->OnLostDevice()`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1045) **binary_expression** `i < m_FontCache.GetSize()`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1045) **call_expression** `m_FontCache.GetSize()`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1045) **for_statement** `for( int i = 0; i < m_FontCache.GetSize(); ++i )`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1045) **init_declarator** `i = 0`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1045) **update_expression** `++i`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1046) **call_expression** `m_FontCache[i].pFont->OnLostDevice()`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1049) **binary_expression** `i >= 0`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1049) **binary_expression** `m_TextureCache.GetSize() - 1`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1049) **call_expression** `m_TextureCache.GetSize()`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1049) **for_statement** `for( int i = m_TextureCache.GetSize() - 1; i >= 0; --i )`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1049) **init_declarator** `i = m_TextureCache.GetSize() - 1`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1049) **update_expression** `--i`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1050) **binary_expression** `m_TextureCache[i].Pool == D3DPOOL_DEFAULT`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1050) **if_statement** `if( m_TextureCache[i].Pool == D3DPOOL_DEFAULT )`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1052) **call_expression** `SAFE_RELEASE( m_TextureCache[i].pTexture )`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1053) **call_expression** `m_TextureCache.Remove( i )`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1056) **return_statement** `return S_OK;`


### CDXUTResourceCache::OnDestroyDevice — [L1061–1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1061-L1081)

`HRESULT CDXUTResourceCache::OnDestroyDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1064) **binary_expression** `i >= 0`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1064) **binary_expression** `m_EffectCache.GetSize() - 1`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1064) **call_expression** `m_EffectCache.GetSize()`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1064) **for_statement** `for( int i = m_EffectCache.GetSize() - 1; i >= 0; --i )`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1064) **init_declarator** `i = m_EffectCache.GetSize() - 1`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1064) **update_expression** `--i`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1066) **call_expression** `SAFE_RELEASE( m_EffectCache[i].pEffect )`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1067) **call_expression** `m_EffectCache.Remove( i )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1069) **binary_expression** `i >= 0`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1069) **binary_expression** `m_FontCache.GetSize() - 1`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1069) **call_expression** `m_FontCache.GetSize()`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1069) **for_statement** `for( int i = m_FontCache.GetSize() - 1; i >= 0; --i )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1069) **init_declarator** `i = m_FontCache.GetSize() - 1`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1069) **update_expression** `--i`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1071) **call_expression** `SAFE_RELEASE( m_FontCache[i].pFont )`
- [L1072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1072) **call_expression** `m_FontCache.Remove( i )`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1074) **binary_expression** `i >= 0`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1074) **binary_expression** `m_TextureCache.GetSize() - 1`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1074) **call_expression** `m_TextureCache.GetSize()`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1074) **for_statement** `for( int i = m_TextureCache.GetSize() - 1; i >= 0; --i )`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1074) **init_declarator** `i = m_TextureCache.GetSize() - 1`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1074) **update_expression** `--i`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1076) **call_expression** `SAFE_RELEASE( m_TextureCache[i].pTexture )`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1077) **call_expression** `m_TextureCache.Remove( i )`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1080) **return_statement** `return S_OK;`


### CD3DArcBall::CD3DArcBall — [L1085–1095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1085-L1095)

`CD3DArcBall::CD3DArcBall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1087) **call_expression** `Reset()`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1088) **assignment_expression** `m_vDownPt = D3DXVECTOR3(0,0,0)`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1088) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1089) **assignment_expression** `m_vCurrentPt = D3DXVECTOR3(0,0,0)`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1089) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1090) **assignment_expression** `m_Offset.x = m_Offset.y = 0`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1090) **assignment_expression** `m_Offset.y = 0`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1093) **call_expression** `GetClientRect( GetForegroundWindow(), &rc )`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1093) **call_expression** `GetForegroundWindow()`
- [L1094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1094) **call_expression** `SetWindow( rc.right, rc.bottom )`


### CD3DArcBall::Reset — [L1102–1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1102-L1112)

`void CD3DArcBall::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1104) **call_expression** `D3DXQuaternionIdentity( &m_qDown )`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1105) **call_expression** `D3DXQuaternionIdentity( &m_qNow )`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1106) **call_expression** `D3DXMatrixIdentity( &m_mRotation )`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1107) **call_expression** `D3DXMatrixIdentity( &m_mTranslation )`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1108) **call_expression** `D3DXMatrixIdentity( &m_mTranslationDelta )`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1109) **assignment_expression** `m_bDrag = FALSE`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1110) **assignment_expression** `m_fRadiusTranslation = 1.0f`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1111) **assignment_expression** `m_fRadius = 1.0f`


### CD3DArcBall::ScreenToVector — [L1118–1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1118-L1138)

`D3DXVECTOR3 CD3DArcBall::ScreenToVector( float fScreenPtX, float fScreenPtY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **binary_expression** `-(fScreenPtX - m_Offset.x - m_nWidth/2) / (m_fRadius*m_nWidth/2)`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **binary_expression** `fScreenPtX - m_Offset.x`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **binary_expression** `fScreenPtX - m_Offset.x - m_nWidth/2`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **binary_expression** `m_fRadius*m_nWidth`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **binary_expression** `m_fRadius*m_nWidth/2`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **binary_expression** `m_nWidth/2`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **init_declarator** `x = -(fScreenPtX - m_Offset.x - m_nWidth/2) / (m_fRadius*m_nWidth/2)`
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1121) **unary_expression** `-(fScreenPtX - m_Offset.x - m_nWidth/2)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **binary_expression** `(fScreenPtY - m_Offset.y - m_nHeight/2) / (m_fRadius*m_nHeight/2)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **binary_expression** `fScreenPtY - m_Offset.y`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **binary_expression** `fScreenPtY - m_Offset.y - m_nHeight/2`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **binary_expression** `m_fRadius*m_nHeight`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **binary_expression** `m_fRadius*m_nHeight/2`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **binary_expression** `m_nHeight/2`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1122) **init_declarator** `y = (fScreenPtY - m_Offset.y - m_nHeight/2) / (m_fRadius*m_nHeight/2)`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1124) **init_declarator** `z = 0.0f`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1125) **binary_expression** `x*x`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1125) **binary_expression** `x*x + y*y`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1125) **binary_expression** `y*y`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1125) **init_declarator** `mag = x*x + y*y`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1127) **binary_expression** `mag > 1.0f`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1127) **if_statement** `if( mag > 1.0f )`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1129) **binary_expression** `1.0f/sqrtf(mag)`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1129) **call_expression** `sqrtf(mag)`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1129) **init_declarator** `scale = 1.0f/sqrtf(mag)`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1130) **assignment_expression** `x *= scale`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1131) **assignment_expression** `y *= scale`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1134) **assignment_expression** `z = sqrtf( 1.0f - mag )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1134) **binary_expression** `1.0f - mag`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1134) **call_expression** `sqrtf( 1.0f - mag )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1137) **call_expression** `D3DXVECTOR3( x, y, z )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1137) **return_statement** `return D3DXVECTOR3( x, y, z );`


### CD3DArcBall::QuatFromBallPoints — [L1144–1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1144-L1151)

`D3DXQUATERNION CD3DArcBall::QuatFromBallPoints(const D3DXVECTOR3 &vFrom, const D3DXVECTOR3 &vTo)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1147) **call_expression** `D3DXVec3Dot(&vFrom, &vTo)`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1147) **init_declarator** `fDot = D3DXVec3Dot(&vFrom, &vTo)`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1148) **call_expression** `D3DXVec3Cross(&vPart, &vFrom, &vTo)`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1150) **call_expression** `D3DXQUATERNION(vPart.x, vPart.y, vPart.z, fDot)`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1150) **return_statement** `return D3DXQUATERNION(vPart.x, vPart.y, vPart.z, fDot);`


### CD3DArcBall::OnBegin — [L1157–1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1157-L1170)

`void CD3DArcBall::OnBegin( int nX, int nY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1161) **binary_expression** `nX >= m_Offset.x`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1161) **if_statement** `if( nX >= m_Offset.x && nX < m_Offset.x + m_nWidth && nY >= m_Offset.y && nY < m_Offset.y + m_nHeight )`
- [L1161–1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1161-L1162) **binary_expression** `nX >= m_Offset.x && nX < m_Offset.x + m_nWidth`
- [L1161–1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1161-L1163) **binary_expression** `nX >= m_Offset.x && nX < m_Offset.x + m_nWidth && nY >= m_Offset.y`
- [L1161–1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1161-L1164) **binary_expression** `nX >= m_Offset.x && nX < m_Offset.x + m_nWidth && nY >= m_Offset.y && nY < m_Offset.y + m_nHeight`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1162) **binary_expression** `m_Offset.x + m_nWidth`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1162) **binary_expression** `nX < m_Offset.x + m_nWidth`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1163) **binary_expression** `nY >= m_Offset.y`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1164) **binary_expression** `m_Offset.y + m_nHeight`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1164) **binary_expression** `nY < m_Offset.y + m_nHeight`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1166) **assignment_expression** `m_bDrag = true`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1167) **assignment_expression** `m_qDown = m_qNow`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1168) **assignment_expression** `m_vDownPt = ScreenToVector( (float)nX, (float)nY )`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1168) **call_expression** `ScreenToVector( (float)nX, (float)nY )`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1168) **cast_expression** `(float)nX`
- [L1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1168) **cast_expression** `(float)nY`


### CD3DArcBall::OnMove — [L1176–1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1176-L1183)

`void CD3DArcBall::OnMove( int nX, int nY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1178) **if_statement** `if (m_bDrag)`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1180) **assignment_expression** `m_vCurrentPt = ScreenToVector( (float)nX, (float)nY )`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1180) **call_expression** `ScreenToVector( (float)nX, (float)nY )`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1180) **cast_expression** `(float)nX`
- [L1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1180) **cast_expression** `(float)nY`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1181) **assignment_expression** `m_qNow = m_qDown * QuatFromBallPoints( m_vDownPt, m_vCurrentPt )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1181) **binary_expression** `m_qDown * QuatFromBallPoints( m_vDownPt, m_vCurrentPt )`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1181) **call_expression** `QuatFromBallPoints( m_vDownPt, m_vCurrentPt )`


### CD3DArcBall::OnEnd — [L1189–1192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1189-L1192)

`void CD3DArcBall::OnEnd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1191) **assignment_expression** `m_bDrag = false`


### CD3DArcBall::HandleMessages — [L1200–1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1200-L1264)

`LRESULT CD3DArcBall::HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1203) **call_expression** `LOWORD(lParam)`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1203) **cast_expression** `(short)LOWORD(lParam)`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1203) **init_declarator** `iMouseX = (short)LOWORD(lParam)`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1204) **call_expression** `HIWORD(lParam)`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1204) **cast_expression** `(short)HIWORD(lParam)`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1204) **init_declarator** `iMouseY = (short)HIWORD(lParam)`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1206) **switch_statement** `switch( uMsg )`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1208) **case_statement** `case WM_LBUTTONDOWN`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1209) **case_statement** `case WM_LBUTTONDBLCLK`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1210) **call_expression** `SetCapture( hWnd )`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1211) **call_expression** `OnBegin( iMouseX, iMouseY )`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1212) **return_statement** `return TRUE;`
- [L1214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1214) **case_statement** `case WM_LBUTTONUP`
- [L1215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1215) **call_expression** `ReleaseCapture()`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1216) **call_expression** `OnEnd()`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1217) **return_statement** `return TRUE;`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1219) **case_statement** `case WM_RBUTTONDOWN`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1220) **case_statement** `case WM_RBUTTONDBLCLK`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1221) **case_statement** `case WM_MBUTTONDOWN`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1222) **case_statement** `case WM_MBUTTONDBLCLK`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1223) **call_expression** `SetCapture( hWnd )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1225) **assignment_expression** `m_ptLastMouse.x = iMouseX`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1226) **assignment_expression** `m_ptLastMouse.y = iMouseY`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1227) **return_statement** `return TRUE;`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1229) **case_statement** `case WM_RBUTTONUP`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1230) **case_statement** `case WM_MBUTTONUP`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1231) **call_expression** `ReleaseCapture()`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1232) **return_statement** `return TRUE;`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1234) **case_statement** `case WM_MOUSEMOVE`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1235) **binary_expression** `MK_LBUTTON&wParam`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1235) **if_statement** `if( MK_LBUTTON&wParam )`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1237) **call_expression** `OnMove( iMouseX, iMouseY )`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1239) **binary_expression** `(MK_RBUTTON&wParam) \|\| (MK_MBUTTON&wParam)`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1239) **binary_expression** `MK_MBUTTON&wParam`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1239) **binary_expression** `MK_RBUTTON&wParam`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1239) **if_statement** `if( (MK_RBUTTON&wParam) \|\| (MK_MBUTTON&wParam) )`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1242) **binary_expression** `( m_ptLastMouse.x-iMouseX ) * m_fRadiusTranslation`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1242) **binary_expression** `( m_ptLastMouse.x-iMouseX ) * m_fRadiusTranslation / m_nWidth`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1242) **binary_expression** `m_ptLastMouse.x-iMouseX`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1242) **init_declarator** `fDeltaX = ( m_ptLastMouse.x-iMouseX ) * m_fRadiusTranslation / m_nWidth`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1243) **binary_expression** `( m_ptLastMouse.y-iMouseY ) * m_fRadiusTranslation`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1243) **binary_expression** `( m_ptLastMouse.y-iMouseY ) * m_fRadiusTranslation / m_nHeight`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1243) **binary_expression** `m_ptLastMouse.y-iMouseY`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1243) **init_declarator** `fDeltaY = ( m_ptLastMouse.y-iMouseY ) * m_fRadiusTranslation / m_nHeight`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1245) **binary_expression** `wParam & MK_RBUTTON`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1245) **if_statement** `if( wParam & MK_RBUTTON )`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1247) **binary_expression** `-2*fDeltaX`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1247) **binary_expression** `2*fDeltaY`
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1247) **call_expression** `D3DXMatrixTranslation( &m_mTranslationDelta, -2*fDeltaX, 2*fDeltaY, 0.0f )`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1248) **call_expression** `D3DXMatrixMultiply( &m_mTranslation, &m_mTranslation, &m_mTranslationDelta )`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1252) **binary_expression** `5*fDeltaY`
- [L1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1252) **call_expression** `D3DXMatrixTranslation( &m_mTranslationDelta, 0.0f, 0.0f, 5*fDeltaY )`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1253) **call_expression** `D3DXMatrixMultiply( &m_mTranslation, &m_mTranslation, &m_mTranslationDelta )`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1257) **assignment_expression** `m_ptLastMouse.x = iMouseX`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1258) **assignment_expression** `m_ptLastMouse.y = iMouseY`
- [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1260) **return_statement** `return TRUE;`
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1263) **return_statement** `return FALSE;`


### CBaseCamera::CBaseCamera — [L1272–1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1272-L1319)

`CBaseCamera::CBaseCamera()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1274) **binary_expression** `sizeof(BYTE)*CAM_MAX_KEYS`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1274) **call_expression** `ZeroMemory( m_aKeys, sizeof(BYTE)*CAM_MAX_KEYS )`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1274) **sizeof_expression** `sizeof(BYTE)`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1277) **call_expression** `D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1277) **init_declarator** `vEyePt = D3DXVECTOR3(0.0f,0.0f,0.0f)`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1278) **call_expression** `D3DXVECTOR3(0.0f,0.0f,1.0f)`
- [L1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1278) **init_declarator** `vLookatPt = D3DXVECTOR3(0.0f,0.0f,1.0f)`
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1281) **call_expression** `SetViewParams( &vEyePt, &vLookatPt )`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1284) **binary_expression** `D3DX_PI/4`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1284) **call_expression** `SetProjParams( D3DX_PI/4, 1.0f, 1.0f, 1000.0f )`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1286) **call_expression** `GetCursorPos( &m_ptLastMousePosition )`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1287) **assignment_expression** `m_bMouseLButtonDown = false`
- [L1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1288) **assignment_expression** `m_bMouseMButtonDown = false`
- [L1289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1289) **assignment_expression** `m_bMouseRButtonDown = false`
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1290) **assignment_expression** `m_nCurrentButtonMask = 0`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1291) **assignment_expression** `m_nMouseWheelDelta = 0`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1293) **assignment_expression** `m_fCameraYawAngle = 0.0f`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1294) **assignment_expression** `m_fCameraPitchAngle = 0.0f`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1296) **call_expression** `SetRect( &m_rcDrag, LONG_MIN, LONG_MIN, LONG_MAX, LONG_MAX )`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1297) **assignment_expression** `m_vVelocity = D3DXVECTOR3(0,0,0)`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1297) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1298) **assignment_expression** `m_bMovementDrag = false`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1299) **assignment_expression** `m_vVelocityDrag = D3DXVECTOR3(0,0,0)`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1299) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1300) **assignment_expression** `m_fDragTimer = 0.0f`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1301) **assignment_expression** `m_fTotalDragTimeToZero = 0.25`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1302) **assignment_expression** `m_vRotVelocity = D3DXVECTOR2(0,0)`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1302) **call_expression** `D3DXVECTOR2(0,0)`
- [L1304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1304) **assignment_expression** `m_fRotationScaler = 0.01f`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1305) **assignment_expression** `m_fMoveScaler = 5.0f`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1307) **assignment_expression** `m_bInvertPitch = false`
- [L1308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1308) **assignment_expression** `m_bEnableYAxisMovement = true`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1309) **assignment_expression** `m_bEnablePositionMovement = true`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1311) **assignment_expression** `m_vMouseDelta = D3DXVECTOR2(0,0)`
- [L1311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1311) **call_expression** `D3DXVECTOR2(0,0)`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1312) **assignment_expression** `m_fFramesToSmoothMouseData = 2.0f`
- [L1314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1314) **assignment_expression** `m_bClipToBoundary = false`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1315) **assignment_expression** `m_vMinBoundary = D3DXVECTOR3(-1,-1,-1)`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1315) **call_expression** `D3DXVECTOR3(-1,-1,-1)`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1316) **assignment_expression** `m_vMaxBoundary = D3DXVECTOR3(1,1,1)`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1316) **call_expression** `D3DXVECTOR3(1,1,1)`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1318) **assignment_expression** `m_bResetCursorAfterMove = false`


### CBaseCamera::SetViewParams — [L1325–1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1325-L1348)

`VOID CBaseCamera::SetViewParams( D3DXVECTOR3* pvEyePt, D3DXVECTOR3* pvLookatPt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1327) **binary_expression** `NULL == pvEyePt`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1327) **binary_expression** `NULL == pvEyePt \|\| NULL == pvLookatPt`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1327) **binary_expression** `NULL == pvLookatPt`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1327) **if_statement** `if( NULL == pvEyePt \|\| NULL == pvLookatPt )`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1328) **return_statement** `return;`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1330) **assignment_expression** `m_vDefaultEye = m_vEye = *pvEyePt`
- [L1330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1330) **assignment_expression** `m_vEye = *pvEyePt`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1331) **assignment_expression** `m_vDefaultLookAt = m_vLookAt = *pvLookatPt`
- [L1331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1331) **assignment_expression** `m_vLookAt = *pvLookatPt`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1334) **init_declarator** `vUp(0,1,0)`
- [L1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1335) **call_expression** `D3DXMatrixLookAtLH( &m_mView, pvEyePt, pvLookatPt, &vUp )`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1338) **call_expression** `D3DXMatrixInverse( &mInvView, NULL, &m_mView )`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1343) **cast_expression** `(D3DXVECTOR3*) &mInvView._31`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1343) **init_declarator** `* pZBasis = (D3DXVECTOR3*) &mInvView._31`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1345) **assignment_expression** `m_fCameraYawAngle = atan2f( pZBasis->x, pZBasis->z )`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1345) **call_expression** `atan2f( pZBasis->x, pZBasis->z )`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1346) **binary_expression** `pZBasis->x*pZBasis->x`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1346) **binary_expression** `pZBasis->z*pZBasis->z`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1346) **binary_expression** `pZBasis->z*pZBasis->z + pZBasis->x*pZBasis->x`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1346) **call_expression** `sqrtf(pZBasis->z*pZBasis->z + pZBasis->x*pZBasis->x)`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1346) **init_declarator** `fLen = sqrtf(pZBasis->z*pZBasis->z + pZBasis->x*pZBasis->x)`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1347) **assignment_expression** `m_fCameraPitchAngle = -atan2f( pZBasis->y, fLen )`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1347) **call_expression** `atan2f( pZBasis->y, fLen )`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1347) **unary_expression** `-atan2f( pZBasis->y, fLen )`


### CBaseCamera::SetProjParams — [L1356–1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1356-L1366)

`VOID CBaseCamera::SetProjParams( FLOAT fFOV, FLOAT fAspect, FLOAT fNearPlane, FLOAT fFarPlane )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1360) **assignment_expression** `m_fFOV = fFOV`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1361) **assignment_expression** `m_fAspect = fAspect`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1362) **assignment_expression** `m_fNearPlane = fNearPlane`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1363) **assignment_expression** `m_fFarPlane = fFarPlane`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1365) **call_expression** `D3DXMatrixPerspectiveFovLH( &m_mProj, fFOV, fAspect, fNearPlane, fFarPlane )`


### CBaseCamera::HandleMessages — [L1374–1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1374-L1456)

`LRESULT CBaseCamera::HandleMessages( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1376) **call_expression** `UNREFERENCED_PARAMETER( hWnd )`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1377) **call_expression** `UNREFERENCED_PARAMETER( lParam )`
- [L1379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1379) **switch_statement** `switch( uMsg )`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1381) **case_statement** `case WM_KEYDOWN`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1386) **call_expression** `MapKey( (UINT)wParam )`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1386) **cast_expression** `(UINT)wParam`
- [L1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1386) **init_declarator** `mappedKey = MapKey( (UINT)wParam )`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1387) **binary_expression** `mappedKey != CAM_UNKNOWN`
- [L1387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1387) **if_statement** `if( mappedKey != CAM_UNKNOWN )`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1389) **binary_expression** `FALSE == IsKeyDown(m_aKeys[mappedKey])`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1389) **call_expression** `IsKeyDown(m_aKeys[mappedKey])`
- [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1389) **if_statement** `if( FALSE == IsKeyDown(m_aKeys[mappedKey]) )`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1390) **assignment_expression** `m_aKeys[ mappedKey ] = KEY_WAS_DOWN_MASK \| KEY_IS_DOWN_MASK`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1390) **binary_expression** `KEY_WAS_DOWN_MASK \| KEY_IS_DOWN_MASK`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1392) **break_statement** `break;`
- [L1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1395) **case_statement** `case WM_KEYUP`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1399) **call_expression** `MapKey( (UINT)wParam )`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1399) **cast_expression** `(UINT)wParam`
- [L1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1399) **init_declarator** `mappedKey = MapKey( (UINT)wParam )`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1400) **binary_expression** `(DWORD)mappedKey < 8`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1400) **binary_expression** `mappedKey != CAM_UNKNOWN`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1400) **binary_expression** `mappedKey != CAM_UNKNOWN && (DWORD)mappedKey < 8`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1400) **cast_expression** `(DWORD)mappedKey`
- [L1400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1400) **if_statement** `if( mappedKey != CAM_UNKNOWN && (DWORD)mappedKey < 8 )`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1401) **assignment_expression** `m_aKeys[ mappedKey ] &= ~KEY_IS_DOWN_MASK`
- [L1401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1401) **unary_expression** `~KEY_IS_DOWN_MASK`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1402) **break_statement** `break;`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1405) **case_statement** `case WM_RBUTTONDOWN`
- [L1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1406) **case_statement** `case WM_MBUTTONDOWN`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1407) **case_statement** `case WM_LBUTTONDOWN`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1408) **case_statement** `case WM_RBUTTONDBLCLK`
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1409) **case_statement** `case WM_MBUTTONDBLCLK`
- [L1410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1410) **case_statement** `case WM_LBUTTONDBLCLK`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1413) **call_expression** `HIWORD(lParam)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1413) **call_expression** `LOWORD(lParam)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1413) **cast_expression** `(short)HIWORD(lParam)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1413) **cast_expression** `(short)LOWORD(lParam)`
- [L1413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1413) **init_declarator** `ptCursor = { (short)LOWORD(lParam), (short)HIWORD(lParam) }`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1416) **binary_expression** `( uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && PtInRect( &m_rcDrag, ptCursor )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1416) **binary_expression** `uMsg == WM_LBUTTONDBLCLK`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1416) **binary_expression** `uMsg == WM_LBUTTONDOWN`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1416) **binary_expression** `uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1416) **call_expression** `PtInRect( &m_rcDrag, ptCursor )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1416) **if_statement** `if( ( uMsg == WM_LBUTTONDOWN \|\| uMsg == WM_LBUTTONDBLCLK ) && PtInRect( &m_rcDrag, ptCursor ) )`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1417) **assignment_expression** `m_bMouseLButtonDown = true`
- [L1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1417) **assignment_expression** `m_nCurrentButtonMask \|= MOUSE_LEFT_BUTTON`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1418) **binary_expression** `( uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && PtInRect( &m_rcDrag, ptCursor )`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1418) **binary_expression** `uMsg == WM_MBUTTONDBLCLK`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1418) **binary_expression** `uMsg == WM_MBUTTONDOWN`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1418) **binary_expression** `uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1418) **call_expression** `PtInRect( &m_rcDrag, ptCursor )`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1418) **if_statement** `if( ( uMsg == WM_MBUTTONDOWN \|\| uMsg == WM_MBUTTONDBLCLK ) && PtInRect( &m_rcDrag, ptCursor ) )`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1419) **assignment_expression** `m_bMouseMButtonDown = true`
- [L1419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1419) **assignment_expression** `m_nCurrentButtonMask \|= MOUSE_MIDDLE_BUTTON`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1420) **binary_expression** `( uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && PtInRect( &m_rcDrag, ptCursor )`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1420) **binary_expression** `uMsg == WM_RBUTTONDBLCLK`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1420) **binary_expression** `uMsg == WM_RBUTTONDOWN`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1420) **binary_expression** `uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1420) **call_expression** `PtInRect( &m_rcDrag, ptCursor )`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1420) **if_statement** `if( ( uMsg == WM_RBUTTONDOWN \|\| uMsg == WM_RBUTTONDBLCLK ) && PtInRect( &m_rcDrag, ptCursor ) )`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1421) **assignment_expression** `m_bMouseRButtonDown = true`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1421) **assignment_expression** `m_nCurrentButtonMask \|= MOUSE_RIGHT_BUTTON`
- [L1425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1425) **call_expression** `SetCapture(hWnd)`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1426) **call_expression** `GetCursorPos( &m_ptLastMousePosition )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1427) **return_statement** `return TRUE;`
- [L1430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1430) **case_statement** `case WM_RBUTTONUP`
- [L1431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1431) **case_statement** `case WM_MBUTTONUP`
- [L1432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1432) **case_statement** `case WM_LBUTTONUP`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1435) **assignment_expression** `m_bMouseLButtonDown = false`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1435) **assignment_expression** `m_nCurrentButtonMask &= ~MOUSE_LEFT_BUTTON`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1435) **binary_expression** `uMsg == WM_LBUTTONUP`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1435) **if_statement** `if( uMsg == WM_LBUTTONUP )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1435) **unary_expression** `~MOUSE_LEFT_BUTTON`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1436) **assignment_expression** `m_bMouseMButtonDown = false`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1436) **assignment_expression** `m_nCurrentButtonMask &= ~MOUSE_MIDDLE_BUTTON`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1436) **binary_expression** `uMsg == WM_MBUTTONUP`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1436) **if_statement** `if( uMsg == WM_MBUTTONUP )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1436) **unary_expression** `~MOUSE_MIDDLE_BUTTON`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1437) **assignment_expression** `m_bMouseRButtonDown = false`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1437) **assignment_expression** `m_nCurrentButtonMask &= ~MOUSE_RIGHT_BUTTON`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1437) **binary_expression** `uMsg == WM_RBUTTONUP`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1437) **if_statement** `if( uMsg == WM_RBUTTONUP )`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1437) **unary_expression** `~MOUSE_RIGHT_BUTTON`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1440) **if_statement** `if( !m_bMouseLButtonDown && !m_bMouseRButtonDown && !m_bMouseMButtonDown )`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1440) **unary_expression** `!m_bMouseLButtonDown`
- [L1440–1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1440-L1441) **binary_expression** `!m_bMouseLButtonDown && !m_bMouseRButtonDown`
- [L1440–1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1440-L1442) **binary_expression** `!m_bMouseLButtonDown && !m_bMouseRButtonDown && !m_bMouseMButtonDown`
- [L1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1441) **unary_expression** `!m_bMouseRButtonDown`
- [L1442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1442) **unary_expression** `!m_bMouseMButtonDown`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1444) **call_expression** `ReleaseCapture()`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1446) **break_statement** `break;`
- [L1449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1449) **case_statement** `case WM_MOUSEWHEEL`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1451) **assignment_expression** `m_nMouseWheelDelta = (short)HIWORD(wParam) / 120`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1451) **binary_expression** `(short)HIWORD(wParam) / 120`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1451) **call_expression** `HIWORD(wParam)`
- [L1451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1451) **cast_expression** `(short)HIWORD(wParam)`
- [L1452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1452) **break_statement** `break;`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1455) **return_statement** `return FALSE;`


### CBaseCamera::UpdateMouseDelta — [L1464–1505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1464-L1505)

`void CBaseCamera::UpdateMouseDelta( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1466) **call_expression** `UNREFERENCED_PARAMETER( fElapsedTime )`
- [L1472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1472) **call_expression** `GetCursorPos( &ptCurMousePos )`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1475) **assignment_expression** `ptCurMouseDelta.x = ptCurMousePos.x - m_ptLastMousePosition.x`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1475) **binary_expression** `ptCurMousePos.x - m_ptLastMousePosition.x`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1476) **assignment_expression** `ptCurMouseDelta.y = ptCurMousePos.y - m_ptLastMousePosition.y`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1476) **binary_expression** `ptCurMousePos.y - m_ptLastMousePosition.y`
- [L1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1479) **assignment_expression** `m_ptLastMousePosition = ptCurMousePos`
- [L1481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1481) **if_statement** `if( m_bResetCursorAfterMove )`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1490) **call_expression** `GetDesktopWindow()`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1490) **call_expression** `GetWindowRect( GetDesktopWindow(), &rcDesktop )`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1491) **assignment_expression** `ptCenter.x = (rcDesktop.right - rcDesktop.left) / 2`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1491) **binary_expression** `(rcDesktop.right - rcDesktop.left) / 2`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1491) **binary_expression** `rcDesktop.right - rcDesktop.left`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1492) **assignment_expression** `ptCenter.y = (rcDesktop.bottom - rcDesktop.top) / 2`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1492) **binary_expression** `(rcDesktop.bottom - rcDesktop.top) / 2`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1492) **binary_expression** `rcDesktop.bottom - rcDesktop.top`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1493) **call_expression** `SetCursorPos( ptCenter.x, ptCenter.y )`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1494) **assignment_expression** `m_ptLastMousePosition = ptCenter`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1499) **binary_expression** `1.0f / m_fFramesToSmoothMouseData`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1499) **init_declarator** `fPercentOfNew = 1.0f / m_fFramesToSmoothMouseData`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1500) **binary_expression** `1.0f - fPercentOfNew`
- [L1500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1500) **init_declarator** `fPercentOfOld = 1.0f - fPercentOfNew`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1501) **assignment_expression** `m_vMouseDelta.x = m_vMouseDelta.x*fPercentOfOld + ptCurMouseDelta.x*fPercentOfNew`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1501) **binary_expression** `m_vMouseDelta.x*fPercentOfOld`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1501) **binary_expression** `m_vMouseDelta.x*fPercentOfOld + ptCurMouseDelta.x*fPercentOfNew`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1501) **binary_expression** `ptCurMouseDelta.x*fPercentOfNew`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1502) **assignment_expression** `m_vMouseDelta.y = m_vMouseDelta.y*fPercentOfOld + ptCurMouseDelta.y*fPercentOfNew`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1502) **binary_expression** `m_vMouseDelta.y*fPercentOfOld`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1502) **binary_expression** `m_vMouseDelta.y*fPercentOfOld + ptCurMouseDelta.y*fPercentOfNew`
- [L1502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1502) **binary_expression** `ptCurMouseDelta.y*fPercentOfNew`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1504) **assignment_expression** `m_vRotVelocity = m_vMouseDelta * m_fRotationScaler`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1504) **binary_expression** `m_vMouseDelta * m_fRotationScaler`


### CBaseCamera::UpdateVelocity — [L1513–1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1513-L1579)

`void CBaseCamera::UpdateVelocity( float fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1516) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1516) **init_declarator** `vAccel = D3DXVECTOR3(0,0,0)`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1518) **if_statement** `if( m_bEnablePositionMovement )`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1521) **call_expression** `IsKeyDown(m_aKeys[CAM_MOVE_FORWARD])`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1521) **if_statement** `if( IsKeyDown(m_aKeys[CAM_MOVE_FORWARD]) )`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1522) **assignment_expression** `vAccel.z += 1.0f`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1523) **call_expression** `IsKeyDown(m_aKeys[CAM_MOVE_BACKWARD])`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1523) **if_statement** `if( IsKeyDown(m_aKeys[CAM_MOVE_BACKWARD]) )`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1524) **assignment_expression** `vAccel.z -= 1.0f`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1525) **if_statement** `if( m_bEnableYAxisMovement )`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1527) **call_expression** `IsKeyDown(m_aKeys[CAM_MOVE_UP])`
- [L1527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1527) **if_statement** `if( IsKeyDown(m_aKeys[CAM_MOVE_UP]) )`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1528) **assignment_expression** `vAccel.y += 1.0f`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1529) **call_expression** `IsKeyDown(m_aKeys[CAM_MOVE_DOWN])`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1529) **if_statement** `if( IsKeyDown(m_aKeys[CAM_MOVE_DOWN]) )`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1530) **assignment_expression** `vAccel.y -= 1.0f`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1532) **call_expression** `IsKeyDown(m_aKeys[CAM_STRAFE_RIGHT])`
- [L1532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1532) **if_statement** `if( IsKeyDown(m_aKeys[CAM_STRAFE_RIGHT]) )`
- [L1533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1533) **assignment_expression** `vAccel.x += 1.0f`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1534) **call_expression** `IsKeyDown(m_aKeys[CAM_STRAFE_LEFT])`
- [L1534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1534) **if_statement** `if( IsKeyDown(m_aKeys[CAM_STRAFE_LEFT]) )`
- [L1535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1535) **assignment_expression** `vAccel.x -= 1.0f`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1540) **call_expression** `D3DXVec3Normalize( &vAccel, &vAccel )`
- [L1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1543) **assignment_expression** `vAccel *= m_fMoveScaler`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1545) **if_statement** `if( m_bMovementDrag )`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1548) **binary_expression** `D3DXVec3LengthSq( &vAccel ) > 0`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1548) **call_expression** `D3DXVec3LengthSq( &vAccel )`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1548) **if_statement** `if( D3DXVec3LengthSq( &vAccel ) > 0 )`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1554) **assignment_expression** `m_vVelocity = vAccel`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1555) **assignment_expression** `m_fDragTimer = m_fTotalDragTimeToZero`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1556) **assignment_expression** `m_vVelocityDrag = vAccel / m_fDragTimer`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1556) **binary_expression** `vAccel / m_fDragTimer`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1561) **binary_expression** `m_fDragTimer > 0`
- [L1561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1561) **if_statement** `if( m_fDragTimer > 0 )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1564) **assignment_expression** `m_vVelocity -= m_vVelocityDrag * fElapsedTime`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1564) **binary_expression** `m_vVelocityDrag * fElapsedTime`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1565) **assignment_expression** `m_fDragTimer -= fElapsedTime`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1570) **assignment_expression** `m_vVelocity = D3DXVECTOR3(0,0,0)`
- [L1570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1570) **call_expression** `D3DXVECTOR3(0,0,0)`
- [L1577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1577) **assignment_expression** `m_vVelocity = vAccel`


### CBaseCamera::ConstrainToBoundary — [L1587–1597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1587-L1597)

`void CBaseCamera::ConstrainToBoundary( D3DXVECTOR3* pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1590) **assignment_expression** `pV->x = __max(pV->x, m_vMinBoundary.x)`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1590) **call_expression** `__max(pV->x, m_vMinBoundary.x)`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1591) **assignment_expression** `pV->y = __max(pV->y, m_vMinBoundary.y)`
- [L1591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1591) **call_expression** `__max(pV->y, m_vMinBoundary.y)`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1592) **assignment_expression** `pV->z = __max(pV->z, m_vMinBoundary.z)`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1592) **call_expression** `__max(pV->z, m_vMinBoundary.z)`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1594) **assignment_expression** `pV->x = __min(pV->x, m_vMaxBoundary.x)`
- [L1594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1594) **call_expression** `__min(pV->x, m_vMaxBoundary.x)`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1595) **assignment_expression** `pV->y = __min(pV->y, m_vMaxBoundary.y)`
- [L1595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1595) **call_expression** `__min(pV->y, m_vMaxBoundary.y)`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1596) **assignment_expression** `pV->z = __min(pV->z, m_vMaxBoundary.z)`
- [L1596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1596) **call_expression** `__min(pV->z, m_vMaxBoundary.z)`


### CBaseCamera::MapKey — [L1605–1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1605-L1637)

`D3DUtil_CameraKeys CBaseCamera::MapKey( UINT nKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1609) **switch_statement** `switch( nKey )`
- [L1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1611) **case_statement** `case VK_CONTROL`
- [L1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1611) **return_statement** `return CAM_CONTROLDOWN;`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1612) **case_statement** `case VK_LEFT`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1612) **return_statement** `return CAM_STRAFE_LEFT;`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1613) **case_statement** `case VK_RIGHT`
- [L1613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1613) **return_statement** `return CAM_STRAFE_RIGHT;`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1614) **case_statement** `case VK_UP`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1614) **return_statement** `return CAM_MOVE_FORWARD;`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1615) **case_statement** `case VK_DOWN`
- [L1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1615) **return_statement** `return CAM_MOVE_BACKWARD;`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1616) **case_statement** `case VK_PRIOR`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1616) **return_statement** `return CAM_MOVE_UP;`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1617) **case_statement** `case VK_NEXT`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1617) **return_statement** `return CAM_MOVE_DOWN;`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1619) **case_statement** `case "<string>"`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1619) **return_statement** `return CAM_STRAFE_LEFT;`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1620) **case_statement** `case "<string>"`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1620) **return_statement** `return CAM_STRAFE_RIGHT;`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1621) **case_statement** `case "<string>"`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1621) **return_statement** `return CAM_MOVE_FORWARD;`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1622) **case_statement** `case "<string>"`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1622) **return_statement** `return CAM_MOVE_BACKWARD;`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1623) **case_statement** `case "<string>"`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1623) **return_statement** `return CAM_MOVE_DOWN;`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1624) **case_statement** `case "<string>"`
- [L1624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1624) **return_statement** `return CAM_MOVE_UP;`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1626) **case_statement** `case VK_NUMPAD4`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1626) **return_statement** `return CAM_STRAFE_LEFT;`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1627) **case_statement** `case VK_NUMPAD6`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1627) **return_statement** `return CAM_STRAFE_RIGHT;`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1628) **case_statement** `case VK_NUMPAD8`
- [L1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1628) **return_statement** `return CAM_MOVE_FORWARD;`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1629) **case_statement** `case VK_NUMPAD2`
- [L1629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1629) **return_statement** `return CAM_MOVE_BACKWARD;`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1630) **case_statement** `case VK_NUMPAD9`
- [L1630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1630) **return_statement** `return CAM_MOVE_UP;`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1631) **case_statement** `case VK_NUMPAD3`
- [L1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1631) **return_statement** `return CAM_MOVE_DOWN;`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1633) **case_statement** `case VK_HOME`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1633) **return_statement** `return CAM_RESET;`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1636) **return_statement** `return CAM_UNKNOWN;`


### CBaseCamera::Reset — [L1645–1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1645-L1648)

`VOID CBaseCamera::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1647) **call_expression** `SetViewParams( &m_vDefaultEye, &m_vDefaultLookAt )`


### CFirstPersonCamera::CFirstPersonCamera — [L1656–1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1656-L1659)

`CFirstPersonCamera::CFirstPersonCamera() : m_nActiveButtonMask( 0x07 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CFirstPersonCamera::FrameMove — [L1667–1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1667-L1737)

`VOID CFirstPersonCamera::FrameMove( FLOAT fElapsedTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1669) **call_expression** `DXUTGetGlobalTimer()`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1669) **call_expression** `DXUTGetGlobalTimer()->IsStopped()`
- [L1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1669) **if_statement** `if( DXUTGetGlobalTimer()->IsStopped() )`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1670) **assignment_expression** `fElapsedTime = 1.0f / DXUTGetFPS()`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1670) **binary_expression** `1.0f / DXUTGetFPS()`
- [L1670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1670) **call_expression** `DXUTGetFPS()`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1672) **call_expression** `IsKeyDown(m_aKeys[CAM_RESET])`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp#L1672) **if_statement** `if( IsKeyDown(m_aKeys[CAM_RESET]) )`
