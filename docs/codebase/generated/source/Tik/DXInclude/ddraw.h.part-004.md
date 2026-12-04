# RanSource/Tik/DXInclude/ddraw.h — part 4

[Back to file index](ddraw.h.md)

- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1923) `#define IDirectDrawSurface4_PageLock(p,a) (p)->lpVtbl->PageLock(p,a)`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1924) `#define IDirectDrawSurface4_PageUnlock(p,a) (p)->lpVtbl->PageUnlock(p,a)`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1925) `#define IDirectDrawSurface4_SetSurfaceDesc(p,a,b) (p)->lpVtbl->SetSurfaceDesc(p,a,b)`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1926) `#define IDirectDrawSurface4_SetPrivateData(p,a,b,c,d) (p)->lpVtbl->SetPrivateData(p,a,b,c,d)`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1927) `#define IDirectDrawSurface4_GetPrivateData(p,a,b,c) (p)->lpVtbl->GetPrivateData(p,a,b,c)`
- [L1928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1928) `#define IDirectDrawSurface4_FreePrivateData(p,a) (p)->lpVtbl->FreePrivateData(p,a)`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1929) `#define IDirectDrawSurface4_GetUniquenessValue(p, a) (p)->lpVtbl->GetUniquenessValue(p, a)`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1930) `#define IDirectDrawSurface4_ChangeUniquenessValue(p) (p)->lpVtbl->ChangeUniquenessValue(p)`
- [L1931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1931) `#else`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1932) `#define IDirectDrawSurface4_QueryInterface(p,a,b) (p)->QueryInterface(a,b)`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1933) `#define IDirectDrawSurface4_AddRef(p) (p)->AddRef()`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1934) `#define IDirectDrawSurface4_Release(p) (p)->Release()`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1935) `#define IDirectDrawSurface4_AddAttachedSurface(p,a) (p)->AddAttachedSurface(a)`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1936) `#define IDirectDrawSurface4_AddOverlayDirtyRect(p,a) (p)->AddOverlayDirtyRect(a)`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1937) `#define IDirectDrawSurface4_Blt(p,a,b,c,d,e) (p)->Blt(a,b,c,d,e)`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1938) `#define IDirectDrawSurface4_BltBatch(p,a,b,c) (p)->BltBatch(a,b,c)`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1939) `#define IDirectDrawSurface4_BltFast(p,a,b,c,d,e) (p)->BltFast(a,b,c,d,e)`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1940) `#define IDirectDrawSurface4_DeleteAttachedSurface(p,a,b) (p)->DeleteAttachedSurface(a,b)`
- [L1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1941) `#define IDirectDrawSurface4_EnumAttachedSurfaces(p,a,b) (p)->EnumAttachedSurfaces(a,b)`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1942) `#define IDirectDrawSurface4_EnumOverlayZOrders(p,a,b,c) (p)->EnumOverlayZOrders(a,b,c)`
- [L1943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1943) `#define IDirectDrawSurface4_Flip(p,a,b) (p)->Flip(a,b)`
- [L1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1944) `#define IDirectDrawSurface4_GetAttachedSurface(p,a,b) (p)->GetAttachedSurface(a,b)`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1945) `#define IDirectDrawSurface4_GetBltStatus(p,a) (p)->GetBltStatus(a)`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1946) `#define IDirectDrawSurface4_GetCaps(p,b) (p)->GetCaps(b)`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1947) `#define IDirectDrawSurface4_GetClipper(p,a) (p)->GetClipper(a)`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1948) `#define IDirectDrawSurface4_GetColorKey(p,a,b) (p)->GetColorKey(a,b)`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1949) `#define IDirectDrawSurface4_GetDC(p,a) (p)->GetDC(a)`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1950) `#define IDirectDrawSurface4_GetFlipStatus(p,a) (p)->GetFlipStatus(a)`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1951) `#define IDirectDrawSurface4_GetOverlayPosition(p,a,b) (p)->GetOverlayPosition(a,b)`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1952) `#define IDirectDrawSurface4_GetPalette(p,a) (p)->GetPalette(a)`
- [L1953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1953) `#define IDirectDrawSurface4_GetPixelFormat(p,a) (p)->GetPixelFormat(a)`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1954) `#define IDirectDrawSurface4_GetSurfaceDesc(p,a) (p)->GetSurfaceDesc(a)`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1955) `#define IDirectDrawSurface4_Initialize(p,a,b) (p)->Initialize(a,b)`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1956) `#define IDirectDrawSurface4_IsLost(p) (p)->IsLost()`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1957) `#define IDirectDrawSurface4_Lock(p,a,b,c,d) (p)->Lock(a,b,c,d)`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1958) `#define IDirectDrawSurface4_ReleaseDC(p,a) (p)->ReleaseDC(a)`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1959) `#define IDirectDrawSurface4_Restore(p) (p)->Restore()`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1960) `#define IDirectDrawSurface4_SetClipper(p,a) (p)->SetClipper(a)`
- [L1961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1961) `#define IDirectDrawSurface4_SetColorKey(p,a,b) (p)->SetColorKey(a,b)`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1962) `#define IDirectDrawSurface4_SetOverlayPosition(p,a,b) (p)->SetOverlayPosition(a,b)`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1963) `#define IDirectDrawSurface4_SetPalette(p,a) (p)->SetPalette(a)`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1964) `#define IDirectDrawSurface4_Unlock(p,b) (p)->Unlock(b)`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1965) `#define IDirectDrawSurface4_UpdateOverlay(p,a,b,c,d,e) (p)->UpdateOverlay(a,b,c,d,e)`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1966) `#define IDirectDrawSurface4_UpdateOverlayDisplay(p,a) (p)->UpdateOverlayDisplay(a)`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1967) `#define IDirectDrawSurface4_UpdateOverlayZOrder(p,a,b) (p)->UpdateOverlayZOrder(a,b)`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1968) `#define IDirectDrawSurface4_GetDDInterface(p,a) (p)->GetDDInterface(a)`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1969) `#define IDirectDrawSurface4_PageLock(p,a) (p)->PageLock(a)`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1970) `#define IDirectDrawSurface4_PageUnlock(p,a) (p)->PageUnlock(a)`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1971) `#define IDirectDrawSurface4_SetSurfaceDesc(p,a,b) (p)->SetSurfaceDesc(a,b)`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1972) `#define IDirectDrawSurface4_SetPrivateData(p,a,b,c,d) (p)->SetPrivateData(a,b,c,d)`
- [L1973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1973) `#define IDirectDrawSurface4_GetPrivateData(p,a,b,c) (p)->GetPrivateData(a,b,c)`
- [L1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1974) `#define IDirectDrawSurface4_FreePrivateData(p,a) (p)->FreePrivateData(a)`
- [L1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1975) `#define IDirectDrawSurface4_GetUniquenessValue(p, a) (p)->GetUniquenessValue(a)`
- [L1976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1976) `#define IDirectDrawSurface4_ChangeUniquenessValue(p) (p)->ChangeUniquenessValue()`
- [L1977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1977) `#endif`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1982) `#undef INTERFACE`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1983) `#define INTERFACE IDirectDrawSurface7`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2043) `#if !defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L2044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2044) `#define IDirectDrawSurface7_QueryInterface(p,a,b) (p)->lpVtbl->QueryInterface(p,a,b)`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2045) `#define IDirectDrawSurface7_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2046) `#define IDirectDrawSurface7_Release(p) (p)->lpVtbl->Release(p)`
- [L2047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2047) `#define IDirectDrawSurface7_AddAttachedSurface(p,a) (p)->lpVtbl->AddAttachedSurface(p,a)`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2048) `#define IDirectDrawSurface7_AddOverlayDirtyRect(p,a) (p)->lpVtbl->AddOverlayDirtyRect(p,a)`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2049) `#define IDirectDrawSurface7_Blt(p,a,b,c,d,e) (p)->lpVtbl->Blt(p,a,b,c,d,e)`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2050) `#define IDirectDrawSurface7_BltBatch(p,a,b,c) (p)->lpVtbl->BltBatch(p,a,b,c)`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2051) `#define IDirectDrawSurface7_BltFast(p,a,b,c,d,e) (p)->lpVtbl->BltFast(p,a,b,c,d,e)`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2052) `#define IDirectDrawSurface7_DeleteAttachedSurface(p,a,b) (p)->lpVtbl->DeleteAttachedSurface(p,a,b)`
- [L2053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2053) `#define IDirectDrawSurface7_EnumAttachedSurfaces(p,a,b) (p)->lpVtbl->EnumAttachedSurfaces(p,a,b)`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2054) `#define IDirectDrawSurface7_EnumOverlayZOrders(p,a,b,c) (p)->lpVtbl->EnumOverlayZOrders(p,a,b,c)`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2055) `#define IDirectDrawSurface7_Flip(p,a,b) (p)->lpVtbl->Flip(p,a,b)`
- [L2056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2056) `#define IDirectDrawSurface7_GetAttachedSurface(p,a,b) (p)->lpVtbl->GetAttachedSurface(p,a,b)`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2057) `#define IDirectDrawSurface7_GetBltStatus(p,a) (p)->lpVtbl->GetBltStatus(p,a)`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2058) `#define IDirectDrawSurface7_GetCaps(p,b) (p)->lpVtbl->GetCaps(p,b)`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2059) `#define IDirectDrawSurface7_GetClipper(p,a) (p)->lpVtbl->GetClipper(p,a)`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2060) `#define IDirectDrawSurface7_GetColorKey(p,a,b) (p)->lpVtbl->GetColorKey(p,a,b)`
- [L2061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2061) `#define IDirectDrawSurface7_GetDC(p,a) (p)->lpVtbl->GetDC(p,a)`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2062) `#define IDirectDrawSurface7_GetFlipStatus(p,a) (p)->lpVtbl->GetFlipStatus(p,a)`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2063) `#define IDirectDrawSurface7_GetOverlayPosition(p,a,b) (p)->lpVtbl->GetOverlayPosition(p,a,b)`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2064) `#define IDirectDrawSurface7_GetPalette(p,a) (p)->lpVtbl->GetPalette(p,a)`
- [L2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2065) `#define IDirectDrawSurface7_GetPixelFormat(p,a) (p)->lpVtbl->GetPixelFormat(p,a)`
- [L2066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2066) `#define IDirectDrawSurface7_GetSurfaceDesc(p,a) (p)->lpVtbl->GetSurfaceDesc(p,a)`
- [L2067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2067) `#define IDirectDrawSurface7_Initialize(p,a,b) (p)->lpVtbl->Initialize(p,a,b)`
- [L2068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2068) `#define IDirectDrawSurface7_IsLost(p) (p)->lpVtbl->IsLost(p)`
- [L2069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2069) `#define IDirectDrawSurface7_Lock(p,a,b,c,d) (p)->lpVtbl->Lock(p,a,b,c,d)`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2070) `#define IDirectDrawSurface7_ReleaseDC(p,a) (p)->lpVtbl->ReleaseDC(p,a)`
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2071) `#define IDirectDrawSurface7_Restore(p) (p)->lpVtbl->Restore(p)`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2072) `#define IDirectDrawSurface7_SetClipper(p,a) (p)->lpVtbl->SetClipper(p,a)`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2073) `#define IDirectDrawSurface7_SetColorKey(p,a,b) (p)->lpVtbl->SetColorKey(p,a,b)`
- [L2074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2074) `#define IDirectDrawSurface7_SetOverlayPosition(p,a,b) (p)->lpVtbl->SetOverlayPosition(p,a,b)`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2075) `#define IDirectDrawSurface7_SetPalette(p,a) (p)->lpVtbl->SetPalette(p,a)`
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2076) `#define IDirectDrawSurface7_Unlock(p,b) (p)->lpVtbl->Unlock(p,b)`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2077) `#define IDirectDrawSurface7_UpdateOverlay(p,a,b,c,d,e) (p)->lpVtbl->UpdateOverlay(p,a,b,c,d,e)`
- [L2078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2078) `#define IDirectDrawSurface7_UpdateOverlayDisplay(p,a) (p)->lpVtbl->UpdateOverlayDisplay(p,a)`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2079) `#define IDirectDrawSurface7_UpdateOverlayZOrder(p,a,b) (p)->lpVtbl->UpdateOverlayZOrder(p,a,b)`
- [L2080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2080) `#define IDirectDrawSurface7_GetDDInterface(p,a) (p)->lpVtbl->GetDDInterface(p,a)`
- [L2081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2081) `#define IDirectDrawSurface7_PageLock(p,a) (p)->lpVtbl->PageLock(p,a)`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2082) `#define IDirectDrawSurface7_PageUnlock(p,a) (p)->lpVtbl->PageUnlock(p,a)`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2083) `#define IDirectDrawSurface7_SetSurfaceDesc(p,a,b) (p)->lpVtbl->SetSurfaceDesc(p,a,b)`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2084) `#define IDirectDrawSurface7_SetPrivateData(p,a,b,c,d) (p)->lpVtbl->SetPrivateData(p,a,b,c,d)`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2085) `#define IDirectDrawSurface7_GetPrivateData(p,a,b,c) (p)->lpVtbl->GetPrivateData(p,a,b,c)`
- [L2086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2086) `#define IDirectDrawSurface7_FreePrivateData(p,a) (p)->lpVtbl->FreePrivateData(p,a)`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2087) `#define IDirectDrawSurface7_GetUniquenessValue(p, a) (p)->lpVtbl->GetUniquenessValue(p, a)`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2088) `#define IDirectDrawSurface7_ChangeUniquenessValue(p) (p)->lpVtbl->ChangeUniquenessValue(p)`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2089) `#define IDirectDrawSurface7_SetPriority(p,a) (p)->lpVtbl->SetPriority(p,a)`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2090) `#define IDirectDrawSurface7_GetPriority(p,a) (p)->lpVtbl->GetPriority(p,a)`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2091) `#define IDirectDrawSurface7_SetLOD(p,a) (p)->lpVtbl->SetLOD(p,a)`
- [L2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2092) `#define IDirectDrawSurface7_GetLOD(p,a) (p)->lpVtbl->GetLOD(p,a)`
- [L2093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2093) `#else`
- [L2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2094) `#define IDirectDrawSurface7_QueryInterface(p,a,b) (p)->QueryInterface(a,b)`
- [L2095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2095) `#define IDirectDrawSurface7_AddRef(p) (p)->AddRef()`
- [L2096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2096) `#define IDirectDrawSurface7_Release(p) (p)->Release()`
- [L2097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2097) `#define IDirectDrawSurface7_AddAttachedSurface(p,a) (p)->AddAttachedSurface(a)`
- [L2098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2098) `#define IDirectDrawSurface7_AddOverlayDirtyRect(p,a) (p)->AddOverlayDirtyRect(a)`
- [L2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2099) `#define IDirectDrawSurface7_Blt(p,a,b,c,d,e) (p)->Blt(a,b,c,d,e)`
- [L2100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2100) `#define IDirectDrawSurface7_BltBatch(p,a,b,c) (p)->BltBatch(a,b,c)`
- [L2101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2101) `#define IDirectDrawSurface7_BltFast(p,a,b,c,d,e) (p)->BltFast(a,b,c,d,e)`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2102) `#define IDirectDrawSurface7_DeleteAttachedSurface(p,a,b) (p)->DeleteAttachedSurface(a,b)`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2103) `#define IDirectDrawSurface7_EnumAttachedSurfaces(p,a,b) (p)->EnumAttachedSurfaces(a,b)`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2104) `#define IDirectDrawSurface7_EnumOverlayZOrders(p,a,b,c) (p)->EnumOverlayZOrders(a,b,c)`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2105) `#define IDirectDrawSurface7_Flip(p,a,b) (p)->Flip(a,b)`
- [L2106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2106) `#define IDirectDrawSurface7_GetAttachedSurface(p,a,b) (p)->GetAttachedSurface(a,b)`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2107) `#define IDirectDrawSurface7_GetBltStatus(p,a) (p)->GetBltStatus(a)`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2108) `#define IDirectDrawSurface7_GetCaps(p,b) (p)->GetCaps(b)`
- [L2109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2109) `#define IDirectDrawSurface7_GetClipper(p,a) (p)->GetClipper(a)`
- [L2110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2110) `#define IDirectDrawSurface7_GetColorKey(p,a,b) (p)->GetColorKey(a,b)`
- [L2111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2111) `#define IDirectDrawSurface7_GetDC(p,a) (p)->GetDC(a)`
- [L2112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2112) `#define IDirectDrawSurface7_GetFlipStatus(p,a) (p)->GetFlipStatus(a)`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2113) `#define IDirectDrawSurface7_GetOverlayPosition(p,a,b) (p)->GetOverlayPosition(a,b)`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2114) `#define IDirectDrawSurface7_GetPalette(p,a) (p)->GetPalette(a)`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2115) `#define IDirectDrawSurface7_GetPixelFormat(p,a) (p)->GetPixelFormat(a)`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2116) `#define IDirectDrawSurface7_GetSurfaceDesc(p,a) (p)->GetSurfaceDesc(a)`
- [L2117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2117) `#define IDirectDrawSurface7_Initialize(p,a,b) (p)->Initialize(a,b)`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2118) `#define IDirectDrawSurface7_IsLost(p) (p)->IsLost()`
- [L2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2119) `#define IDirectDrawSurface7_Lock(p,a,b,c,d) (p)->Lock(a,b,c,d)`
- [L2120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2120) `#define IDirectDrawSurface7_ReleaseDC(p,a) (p)->ReleaseDC(a)`
- [L2121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2121) `#define IDirectDrawSurface7_Restore(p) (p)->Restore()`
- [L2122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2122) `#define IDirectDrawSurface7_SetClipper(p,a) (p)->SetClipper(a)`
- [L2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2123) `#define IDirectDrawSurface7_SetColorKey(p,a,b) (p)->SetColorKey(a,b)`
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2124) `#define IDirectDrawSurface7_SetOverlayPosition(p,a,b) (p)->SetOverlayPosition(a,b)`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2125) `#define IDirectDrawSurface7_SetPalette(p,a) (p)->SetPalette(a)`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2126) `#define IDirectDrawSurface7_Unlock(p,b) (p)->Unlock(b)`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2127) `#define IDirectDrawSurface7_UpdateOverlay(p,a,b,c,d,e) (p)->UpdateOverlay(a,b,c,d,e)`
- [L2128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2128) `#define IDirectDrawSurface7_UpdateOverlayDisplay(p,a) (p)->UpdateOverlayDisplay(a)`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2129) `#define IDirectDrawSurface7_UpdateOverlayZOrder(p,a,b) (p)->UpdateOverlayZOrder(a,b)`
- [L2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2130) `#define IDirectDrawSurface7_GetDDInterface(p,a) (p)->GetDDInterface(a)`
- [L2131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2131) `#define IDirectDrawSurface7_PageLock(p,a) (p)->PageLock(a)`
- [L2132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2132) `#define IDirectDrawSurface7_PageUnlock(p,a) (p)->PageUnlock(a)`
- [L2133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2133) `#define IDirectDrawSurface7_SetSurfaceDesc(p,a,b) (p)->SetSurfaceDesc(a,b)`
- [L2134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2134) `#define IDirectDrawSurface7_SetPrivateData(p,a,b,c,d) (p)->SetPrivateData(a,b,c,d)`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2135) `#define IDirectDrawSurface7_GetPrivateData(p,a,b,c) (p)->GetPrivateData(a,b,c)`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2136) `#define IDirectDrawSurface7_FreePrivateData(p,a) (p)->FreePrivateData(a)`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2137) `#define IDirectDrawSurface7_GetUniquenessValue(p, a) (p)->GetUniquenessValue(a)`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2138) `#define IDirectDrawSurface7_ChangeUniquenessValue(p) (p)->ChangeUniquenessValue()`
- [L2139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2139) `#define IDirectDrawSurface7_SetPriority(p,a) (p)->SetPriority(a)`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2140) `#define IDirectDrawSurface7_GetPriority(p,a) (p)->GetPriority(a)`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2141) `#define IDirectDrawSurface7_SetLOD(p,a) (p)->SetLOD(a)`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2142) `#define IDirectDrawSurface7_GetLOD(p,a) (p)->GetLOD(a)`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2143) `#endif`
- [L2149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2149) `#if defined( _WIN32 ) && !defined( _NO_COM )`
- [L2150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2150) `#undef INTERFACE`
- [L2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2151) `#define INTERFACE IDirectDrawColorControl`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2163) `#if !defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2164) `#define IDirectDrawColorControl_QueryInterface(p, a, b) (p)->lpVtbl->QueryInterface(p, a, b)`
- [L2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2165) `#define IDirectDrawColorControl_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L2166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2166) `#define IDirectDrawColorControl_Release(p) (p)->lpVtbl->Release(p)`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2167) `#define IDirectDrawColorControl_GetColorControls(p, a) (p)->lpVtbl->GetColorControls(p, a)`
- [L2168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2168) `#define IDirectDrawColorControl_SetColorControls(p, a) (p)->lpVtbl->SetColorControls(p, a)`
- [L2169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2169) `#else`
- [L2170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2170) `#define IDirectDrawColorControl_QueryInterface(p, a, b) (p)->QueryInterface(a, b)`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2171) `#define IDirectDrawColorControl_AddRef(p) (p)->AddRef()`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2172) `#define IDirectDrawColorControl_Release(p) (p)->Release()`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2173) `#define IDirectDrawColorControl_GetColorControls(p, a) (p)->GetColorControls(a)`
- [L2174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2174) `#define IDirectDrawColorControl_SetColorControls(p, a) (p)->SetColorControls(a)`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2175) `#endif`
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2177) `#endif`
- [L2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2183) `#if defined( _WIN32 ) && !defined( _NO_COM )`
- [L2184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2184) `#undef INTERFACE`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2185) `#define INTERFACE IDirectDrawGammaControl`
- [L2197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2197) `#if !defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L2198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2198) `#define IDirectDrawGammaControl_QueryInterface(p, a, b) (p)->lpVtbl->QueryInterface(p, a, b)`
- [L2199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2199) `#define IDirectDrawGammaControl_AddRef(p) (p)->lpVtbl->AddRef(p)`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2200) `#define IDirectDrawGammaControl_Release(p) (p)->lpVtbl->Release(p)`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2201) `#define IDirectDrawGammaControl_GetGammaRamp(p, a, b) (p)->lpVtbl->GetGammaRamp(p, a, b)`
- [L2202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2202) `#define IDirectDrawGammaControl_SetGammaRamp(p, a, b) (p)->lpVtbl->SetGammaRamp(p, a, b)`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2203) `#else`
- [L2204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2204) `#define IDirectDrawGammaControl_QueryInterface(p, a, b) (p)->QueryInterface(a, b)`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2205) `#define IDirectDrawGammaControl_AddRef(p) (p)->AddRef()`
- [L2206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2206) `#define IDirectDrawGammaControl_Release(p) (p)->Release()`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2207) `#define IDirectDrawGammaControl_GetGammaRamp(p, a, b) (p)->GetGammaRamp(a, b)`
- [L2208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2208) `#define IDirectDrawGammaControl_SetGammaRamp(p, a, b) (p)->SetGammaRamp(a, b)`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2209) `#endif`
- [L2211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2211) `#endif`
- [L2215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2215) `#endif`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2299) `#define DDSD_CAPS 0x00000001l`
- [L2304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2304) `#define DDSD_HEIGHT 0x00000002l`
- [L2309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2309) `#define DDSD_WIDTH 0x00000004l`
- [L2314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2314) `#define DDSD_PITCH 0x00000008l`
- [L2319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2319) `#define DDSD_BACKBUFFERCOUNT 0x00000020l`
- [L2324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2324) `#define DDSD_ZBUFFERBITDEPTH 0x00000040l`
- [L2329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2329) `#define DDSD_ALPHABITDEPTH 0x00000080l`
- [L2335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2335) `#define DDSD_LPSURFACE 0x00000800l`
- [L2340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2340) `#define DDSD_PIXELFORMAT 0x00001000l`
- [L2345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2345) `#define DDSD_CKDESTOVERLAY 0x00002000l`
- [L2350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2350) `#define DDSD_CKDESTBLT 0x00004000l`
- [L2355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2355) `#define DDSD_CKSRCOVERLAY 0x00008000l`
- [L2360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2360) `#define DDSD_CKSRCBLT 0x00010000l`
- [L2365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2365) `#define DDSD_MIPMAPCOUNT 0x00020000l`
- [L2370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2370) `#define DDSD_REFRESHRATE 0x00040000l`
- [L2375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2375) `#define DDSD_LINEARSIZE 0x00080000l`
- [L2380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2380) `#define DDSD_TEXTURESTAGE 0x00100000l`
- [L2384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2384) `#define DDSD_FVF 0x00200000l`
- [L2388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2388) `#define DDSD_SRCVBHANDLE 0x00400000l`
- [L2393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2393) `#define DDSD_DEPTH 0x00800000l`
- [L2398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2398) `#define DDSD_ALL 0x00fff9eel`
- [L2416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2416) `#define DDOSD_GUID 0x00000001l`
- [L2421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2421) `#define DDOSD_COMPRESSION_RATIO 0x00000002l`
- [L2426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2426) `#define DDOSD_SCAPS 0x00000004l`
- [L2431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2431) `#define DDOSD_OSCAPS 0x00000008l`
- [L2436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2436) `#define DDOSD_ALL 0x0000000fl`
- [L2441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2441) `#define DDOSDCAPS_OPTCOMPRESSED 0x00000001l`
- [L2446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2446) `#define DDOSDCAPS_OPTREORDERED 0x00000002l`
- [L2451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2451) `#define DDOSDCAPS_MONOLITHICMIPMAP 0x00000004l`
- [L2460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2460) `#define DDOSDCAPS_VALIDSCAPS 0x30004800l`
- [L2465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2465) `#define DDOSDCAPS_VALIDOSCAPS 0x00000007l`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2489) `#define DDCOLOR_BRIGHTNESS 0x00000001l`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2494) `#define DDCOLOR_CONTRAST 0x00000002l`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2499) `#define DDCOLOR_HUE 0x00000004l`
- [L2504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2504) `#define DDCOLOR_SATURATION 0x00000008l`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2509) `#define DDCOLOR_SHARPNESS 0x00000010l`
- [L2514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2514) `#define DDCOLOR_GAMMA 0x00000020l`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2519) `#define DDCOLOR_COLORENABLE 0x00000040l`
- [L2541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2541) `#define DDSCAPS_RESERVED1 0x00000001l`
- [L2548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2548) `#define DDSCAPS_ALPHA 0x00000002l`
- [L2566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2566) `#define DDSCAPS_BACKBUFFER 0x00000004l`
- [L2575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2575) `#define DDSCAPS_COMPLEX 0x00000008l`
- [L2586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2586) `#define DDSCAPS_FLIP 0x00000010l`
- [L2598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2598) `#define DDSCAPS_FRONTBUFFER 0x00000020l`
- [L2605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2605) `#define DDSCAPS_OFFSCREENPLAIN 0x00000040l`
- [L2613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2613) `#define DDSCAPS_OVERLAY 0x00000080l`
- [L2619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2619) `#define DDSCAPS_PALETTE 0x00000100l`
- [L2625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2625) `#define DDSCAPS_PRIMARYSURFACE 0x00000200l`
- [L2632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2632) `#define DDSCAPS_RESERVED3 0x00000400l`
- [L2633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2633) `#define DDSCAPS_PRIMARYSURFACELEFT 0x00000000l`
- [L2638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2638) `#define DDSCAPS_SYSTEMMEMORY 0x00000800l`
- [L2644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2644) `#define DDSCAPS_TEXTURE 0x00001000l`
- [L2651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2651) `#define DDSCAPS_3DDEVICE 0x00002000l`
- [L2656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2656) `#define DDSCAPS_VIDEOMEMORY 0x00004000l`
- [L2663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2663) `#define DDSCAPS_VISIBLE 0x00008000l`
- [L2670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2670) `#define DDSCAPS_WRITEONLY 0x00010000l`
- [L2677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2677) `#define DDSCAPS_ZBUFFER 0x00020000l`
- [L2682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2682) `#define DDSCAPS_OWNDC 0x00040000l`
- [L2687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2687) `#define DDSCAPS_LIVEVIDEO 0x00080000l`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2693) `#define DDSCAPS_HWCODEC 0x00100000l`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2699) `#define DDSCAPS_MODEX 0x00200000l`
- [L2708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2708) `#define DDSCAPS_MIPMAP 0x00400000l`
- [L2713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2713) `#define DDSCAPS_RESERVED2 0x00800000l`
- [L2720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2720) `#define DDSCAPS_ALLOCONLOAD 0x04000000l`
- [L2725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2725) `#define DDSCAPS_VIDEOPORT 0x08000000l`
- [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2733) `#define DDSCAPS_LOCALVIDMEM 0x10000000l`
- [L2741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2741) `#define DDSCAPS_NONLOCALVIDMEM 0x20000000l`
- [L2748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2748) `#define DDSCAPS_STANDARDVGAMODE 0x40000000l`
- [L2755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2755) `#define DDSCAPS_OPTIMIZED 0x80000000l`
- [L2762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2762) `#define DDSCAPS2_RESERVED4 0x00000002L`
- [L2763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2763) `#define DDSCAPS2_HARDWAREDEINTERLACE 0x00000000L`
- [L2771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2771) `#define DDSCAPS2_HINTDYNAMIC 0x00000004L`
- [L2781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2781) `#define DDSCAPS2_HINTSTATIC 0x00000008L`
- [L2788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2788) `#define DDSCAPS2_TEXTUREMANAGE 0x00000010L`
- [L2792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2792) `#define DDSCAPS2_RESERVED1 0x00000020L`
- [L2793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2793) `#define DDSCAPS2_RESERVED2 0x00000040L`
- [L2802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2802) `#define DDSCAPS2_OPAQUE 0x00000080L`
- [L2808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2808) `#define DDSCAPS2_HINTANTIALIASING 0x00000100L`
- [L2815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2815) `#define DDSCAPS2_CUBEMAP 0x00000200L`
- [L2824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2824) `#define DDSCAPS2_CUBEMAP_POSITIVEX 0x00000400L`
- [L2825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2825) `#define DDSCAPS2_CUBEMAP_NEGATIVEX 0x00000800L`
- [L2826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2826) `#define DDSCAPS2_CUBEMAP_POSITIVEY 0x00001000L`
- [L2827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2827) `#define DDSCAPS2_CUBEMAP_NEGATIVEY 0x00002000L`
- [L2828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2828) `#define DDSCAPS2_CUBEMAP_POSITIVEZ 0x00004000L`
- [L2829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2829) `#define DDSCAPS2_CUBEMAP_NEGATIVEZ 0x00008000L`
- [L2834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2834) `#define DDSCAPS2_CUBEMAP_ALLFACES ( DDSCAPS2_CUBEMAP_POSITIVEX \|\`
- [L2849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2849) `#define DDSCAPS2_MIPMAPSUBLEVEL 0x00010000L`
- [L2852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2852) `#define DDSCAPS2_D3DTEXTUREMANAGE 0x00020000L`
- [L2855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2855) `#define DDSCAPS2_DONOTPERSIST 0x00040000L`
- [L2858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2858) `#define DDSCAPS2_STEREOSURFACELEFT 0x00080000L`
- [L2865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2865) `#define DDSCAPS2_VOLUME 0x00200000L`
- [L2871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2871) `#define DDSCAPS2_NOTUSERLOCKABLE 0x00400000L`
- [L2877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2877) `#define DDSCAPS2_POINTS 0x00800000L`
- [L2882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2882) `#define DDSCAPS2_RTPATCHES 0x01000000L`
- [L2887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2887) `#define DDSCAPS2_NPATCHES 0x02000000L`
- [L2892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2892) `#define DDSCAPS2_RESERVED3 0x04000000L`
- [L2899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2899) `#define DDSCAPS2_DISCARDBACKBUFFER 0x10000000L`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2908) `#define DDSCAPS2_ENABLEALPHACHANNEL 0x20000000L`
- [L2916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2916) `#define DDSCAPS2_EXTENDEDFORMATPRIMARY 0x40000000L`
- [L2924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2924) `#define DDSCAPS2_ADDITIONALPRIMARY 0x80000000L`
- [L2931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2931) `#define DDSCAPS3_MULTISAMPLE_MASK 0x0000001FL`
- [L2938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2938) `#define DDSCAPS3_MULTISAMPLE_QUALITY_MASK 0x000000E0L`
- [L2939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2939) `#define DDSCAPS3_MULTISAMPLE_QUALITY_SHIFT 5`
- [L2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2944) `#define DDSCAPS3_RESERVED1 0x00000100L`
- [L2949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2949) `#define DDSCAPS3_RESERVED2 0x00000200L`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2954) `#define DDSCAPS3_LIGHTWEIGHTMIPMAP 0x00000400L`
- [L2959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2959) `#define DDSCAPS3_AUTOGENMIPMAP 0x00000800L`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2964) `#define DDSCAPS3_DMAP 0x00001000L`
- [L2976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2976) `#define DDCAPS_3D 0x00000001l`
- [L2983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2983) `#define DDCAPS_ALIGNBOUNDARYDEST 0x00000002l`
- [L2989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2989) `#define DDCAPS_ALIGNSIZEDEST 0x00000004l`
- [L2995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2995) `#define DDCAPS_ALIGNBOUNDARYSRC 0x00000008l`
- [L3001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3001) `#define DDCAPS_ALIGNSIZESRC 0x00000010l`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3007) `#define DDCAPS_ALIGNSTRIDE 0x00000020l`
- [L3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3012) `#define DDCAPS_BLT 0x00000040l`
- [L3017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3017) `#define DDCAPS_BLTQUEUE 0x00000080l`
- [L3022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3022) `#define DDCAPS_BLTFOURCC 0x00000100l`
- [L3027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3027) `#define DDCAPS_BLTSTRETCH 0x00000200l`
- [L3032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3032) `#define DDCAPS_GDI 0x00000400l`
- [L3037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3037) `#define DDCAPS_OVERLAY 0x00000800l`
- [L3042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3042) `#define DDCAPS_OVERLAYCANTCLIP 0x00001000l`
- [L3048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3048) `#define DDCAPS_OVERLAYFOURCC 0x00002000l`
- [L3053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3053) `#define DDCAPS_OVERLAYSTRETCH 0x00004000l`
- [L3059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3059) `#define DDCAPS_PALETTE 0x00008000l`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3064) `#define DDCAPS_PALETTEVSYNC 0x00010000l`
- [L3069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3069) `#define DDCAPS_READSCANLINE 0x00020000l`
- [L3075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3075) `#define DDCAPS_RESERVED1 0x00040000l`
- [L3080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3080) `#define DDCAPS_VBI 0x00080000l`
- [L3085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3085) `#define DDCAPS_ZBLTS 0x00100000l`
- [L3090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3090) `#define DDCAPS_ZOVERLAYS 0x00200000l`
- [L3095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3095) `#define DDCAPS_COLORKEY 0x00400000l`
- [L3100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3100) `#define DDCAPS_ALPHA 0x00800000l`
- [L3105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3105) `#define DDCAPS_COLORKEYHWASSIST 0x01000000l`
- [L3110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3110) `#define DDCAPS_NOHARDWARE 0x02000000l`
- [L3115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3115) `#define DDCAPS_BLTCOLORFILL 0x04000000l`
- [L3121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3121) `#define DDCAPS_BANKSWITCHED 0x08000000l`
- [L3126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3126) `#define DDCAPS_BLTDEPTHFILL 0x10000000l`
- [L3131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3131) `#define DDCAPS_CANCLIP 0x20000000l`
- [L3136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3136) `#define DDCAPS_CANCLIPSTRETCHED 0x40000000l`
- [L3141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3141) `#define DDCAPS_CANBLTSYSMEM 0x80000000l`
- [L3153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3153) `#define DDCAPS2_CERTIFIED 0x00000001l`
- [L3159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3159) `#define DDCAPS2_NO2DDURING3DSCENE 0x00000002l`
- [L3164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3164) `#define DDCAPS2_VIDEOPORT 0x00000004l`
- [L3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3171) `#define DDCAPS2_AUTOFLIPOVERLAY 0x00000008l`
- [L3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3177) `#define DDCAPS2_CANBOBINTERLEAVED 0x00000010l`
- [L3183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3183) `#define DDCAPS2_CANBOBNONINTERLEAVED 0x00000020l`
- [L3188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3188) `#define DDCAPS2_COLORCONTROLOVERLAY 0x00000040l`
- [L3193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3193) `#define DDCAPS2_COLORCONTROLPRIMARY 0x00000080l`
- [L3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3198) `#define DDCAPS2_CANDROPZ16BIT 0x00000100l`
- [L3203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3203) `#define DDCAPS2_NONLOCALVIDMEM 0x00000200l`
- [L3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3210) `#define DDCAPS2_NONLOCALVIDMEMCAPS 0x00000400l`
- [L3216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3216) `#define DDCAPS2_NOPAGELOCKREQUIRED 0x00000800l`
- [L3221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3221) `#define DDCAPS2_WIDESURFACES 0x00001000l`
- [L3227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3227) `#define DDCAPS2_CANFLIPODDEVEN 0x00002000l`
- [L3232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3232) `#define DDCAPS2_CANBOBHARDWARE 0x00004000l`
- [L3237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3237) `#define DDCAPS2_COPYFOURCC 0x00008000l`
- [L3243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3243) `#define DDCAPS2_PRIMARYGAMMA 0x00020000l`
- [L3248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3248) `#define DDCAPS2_CANRENDERWINDOWED 0x00080000l`
- [L3255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3255) `#define DDCAPS2_CANCALIBRATEGAMMA 0x00100000l`
- [L3260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3260) `#define DDCAPS2_FLIPINTERVAL 0x00200000l`
- [L3265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3265) `#define DDCAPS2_FLIPNOVSYNC 0x00400000l`
- [L3272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3272) `#define DDCAPS2_CANMANAGETEXTURE 0x00800000l`
- [L3280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3280) `#define DDCAPS2_TEXMANINNONLOCALVIDMEM 0x01000000l`
- [L3289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3289) `#define DDCAPS2_STEREO 0x02000000L`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3306) `#define DDCAPS2_SYSTONONLOCAL_AS_SYSTOLOCAL 0x04000000L`
- [L3311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3311) `#define DDCAPS2_RESERVED1 0x08000000L`
- [L3318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3318) `#define DDCAPS2_CANMANAGERESOURCE 0x10000000L`
- [L3328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3328) `#define DDCAPS2_DYNAMICTEXTURES 0x20000000L`
- [L3333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3333) `#define DDCAPS2_CANAUTOGENMIPMAP 0x40000000L`
- [L3346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3346) `#define DDFXALPHACAPS_BLTALPHAEDGEBLEND 0x00000001l`
- [L3354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3354) `#define DDFXALPHACAPS_BLTALPHAPIXELS 0x00000002l`
- [L3363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3363) `#define DDFXALPHACAPS_BLTALPHAPIXELSNEG 0x00000004l`
- [L3371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3371) `#define DDFXALPHACAPS_BLTALPHASURFACES 0x00000008l`
- [L3380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3380) `#define DDFXALPHACAPS_BLTALPHASURFACESNEG 0x00000010l`
- [L3386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3386) `#define DDFXALPHACAPS_OVERLAYALPHAEDGEBLEND 0x00000020l`
- [L3394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3394) `#define DDFXALPHACAPS_OVERLAYALPHAPIXELS 0x00000040l`
- [L3403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3403) `#define DDFXALPHACAPS_OVERLAYALPHAPIXELSNEG 0x00000080l`
- [L3411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3411) `#define DDFXALPHACAPS_OVERLAYALPHASURFACES 0x00000100l`
- [L3420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3420) `#define DDFXALPHACAPS_OVERLAYALPHASURFACESNEG 0x00000200l`
- [L3422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3422) `#if DIRECTDRAW_VERSION < 0x0600`
- [L3423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3423) `#endif`
- [L3436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3436) `#define DDFXCAPS_BLTARITHSTRETCHY 0x00000020l`
- [L3443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3443) `#define DDFXCAPS_BLTARITHSTRETCHYN 0x00000010l`
- [L3448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3448) `#define DDFXCAPS_BLTMIRRORLEFTRIGHT 0x00000040l`
- [L3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3453) `#define DDFXCAPS_BLTMIRRORUPDOWN 0x00000080l`
- [L3458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3458) `#define DDFXCAPS_BLTROTATION 0x00000100l`
- [L3463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3463) `#define DDFXCAPS_BLTROTATION90 0x00000200l`
- [L3469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3469) `#define DDFXCAPS_BLTSHRINKX 0x00000400l`
- [L3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3475) `#define DDFXCAPS_BLTSHRINKXN 0x00000800l`
- [L3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3481) `#define DDFXCAPS_BLTSHRINKY 0x00001000l`
- [L3487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3487) `#define DDFXCAPS_BLTSHRINKYN 0x00002000l`
- [L3493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3493) `#define DDFXCAPS_BLTSTRETCHX 0x00004000l`
- [L3499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3499) `#define DDFXCAPS_BLTSTRETCHXN 0x00008000l`
- [L3505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3505) `#define DDFXCAPS_BLTSTRETCHY 0x00010000l`
- [L3511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3511) `#define DDFXCAPS_BLTSTRETCHYN 0x00020000l`
- [L3518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3518) `#define DDFXCAPS_OVERLAYARITHSTRETCHY 0x00040000l`
- [L3525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3525) `#define DDFXCAPS_OVERLAYARITHSTRETCHYN 0x00000008l`
- [L3531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3531) `#define DDFXCAPS_OVERLAYSHRINKX 0x00080000l`
- [L3537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3537) `#define DDFXCAPS_OVERLAYSHRINKXN 0x00100000l`
- [L3543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3543) `#define DDFXCAPS_OVERLAYSHRINKY 0x00200000l`
- [L3549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3549) `#define DDFXCAPS_OVERLAYSHRINKYN 0x00400000l`
- [L3555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3555) `#define DDFXCAPS_OVERLAYSTRETCHX 0x00800000l`
- [L3561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3561) `#define DDFXCAPS_OVERLAYSTRETCHXN 0x01000000l`
- [L3567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3567) `#define DDFXCAPS_OVERLAYSTRETCHY 0x02000000l`
- [L3573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3573) `#define DDFXCAPS_OVERLAYSTRETCHYN 0x04000000l`
- [L3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3578) `#define DDFXCAPS_OVERLAYMIRRORLEFTRIGHT 0x08000000l`
- [L3583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3583) `#define DDFXCAPS_OVERLAYMIRRORUPDOWN 0x10000000l`
- [L3588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3588) `#define DDFXCAPS_OVERLAYDEINTERLACE 0x20000000l`
- [L3593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3593) `#define DDFXCAPS_BLTALPHA 0x00000001l`
- [L3599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3599) `#define DDFXCAPS_BLTFILTER DDFXCAPS_BLTARITHSTRETCHY`
- [L3604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3604) `#define DDFXCAPS_OVERLAYALPHA 0x00000004l`
- [L3610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3610) `#define DDFXCAPS_OVERLAYFILTER DDFXCAPS_OVERLAYARITHSTRETCHY`
- [L3622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3622) `#define DDSVCAPS_RESERVED1 0x00000001l`
- [L3627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3627) `#define DDSVCAPS_RESERVED2 0x00000002l`
- [L3632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3632) `#define DDSVCAPS_RESERVED3 0x00000004l`
- [L3637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3637) `#define DDSVCAPS_RESERVED4 0x00000008l`
- [L3643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3643) `#define DDSVCAPS_STEREOSEQUENTIAL 0x00000010L`
- [L3656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3656) `#define DDPCAPS_4BIT 0x00000001l`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3664) `#define DDPCAPS_8BITENTRIES 0x00000002l`
- [L3669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3669) `#define DDPCAPS_8BIT 0x00000004l`
- [L3679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3679) `#define DDPCAPS_INITIALIZE 0x00000000l`
- [L3686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3686) `#define DDPCAPS_PRIMARYSURFACE 0x00000010l`
- [L3693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3693) `#define DDPCAPS_PRIMARYSURFACELEFT 0x00000020l`
- [L3698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3698) `#define DDPCAPS_ALLOW256 0x00000040l`
- [L3704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3704) `#define DDPCAPS_VSYNC 0x00000080l`
- [L3709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3709) `#define DDPCAPS_1BIT 0x00000100l`
- [L3714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3714) `#define DDPCAPS_2BIT 0x00000200l`
- [L3719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3719) `#define DDPCAPS_ALPHA 0x00000400l`
- [L3749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3749) `#define DDSPD_IUNKNOWNPOINTER 0x00000001L`
- [L3755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3755) `#define DDSPD_VOLATILE 0x00000002L`
- [L3779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3779) `#define DDBD_1 0x00004000l`
- [L3784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3784) `#define DDBD_2 0x00002000l`
- [L3789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3789) `#define DDBD_4 0x00001000l`
- [L3794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3794) `#define DDBD_8 0x00000800l`
- [L3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3799) `#define DDBD_16 0x00000400l`
- [L3804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3804) `#define DDBD_24 0X00000200l`
- [L3809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3809) `#define DDBD_32 0x00000100l`
- [L3821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3821) `#define DDCKEY_COLORSPACE 0x00000001l`
- [L3827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3827) `#define DDCKEY_DESTBLT 0x00000002l`
- [L3833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3833) `#define DDCKEY_DESTOVERLAY 0x00000004l`
- [L3839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3839) `#define DDCKEY_SRCBLT 0x00000008l`
- [L3845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3845) `#define DDCKEY_SRCOVERLAY 0x00000010l`
- [L3858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3858) `#define DDCKEYCAPS_DESTBLT 0x00000001l`
- [L3864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3864) `#define DDCKEYCAPS_DESTBLTCLRSPACE 0x00000002l`
- [L3870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3870) `#define DDCKEYCAPS_DESTBLTCLRSPACEYUV 0x00000004l`
- [L3876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3876) `#define DDCKEYCAPS_DESTBLTYUV 0x00000008l`
- [L3882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3882) `#define DDCKEYCAPS_DESTOVERLAY 0x00000010l`
- [L3887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3887) `#define DDCKEYCAPS_DESTOVERLAYCLRSPACE 0x00000020l`
- [L3892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3892) `#define DDCKEYCAPS_DESTOVERLAYCLRSPACEYUV 0x00000040l`
- [L3898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3898) `#define DDCKEYCAPS_DESTOVERLAYONEACTIVE 0x00000080l`
- [L3904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3904) `#define DDCKEYCAPS_DESTOVERLAYYUV 0x00000100l`
- [L3910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3910) `#define DDCKEYCAPS_SRCBLT 0x00000200l`
- [L3916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3916) `#define DDCKEYCAPS_SRCBLTCLRSPACE 0x00000400l`
- [L3922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3922) `#define DDCKEYCAPS_SRCBLTCLRSPACEYUV 0x00000800l`
- [L3928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3928) `#define DDCKEYCAPS_SRCBLTYUV 0x00001000l`
- [L3934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3934) `#define DDCKEYCAPS_SRCOVERLAY 0x00002000l`
- [L3940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3940) `#define DDCKEYCAPS_SRCOVERLAYCLRSPACE 0x00004000l`
- [L3946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3946) `#define DDCKEYCAPS_SRCOVERLAYCLRSPACEYUV 0x00008000l`
- [L3952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3952) `#define DDCKEYCAPS_SRCOVERLAYONEACTIVE 0x00010000l`
- [L3958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3958) `#define DDCKEYCAPS_SRCOVERLAYYUV 0x00020000l`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3963) `#define DDCKEYCAPS_NOCOSTOVERLAY 0x00040000l`
- [L3975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3975) `#define DDPF_ALPHAPIXELS 0x00000001l`
- [L3980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3980) `#define DDPF_ALPHA 0x00000002l`
- [L3985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3985) `#define DDPF_FOURCC 0x00000004l`
- [L3990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3990) `#define DDPF_PALETTEINDEXED4 0x00000008l`
- [L3996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3996) `#define DDPF_PALETTEINDEXEDTO8 0x00000010l`
- [L4001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4001) `#define DDPF_PALETTEINDEXED8 0x00000020l`
- [L4006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4006) `#define DDPF_RGB 0x00000040l`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4012) `#define DDPF_COMPRESSED 0x00000080l`
- [L4020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4020) `#define DDPF_RGBTOYUV 0x00000100l`
- [L4025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4025) `#define DDPF_YUV 0x00000200l`
- [L4030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4030) `#define DDPF_ZBUFFER 0x00000400l`
- [L4035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4035) `#define DDPF_PALETTEINDEXED1 0x00000800l`
- [L4040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4040) `#define DDPF_PALETTEINDEXED2 0x00001000l`
- [L4045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4045) `#define DDPF_ZPIXELS 0x00002000l`
- [L4050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4050) `#define DDPF_STENCILBUFFER 0x00004000l`
- [L4056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4056) `#define DDPF_ALPHAPREMULT 0x00008000l`
- [L4064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4064) `#define DDPF_LUMINANCE 0x00020000l`
- [L4072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4072) `#define DDPF_BUMPLUMINANCE 0x00040000l`
- [L4077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4077) `#define DDPF_BUMPDUDV 0x00080000l`
- [L4097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4097) `#define DDENUMSURFACES_ALL 0x00000001l`
- [L4102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4102) `#define DDENUMSURFACES_MATCH 0x00000002l`
- [L4107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4107) `#define DDENUMSURFACES_NOMATCH 0x00000004l`
- [L4112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4112) `#define DDENUMSURFACES_CANBECREATED 0x00000008l`
- [L4117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4117) `#define DDENUMSURFACES_DOESEXIST 0x00000010l`
- [L4129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4129) `#define DDSDM_STANDARDVGAMODE 0x00000001l`
- [L4143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4143) `#define DDEDM_REFRESHRATES 0x00000001l`
- [L4151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4151) `#define DDEDM_STANDARDVGAMODES 0x00000002L`
- [L4164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4164) `#define DDSCL_FULLSCREEN 0x00000001l`
- [L4169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4169) `#define DDSCL_ALLOWREBOOT 0x00000002l`
- [L4175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4175) `#define DDSCL_NOWINDOWCHANGES 0x00000004l`
- [L4180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4180) `#define DDSCL_NORMAL 0x00000008l`
- [L4185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4185) `#define DDSCL_EXCLUSIVE 0x00000010l`
- [L4191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4191) `#define DDSCL_ALLOWMODEX 0x00000040l`
- [L4196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4196) `#define DDSCL_SETFOCUSWINDOW 0x00000080l`
- [L4202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4202) `#define DDSCL_SETDEVICEWINDOW 0x00000100l`
- [L4208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4208) `#define DDSCL_CREATEDEVICEWINDOW 0x00000200l`
- [L4214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4214) `#define DDSCL_MULTITHREADED 0x00000400l`
- [L4222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4222) `#define DDSCL_FPUSETUP 0x00000800l`
- [L4230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4230) `#define DDSCL_FPUPRESERVE 0x00001000l`
- [L4243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4243) `#define DDBLT_ALPHADEST 0x00000001l`
- [L4249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4249) `#define DDBLT_ALPHADESTCONSTOVERRIDE 0x00000002l`
- [L4255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4255) `#define DDBLT_ALPHADESTNEG 0x00000004l`
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4261) `#define DDBLT_ALPHADESTSURFACEOVERRIDE 0x00000008l`
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4267) `#define DDBLT_ALPHAEDGEBLEND 0x00000010l`
- [L4273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4273) `#define DDBLT_ALPHASRC 0x00000020l`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4279) `#define DDBLT_ALPHASRCCONSTOVERRIDE 0x00000040l`
- [L4285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4285) `#define DDBLT_ALPHASRCNEG 0x00000080l`
- [L4291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4291) `#define DDBLT_ALPHASRCSURFACEOVERRIDE 0x00000100l`
- [L4297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4297) `#define DDBLT_ASYNC 0x00000200l`
- [L4303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4303) `#define DDBLT_COLORFILL 0x00000400l`
- [L4309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4309) `#define DDBLT_DDFX 0x00000800l`
- [L4315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4315) `#define DDBLT_DDROPS 0x00001000l`
- [L4320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4320) `#define DDBLT_KEYDEST 0x00002000l`
- [L4326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4326) `#define DDBLT_KEYDESTOVERRIDE 0x00004000l`
- [L4331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4331) `#define DDBLT_KEYSRC 0x00008000l`
- [L4337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4337) `#define DDBLT_KEYSRCOVERRIDE 0x00010000l`
- [L4343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4343) `#define DDBLT_ROP 0x00020000l`
- [L4349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4349) `#define DDBLT_ROTATIONANGLE 0x00040000l`
- [L4356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4356) `#define DDBLT_ZBUFFER 0x00080000l`
- [L4363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4363) `#define DDBLT_ZBUFFERDESTCONSTOVERRIDE 0x00100000l`
- [L4370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4370) `#define DDBLT_ZBUFFERDESTOVERRIDE 0x00200000l`
- [L4377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4377) `#define DDBLT_ZBUFFERSRCCONSTOVERRIDE 0x00400000l`
- [L4384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4384) `#define DDBLT_ZBUFFERSRCOVERRIDE 0x00800000l`
- [L4390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4390) `#define DDBLT_WAIT 0x01000000l`
- [L4397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4397) `#define DDBLT_DEPTHFILL 0x02000000l`
- [L4404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4404) `#define DDBLT_DONOTWAIT 0x08000000l`
- [L4440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4440) `#define DDBLT_PRESENTATION 0x10000000l`
- [L4441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4441) `#define DDBLT_LAST_PRESENTATION 0x20000000l`
- [L4464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4464) `#define DDBLT_EXTENDED_FLAGS 0x40000000l`
- [L4478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4478) `#define DDBLT_EXTENDED_LINEAR_CONTENT 0x00000004l`
- [L4487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4487) `#define DDBLTFAST_NOCOLORKEY 0x00000000`
- [L4488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4488) `#define DDBLTFAST_SRCCOLORKEY 0x00000001`
- [L4489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4489) `#define DDBLTFAST_DESTCOLORKEY 0x00000002`
- [L4490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4490) `#define DDBLTFAST_WAIT 0x00000010`
- [L4491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4491) `#define DDBLTFAST_DONOTWAIT 0x00000020`
- [L4499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4499) `#define DDFLIP_WAIT 0x00000001L`
- [L4505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4505) `#define DDFLIP_EVEN 0x00000002L`
- [L4511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4511) `#define DDFLIP_ODD 0x00000004L`
- [L4525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4525) `#define DDFLIP_NOVSYNC 0x00000008L`
- [L4539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4539) `#define DDFLIP_INTERVAL2 0x02000000L`
- [L4545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4545) `#define DDFLIP_INTERVAL3 0x03000000L`
- [L4551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4551) `#define DDFLIP_INTERVAL4 0x04000000L`
- [L4556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4556) `#define DDFLIP_STEREO 0x00000010L`
- [L4563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4563) `#define DDFLIP_DONOTWAIT 0x00000020L`
- [L4577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4577) `#define DDOVER_ALPHADEST 0x00000001l`
- [L4583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4583) `#define DDOVER_ALPHADESTCONSTOVERRIDE 0x00000002l`
- [L4589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4589) `#define DDOVER_ALPHADESTNEG 0x00000004l`
- [L4595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4595) `#define DDOVER_ALPHADESTSURFACEOVERRIDE 0x00000008l`
- [L4601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4601) `#define DDOVER_ALPHAEDGEBLEND 0x00000010l`
- [L4607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4607) `#define DDOVER_ALPHASRC 0x00000020l`
- [L4613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4613) `#define DDOVER_ALPHASRCCONSTOVERRIDE 0x00000040l`
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4619) `#define DDOVER_ALPHASRCNEG 0x00000080l`
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4625) `#define DDOVER_ALPHASRCSURFACEOVERRIDE 0x00000100l`
- [L4630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4630) `#define DDOVER_HIDE 0x00000200l`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4635) `#define DDOVER_KEYDEST 0x00000400l`
- [L4641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4641) `#define DDOVER_KEYDESTOVERRIDE 0x00000800l`
- [L4646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4646) `#define DDOVER_KEYSRC 0x00001000l`
- [L4652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4652) `#define DDOVER_KEYSRCOVERRIDE 0x00002000l`
- [L4657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4657) `#define DDOVER_SHOW 0x00004000l`
- [L4662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4662) `#define DDOVER_ADDDIRTYRECT 0x00008000l`
- [L4667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4667) `#define DDOVER_REFRESHDIRTYRECTS 0x00010000l`
- [L4672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4672) `#define DDOVER_REFRESHALL 0x00020000l`
- [L4678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4678) `#define DDOVER_DDFX 0x00080000l`
- [L4683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4683) `#define DDOVER_AUTOFLIP 0x00100000l`
- [L4689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4689) `#define DDOVER_BOB 0x00200000l`
- [L4695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4695) `#define DDOVER_OVERRIDEBOBWEAVE 0x00400000l`
- [L4700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4700) `#define DDOVER_INTERLEAVED 0x00800000l`
- [L4706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4706) `#define DDOVER_BOBHARDWARE 0x01000000l`
- [L4711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4711) `#define DDOVER_ARGBSCALEFACTORS 0x02000000l`
- [L4716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4716) `#define DDOVER_DEGRADEARGBSCALING 0x04000000l`
- [L4730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4730) `#define DDLOCK_SURFACEMEMORYPTR 0x00000000L`
- [L4737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4737) `#define DDLOCK_WAIT 0x00000001L`
- [L4743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4743) `#define DDLOCK_EVENT 0x00000002L`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4748) `#define DDLOCK_READONLY 0x00000010L`
- [L4753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4753) `#define DDLOCK_WRITEONLY 0x00000020L`
- [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4764) `#define DDLOCK_NOSYSLOCK 0x00000800L`
- [L4773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4773) `#define DDLOCK_NOOVERWRITE 0x00001000L`
- [L4791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4791) `#define DDLOCK_DISCARDCONTENTS 0x00002000L`
- [L4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4795) `#define DDLOCK_OKTOSWAP 0x00002000L`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4802) `#define DDLOCK_DONOTWAIT 0x00004000L`
- [L4807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4807) `#define DDLOCK_HASVOLUMETEXTUREBOXRECT 0x00008000L`
- [L4812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4812) `#define DDLOCK_NODIRTYUPDATE 0x00010000L`
- [L4846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4846) `#define DDBLTFX_ARITHSTRETCHY 0x00000001l`
- [L4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4852) `#define DDBLTFX_MIRRORLEFTRIGHT 0x00000002l`
- [L4858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4858) `#define DDBLTFX_MIRRORUPDOWN 0x00000004l`
- [L4863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4863) `#define DDBLTFX_NOTEARING 0x00000008l`
- [L4868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4868) `#define DDBLTFX_ROTATE180 0x00000010l`
- [L4873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4873) `#define DDBLTFX_ROTATE270 0x00000020l`
- [L4878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4878) `#define DDBLTFX_ROTATE90 0x00000040l`
- [L4884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4884) `#define DDBLTFX_ZBUFFERRANGE 0x00000080l`
- [L4890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4890) `#define DDBLTFX_ZBUFFERBASEDEST 0x00000100l`
- [L4901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4901) `#define DDOVERFX_ARITHSTRETCHY 0x00000001l`
- [L4906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4906) `#define DDOVERFX_MIRRORLEFTRIGHT 0x00000002l`
- [L4911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4911) `#define DDOVERFX_MIRRORUPDOWN 0x00000004l`
- [L4916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4916) `#define DDOVERFX_DEINTERLACE 0x00000008l`
- [L4928](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4928) `#define DDWAITVB_BLOCKBEGIN 0x00000001l`
- [L4933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4933) `#define DDWAITVB_BLOCKBEGINEVENT 0x00000002l`
- [L4938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4938) `#define DDWAITVB_BLOCKEND 0x00000004l`
- [L4949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4949) `#define DDGFS_CANFLIP 0x00000001l`
- [L4954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4954) `#define DDGFS_ISFLIPDONE 0x00000002l`
- [L4965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4965) `#define DDGBS_CANBLT 0x00000001l`
- [L4970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4970) `#define DDGBS_ISBLTDONE 0x00000002l`
- [L4982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4982) `#define DDENUMOVERLAYZ_BACKTOFRONT 0x00000000l`
- [L4987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4987) `#define DDENUMOVERLAYZ_FRONTTOBACK 0x00000001l`
- [L4998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L4998) `#define DDOVERZ_SENDTOFRONT 0x00000000l`
- [L5003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5003) `#define DDOVERZ_SENDTOBACK 0x00000001l`
- [L5008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5008) `#define DDOVERZ_MOVEFORWARD 0x00000002l`
- [L5013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5013) `#define DDOVERZ_MOVEBACKWARD 0x00000003l`
- [L5018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5018) `#define DDOVERZ_INSERTINFRONTOF 0x00000004l`
- [L5023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5023) `#define DDOVERZ_INSERTINBACKOF 0x00000005l`
- [L5037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5037) `#define DDSGR_CALIBRATE 0x00000001L`
- [L5049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5049) `#define DDSMT_ISTESTREQUIRED 0x00000001L`
- [L5061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5061) `#define DDEM_MODEPASSED 0x00000001L`
- [L5066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5066) `#define DDEM_MODEFAILED 0x00000002L`
- [L5085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5085) `#define DD_OK S_OK`
- [L5086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5086) `#define DD_FALSE S_FALSE`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5101) `#define DDENUMRET_CANCEL 0`
- [L5106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5106) `#define DDENUMRET_OK 1`
- [L5119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5119) `#define DDERR_ALREADYINITIALIZED MAKE_DDHRESULT( 5 )`
- [L5124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5124) `#define DDERR_CANNOTATTACHSURFACE MAKE_DDHRESULT( 10 )`
- [L5129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5129) `#define DDERR_CANNOTDETACHSURFACE MAKE_DDHRESULT( 20 )`
- [L5134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5134) `#define DDERR_CURRENTLYNOTAVAIL MAKE_DDHRESULT( 40 )`
- [L5139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5139) `#define DDERR_EXCEPTION MAKE_DDHRESULT( 55 )`
- [L5144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5144) `#define DDERR_GENERIC E_FAIL`
- [L5149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5149) `#define DDERR_HEIGHTALIGN MAKE_DDHRESULT( 90 )`
- [L5155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5155) `#define DDERR_INCOMPATIBLEPRIMARY MAKE_DDHRESULT( 95 )`
- [L5160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5160) `#define DDERR_INVALIDCAPS MAKE_DDHRESULT( 100 )`
- [L5165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5165) `#define DDERR_INVALIDCLIPLIST MAKE_DDHRESULT( 110 )`
- [L5170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5170) `#define DDERR_INVALIDMODE MAKE_DDHRESULT( 120 )`
- [L5175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5175) `#define DDERR_INVALIDOBJECT MAKE_DDHRESULT( 130 )`
- [L5181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5181) `#define DDERR_INVALIDPARAMS E_INVALIDARG`
- [L5186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5186) `#define DDERR_INVALIDPIXELFORMAT MAKE_DDHRESULT( 145 )`
- [L5191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5191) `#define DDERR_INVALIDRECT MAKE_DDHRESULT( 150 )`
- [L5196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5196) `#define DDERR_LOCKEDSURFACES MAKE_DDHRESULT( 160 )`
- [L5201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5201) `#define DDERR_NO3D MAKE_DDHRESULT( 170 )`
- [L5207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5207) `#define DDERR_NOALPHAHW MAKE_DDHRESULT( 180 )`
- [L5213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5213) `#define DDERR_NOSTEREOHARDWARE MAKE_DDHRESULT( 181 )`
- [L5219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5219) `#define DDERR_NOSURFACELEFT MAKE_DDHRESULT( 182 )`
- [L5226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5226) `#define DDERR_NOCLIPLIST MAKE_DDHRESULT( 205 )`
- [L5232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5232) `#define DDERR_NOCOLORCONVHW MAKE_DDHRESULT( 210 )`
- [L5238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5238) `#define DDERR_NOCOOPERATIVELEVELSET MAKE_DDHRESULT( 212 )`
- [L5243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5243) `#define DDERR_NOCOLORKEY MAKE_DDHRESULT( 215 )`
- [L5249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5249) `#define DDERR_NOCOLORKEYHW MAKE_DDHRESULT( 220 )`
- [L5254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5254) `#define DDERR_NODIRECTDRAWSUPPORT MAKE_DDHRESULT( 222 )`
- [L5260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5260) `#define DDERR_NOEXCLUSIVEMODE MAKE_DDHRESULT( 225 )`
- [L5265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5265) `#define DDERR_NOFLIPHW MAKE_DDHRESULT( 230 )`
- [L5270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5270) `#define DDERR_NOGDI MAKE_DDHRESULT( 240 )`
- [L5276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5276) `#define DDERR_NOMIRRORHW MAKE_DDHRESULT( 250 )`
- [L5281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5281) `#define DDERR_NOTFOUND MAKE_DDHRESULT( 255 )`
- [L5287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5287) `#define DDERR_NOOVERLAYHW MAKE_DDHRESULT( 260 )`
- [L5293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5293) `#define DDERR_OVERLAPPINGRECTS MAKE_DDHRESULT( 270 )`
- [L5299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5299) `#define DDERR_NORASTEROPHW MAKE_DDHRESULT( 280 )`
- [L5305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5305) `#define DDERR_NOROTATIONHW MAKE_DDHRESULT( 290 )`
- [L5311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5311) `#define DDERR_NOSTRETCHHW MAKE_DDHRESULT( 310 )`
- [L5317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5317) `#define DDERR_NOT4BITCOLOR MAKE_DDHRESULT( 316 )`
- [L5323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5323) `#define DDERR_NOT4BITCOLORINDEX MAKE_DDHRESULT( 317 )`
- [L5329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5329) `#define DDERR_NOT8BITCOLOR MAKE_DDHRESULT( 320 )`
- [L5335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5335) `#define DDERR_NOTEXTUREHW MAKE_DDHRESULT( 330 )`
- [L5341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5341) `#define DDERR_NOVSYNCHW MAKE_DDHRESULT( 335 )`
- [L5347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5347) `#define DDERR_NOZBUFFERHW MAKE_DDHRESULT( 340 )`
- [L5353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5353) `#define DDERR_NOZOVERLAYHW MAKE_DDHRESULT( 350 )`
- [L5359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5359) `#define DDERR_OUTOFCAPS MAKE_DDHRESULT( 360 )`
- [L5364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5364) `#define DDERR_OUTOFMEMORY E_OUTOFMEMORY`
- [L5369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5369) `#define DDERR_OUTOFVIDEOMEMORY MAKE_DDHRESULT( 380 )`
- [L5374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5374) `#define DDERR_OVERLAYCANTCLIP MAKE_DDHRESULT( 382 )`
- [L5379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5379) `#define DDERR_OVERLAYCOLORKEYONLYONEACTIVE MAKE_DDHRESULT( 384 )`
- [L5385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5385) `#define DDERR_PALETTEBUSY MAKE_DDHRESULT( 387 )`
- [L5390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5390) `#define DDERR_COLORKEYNOTSET MAKE_DDHRESULT( 400 )`
- [L5395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5395) `#define DDERR_SURFACEALREADYATTACHED MAKE_DDHRESULT( 410 )`
- [L5401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5401) `#define DDERR_SURFACEALREADYDEPENDENT MAKE_DDHRESULT( 420 )`
- [L5407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5407) `#define DDERR_SURFACEBUSY MAKE_DDHRESULT( 430 )`
- [L5416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5416) `#define DDERR_CANTLOCKSURFACE MAKE_DDHRESULT( 435 )`
- [L5421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5421) `#define DDERR_SURFACEISOBSCURED MAKE_DDHRESULT( 440 )`
- [L5428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5428) `#define DDERR_SURFACELOST MAKE_DDHRESULT( 450 )`
- [L5433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5433) `#define DDERR_SURFACENOTATTACHED MAKE_DDHRESULT( 460 )`
- [L5438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5438) `#define DDERR_TOOBIGHEIGHT MAKE_DDHRESULT( 470 )`
- [L5444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5444) `#define DDERR_TOOBIGSIZE MAKE_DDHRESULT( 480 )`
- [L5449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5449) `#define DDERR_TOOBIGWIDTH MAKE_DDHRESULT( 490 )`
- [L5454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5454) `#define DDERR_UNSUPPORTED E_NOTIMPL`
- [L5459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5459) `#define DDERR_UNSUPPORTEDFORMAT MAKE_DDHRESULT( 510 )`
- [L5464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5464) `#define DDERR_UNSUPPORTEDMASK MAKE_DDHRESULT( 520 )`
- [L5469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5469) `#define DDERR_INVALIDSTREAM MAKE_DDHRESULT( 521 )`
- [L5474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5474) `#define DDERR_VERTICALBLANKINPROGRESS MAKE_DDHRESULT( 537 )`
- [L5480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5480) `#define DDERR_WASSTILLDRAWING MAKE_DDHRESULT( 540 )`
- [L5486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5486) `#define DDERR_DDSCAPSCOMPLEXREQUIRED MAKE_DDHRESULT( 542 )`
- [L5492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5492) `#define DDERR_XALIGN MAKE_DDHRESULT( 560 )`
- [L5498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5498) `#define DDERR_INVALIDDIRECTDRAWGUID MAKE_DDHRESULT( 561 )`
- [L5504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5504) `#define DDERR_DIRECTDRAWALREADYCREATED MAKE_DDHRESULT( 562 )`
- [L5510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5510) `#define DDERR_NODIRECTDRAWHW MAKE_DDHRESULT( 563 )`
- [L5515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5515) `#define DDERR_PRIMARYSURFACEALREADYEXISTS MAKE_DDHRESULT( 564 )`
- [L5520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5520) `#define DDERR_NOEMULATION MAKE_DDHRESULT( 565 )`
- [L5525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5525) `#define DDERR_REGIONTOOSMALL MAKE_DDHRESULT( 566 )`
- [L5531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5531) `#define DDERR_CLIPPERISUSINGHWND MAKE_DDHRESULT( 567 )`
- [L5536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5536) `#define DDERR_NOCLIPPERATTACHED MAKE_DDHRESULT( 568 )`
- [L5542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5542) `#define DDERR_NOHWND MAKE_DDHRESULT( 569 )`
- [L5548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5548) `#define DDERR_HWNDSUBCLASSED MAKE_DDHRESULT( 570 )`
- [L5554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5554) `#define DDERR_HWNDALREADYSET MAKE_DDHRESULT( 571 )`
- [L5559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5559) `#define DDERR_NOPALETTEATTACHED MAKE_DDHRESULT( 572 )`
- [L5564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5564) `#define DDERR_NOPALETTEHW MAKE_DDHRESULT( 573 )`
- [L5570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5570) `#define DDERR_BLTFASTCANTCLIP MAKE_DDHRESULT( 574 )`
- [L5575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5575) `#define DDERR_NOBLTHW MAKE_DDHRESULT( 575 )`
- [L5580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5580) `#define DDERR_NODDROPSHW MAKE_DDHRESULT( 576 )`
- [L5585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5585) `#define DDERR_OVERLAYNOTVISIBLE MAKE_DDHRESULT( 577 )`
- [L5591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5591) `#define DDERR_NOOVERLAYDEST MAKE_DDHRESULT( 578 )`
- [L5597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5597) `#define DDERR_INVALIDPOSITION MAKE_DDHRESULT( 579 )`
- [L5602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5602) `#define DDERR_NOTAOVERLAYSURFACE MAKE_DDHRESULT( 580 )`
- [L5608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5608) `#define DDERR_EXCLUSIVEMODEALREADYSET MAKE_DDHRESULT( 581 )`
- [L5613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5613) `#define DDERR_NOTFLIPPABLE MAKE_DDHRESULT( 582 )`
- [L5619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5619) `#define DDERR_CANTDUPLICATE MAKE_DDHRESULT( 583 )`
- [L5625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5625) `#define DDERR_NOTLOCKED MAKE_DDHRESULT( 584 )`
- [L5632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5632) `#define DDERR_CANTCREATEDC MAKE_DDHRESULT( 585 )`
- [L5637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5637) `#define DDERR_NODC MAKE_DDHRESULT( 586 )`
- [L5643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5643) `#define DDERR_WRONGMODE MAKE_DDHRESULT( 587 )`
- [L5649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5649) `#define DDERR_IMPLICITLYCREATED MAKE_DDHRESULT( 588 )`
- [L5654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5654) `#define DDERR_NOTPALETTIZED MAKE_DDHRESULT( 589 )`
- [L5660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5660) `#define DDERR_UNSUPPORTEDMODE MAKE_DDHRESULT( 590 )`
- [L5666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5666) `#define DDERR_NOMIPMAPHW MAKE_DDHRESULT( 591 )`
- [L5672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5672) `#define DDERR_INVALIDSURFACETYPE MAKE_DDHRESULT( 592 )`
- [L5678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5678) `#define DDERR_NOOPTIMIZEHW MAKE_DDHRESULT( 600 )`
- [L5683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5683) `#define DDERR_NOTLOADED MAKE_DDHRESULT( 601 )`
- [L5689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5689) `#define DDERR_NOFOCUSWINDOW MAKE_DDHRESULT( 602 )`
- [L5694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5694) `#define DDERR_NOTONMIPMAPSUBLEVEL MAKE_DDHRESULT( 603 )`
- [L5700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5700) `#define DDERR_DCALREADYCREATED MAKE_DDHRESULT( 620 )`
- [L5706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5706) `#define DDERR_NONONLOCALVIDMEM MAKE_DDHRESULT( 630 )`
- [L5711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5711) `#define DDERR_CANTPAGELOCK MAKE_DDHRESULT( 640 )`
- [L5717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5717) `#define DDERR_CANTPAGEUNLOCK MAKE_DDHRESULT( 660 )`
- [L5722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5722) `#define DDERR_NOTPAGELOCKED MAKE_DDHRESULT( 680 )`
- [L5727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5727) `#define DDERR_MOREDATA MAKE_DDHRESULT( 690 )`
- [L5732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5732) `#define DDERR_EXPIRED MAKE_DDHRESULT( 691 )`
- [L5737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5737) `#define DDERR_TESTFINISHED MAKE_DDHRESULT( 692 )`
- [L5742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5742) `#define DDERR_NEWMODE MAKE_DDHRESULT( 693 )`
- [L5747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5747) `#define DDERR_D3DNOTINITIALIZED MAKE_DDHRESULT( 694 )`
- [L5752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5752) `#define DDERR_VIDEONOTACTIVE MAKE_DDHRESULT( 695 )`
- [L5757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5757) `#define DDERR_NOMONITORINFORMATION MAKE_DDHRESULT( 696 )`
- [L5762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5762) `#define DDERR_NODRIVERSUPPORT MAKE_DDHRESULT( 697 )`
- [L5768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5768) `#define DDERR_DEVICEDOESNTOWNSURFACE MAKE_DDHRESULT( 699 )`
- [L5776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5776) `#define DDERR_NOTINITIALIZED CO_E_NOTINITIALIZED`
- [L5782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5782) `#ifdef __cplusplus`
- [L5784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5784) `#endif`
- [L5786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5786) `#ifdef ENABLE_NAMELESS_UNION_PRAGMA`
- [L5788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5788) `#endif`
- [L5790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L5790) `#endif`


## Function list
- [L972–999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L972-L999) `DECLARE_INTERFACE_( IDirectDraw, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1056–1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1056-L1085) `DECLARE_INTERFACE_( IDirectDraw2, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1143–1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1143-L1177) `DECLARE_INTERFACE_( IDirectDraw4, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1243–1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1243-L1279) `DECLARE_INTERFACE_( IDirectDraw7, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1353–1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1353-L1364) `DECLARE_INTERFACE_( IDirectDrawPalette, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1393–1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1393-L1406) `DECLARE_INTERFACE_( IDirectDrawClipper, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1438–1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1438-L1478) `DECLARE_INTERFACE_( IDirectDrawSurface, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1561–1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1561-L1605) `DECLARE_INTERFACE_( IDirectDrawSurface2, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1694–1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1694-L1740) `DECLARE_INTERFACE_( IDirectDrawSurface3, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1831–1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1831-L1883) `DECLARE_INTERFACE_( IDirectDrawSurface4, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L1984–2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1984-L2041) `DECLARE_INTERFACE_( IDirectDrawSurface7, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L2152–2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2152-L2161) `DECLARE_INTERFACE_( IDirectDrawColorControl, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)
- [L2186–2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2186-L2195) `DECLARE_INTERFACE_( IDirectDrawGammaControl, IUnknown )` → [`DECLARE_INTERFACE_`](../../../symbols/f9.md#sym-f9eadd0cf40df0139f3ff238958b2f367292644a)


### DECLARE_INTERFACE_ — [L972–999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L972-L999)

`DECLARE_INTERFACE_( IDirectDraw, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1056–1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1056-L1085)

`DECLARE_INTERFACE_( IDirectDraw2, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1143–1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1143-L1177)

`DECLARE_INTERFACE_( IDirectDraw4, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1243–1279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1243-L1279)

`DECLARE_INTERFACE_( IDirectDraw7, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1353–1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1353-L1364)

`DECLARE_INTERFACE_( IDirectDrawPalette, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1393–1406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1393-L1406)

`DECLARE_INTERFACE_( IDirectDrawClipper, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1438–1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1438-L1478)

`DECLARE_INTERFACE_( IDirectDrawSurface, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1561–1605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1561-L1605)

`DECLARE_INTERFACE_( IDirectDrawSurface2, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1694–1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1694-L1740)

`DECLARE_INTERFACE_( IDirectDrawSurface3, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1831–1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1831-L1883)

`DECLARE_INTERFACE_( IDirectDrawSurface4, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L1984–2041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1984-L2041)

`DECLARE_INTERFACE_( IDirectDrawSurface7, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L2152–2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2152-L2161)

`DECLARE_INTERFACE_( IDirectDrawColorControl, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DECLARE_INTERFACE_ — [L2186–2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2186-L2195)

`DECLARE_INTERFACE_( IDirectDrawGammaControl, IUnknown )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


## Global, member initializer and inline expression evidence
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L34) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L34) **unary_expression** `!defined( _NO_COM )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L39) **binary_expression** `!defined( NT_BUILD_ENVIRONMENT ) && !defined(WINNT)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L39) **unary_expression** `!defined( NT_BUILD_ENVIRONMENT )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L39) **unary_expression** `!defined(WINNT)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L59) **binary_expression** `defined(__cplusplus) \|\| !defined(NONAMELESSUNION)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L59) **unary_expression** `!defined(NONAMELESSUNION)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L84) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L84) **unary_expression** `!defined( _NO_COM )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L86) **call_expression** `DEFINE_GUID( CLSID_DirectDraw, 0xD7B70EE0,0x4340,0x11CF,0xB0,0x63,0x00,0x20,0xAF,0xC2,0xCD,0x35 )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L87) **call_expression** `DEFINE_GUID( CLSID_DirectDraw7, 0x3c305196,0x50db,0x11d3,0x9c,0xfe,0x00,0xc0,0x4f,0xd9,0x30,0xc5 )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L88) **call_expression** `DEFINE_GUID( CLSID_DirectDrawClipper, 0x593817A0,0x7DB3,0x11CF,0xA2,0xDE,0x00,0xAA,0x00,0xb9,0x33,0x56 )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L89) **call_expression** `DEFINE_GUID( IID_IDirectDraw, 0x6C14DB80,0xA733,0x11CE,0xA5,0x21,0x00,0x20,0xAF,0x0B,0xE5,0x60 )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L90) **call_expression** `DEFINE_GUID( IID_IDirectDraw2, 0xB3A6F3E0,0x2B43,0x11CF,0xA2,0xDE,0x00,0xAA,0x00,0xB9,0x33,0x56 )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L91) **call_expression** `DEFINE_GUID( IID_IDirectDraw4, 0x9c59509a,0x39bd,0x11d1,0x8c,0x4a,0x00,0xc0,0x4f,0xd9,0x30,0xc5 )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L92) **call_expression** `DEFINE_GUID( IID_IDirectDraw7, 0x15e65ec0,0x3b9c,0x11d2,0xb9,0x2f,0x00,0x60,0x97,0x97,0xea,0x5b )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L93) **call_expression** `DEFINE_GUID( IID_IDirectDrawSurface, 0x6C14DB81,0xA733,0x11CE,0xA5,0x21,0x00,0x20,0xAF,0x0B,0xE5,0x60 )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L94) **call_expression** `DEFINE_GUID( IID_IDirectDrawSurface2, 0x57805885,0x6eec,0x11cf,0x94,0x41,0xa8,0x23,0x03,0xc1,0x0e,0x27 )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L95) **call_expression** `DEFINE_GUID( IID_IDirectDrawSurface3, 0xDA044E00,0x69B2,0x11D0,0xA1,0xD5,0x00,0xAA,0x00,0xB8,0xDF,0xBB )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L96) **call_expression** `DEFINE_GUID( IID_IDirectDrawSurface4, 0x0B2B8630,0xAD35,0x11D0,0x8E,0xA6,0x00,0x60,0x97,0x97,0xEA,0x5B )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L97) **call_expression** `DEFINE_GUID( IID_IDirectDrawSurface7, 0x06675a80,0x3b9b,0x11d2,0xb9,0x2f,0x00,0x60,0x97,0x97,0xea,0x5b )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L98) **call_expression** `DEFINE_GUID( IID_IDirectDrawPalette, 0x6C14DB84,0xA733,0x11CE,0xA5,0x21,0x00,0x20,0xAF,0x0B,0xE5,0x60 )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L99) **call_expression** `DEFINE_GUID( IID_IDirectDrawClipper, 0x6C14DB85,0xA733,0x11CE,0xA5,0x21,0x00,0x20,0xAF,0x0B,0xE5,0x60 )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L100) **call_expression** `DEFINE_GUID( IID_IDirectDrawColorControl, 0x4B9F0EE0,0x0D7E,0x11D0,0x9B,0x06,0x00,0xA0,0xC9,0x03,0xA3,0xB8 )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L101) **call_expression** `DEFINE_GUID( IID_IDirectDrawGammaControl, 0x69C11C3E,0xB46B,0x11D1,0xAD,0x7A,0x00,0xC0,0x4F,0xC2,0x9B,0x4E )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L140) **binary_expression** `(defined (WIN32) \|\| defined( _WIN32 ) ) && !defined( _NO_COM )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L140) **binary_expression** `defined (WIN32) \|\| defined( _WIN32 )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L140) **unary_expression** `!defined( _NO_COM )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L149) **binary_expression** `!defined(HMONITOR_DECLARED) && (WINVER < 0x0500)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L149) **binary_expression** `WINVER < 0x0500`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L149) **unary_expression** `!defined(HMONITOR_DECLARED)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L151) **call_expression** `DECLARE_HANDLE(HMONITOR)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L210) **binary_expression** `defined(WINNT) \|\| !defined(WIN32)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L210) **unary_expression** `!defined(WIN32)`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L682) **binary_expression** `DIRECTDRAW_VERSION <= 0x300`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L684) **binary_expression** `DIRECTDRAW_VERSION <= 0x500`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L686) **binary_expression** `DIRECTDRAW_VERSION <= 0x600`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L969) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L969) **unary_expression** `!defined( _NO_COM )`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1001) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1001) **unary_expression** `!defined(__cplusplus)`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1053) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1053) **unary_expression** `!defined( _NO_COM )`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1086) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1086) **unary_expression** `!defined(__cplusplus)`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1140) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1140) **unary_expression** `!defined( _NO_COM )`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1178) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1178) **unary_expression** `!defined(__cplusplus)`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1240) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1240) **unary_expression** `!defined( _NO_COM )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1280) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1280) **unary_expression** `!defined(__cplusplus)`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1350) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1350) **unary_expression** `!defined( _NO_COM )`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1366) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1366) **unary_expression** `!defined(__cplusplus)`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1390) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1390) **unary_expression** `!defined( _NO_COM )`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1408) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1408) **unary_expression** `!defined(__cplusplus)`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1435) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L1435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1435) **unary_expression** `!defined( _NO_COM )`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1480) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1480) **unary_expression** `!defined(__cplusplus)`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1607) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1607) **unary_expression** `!defined(__cplusplus)`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1742) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1742) **unary_expression** `!defined(__cplusplus)`
- [L1885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1885) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L1885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L1885) **unary_expression** `!defined(__cplusplus)`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2043) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L2043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2043) **unary_expression** `!defined(__cplusplus)`
- [L2149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2149) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L2149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2149) **unary_expression** `!defined( _NO_COM )`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2163) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2163) **unary_expression** `!defined(__cplusplus)`
- [L2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2183) **binary_expression** `defined( _WIN32 ) && !defined( _NO_COM )`
- [L2183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2183) **unary_expression** `!defined( _NO_COM )`
- [L2197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2197) **binary_expression** `!defined(__cplusplus) \|\| defined(CINTERFACE)`
- [L2197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L2197) **unary_expression** `!defined(__cplusplus)`
- [L3422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L3422) **binary_expression** `DIRECTDRAW_VERSION < 0x0600`


## Call-name cross-reference candidates
- [`DECLARE_HANDLE`](../../../symbols/5e.md#sym-5e52298e366db55054435ff9cb61117e12b6c74c): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L151)
- [`DEFINE_GUID`](../../../symbols/8c.md#sym-8cf309a10b07b2c5dea50178f38010ad4ef17606): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L86), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L87), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L94), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L95), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L96), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L97), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L98), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L99), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L100), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L101)


## Lexical fallback (review macro or parser coverage)
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L68) `((DWORD)(BYTE)(ch0) \| ((DWORD)(BYTE)(ch1) << 8) \| \`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L69) `((DWORD)(BYTE)(ch2) << 16) \| ((DWORD)(BYTE)(ch3) << 24 ))`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L118) `typedef struct IDirectDraw FAR *LPDIRECTDRAW;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L119) `typedef struct IDirectDraw2 FAR *LPDIRECTDRAW2;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L120) `typedef struct IDirectDraw4 FAR *LPDIRECTDRAW4;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L121) `typedef struct IDirectDraw7 FAR *LPDIRECTDRAW7;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L122) `typedef struct IDirectDrawSurface FAR *LPDIRECTDRAWSURFACE;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L123) `typedef struct IDirectDrawSurface2 FAR *LPDIRECTDRAWSURFACE2;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L124) `typedef struct IDirectDrawSurface3 FAR *LPDIRECTDRAWSURFACE3;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L125) `typedef struct IDirectDrawSurface4 FAR *LPDIRECTDRAWSURFACE4;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L126) `typedef struct IDirectDrawSurface7 FAR *LPDIRECTDRAWSURFACE7;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L127) `typedef struct IDirectDrawPalette FAR *LPDIRECTDRAWPALETTE;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L128) `typedef struct IDirectDrawClipper FAR *LPDIRECTDRAWCLIPPER;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L129) `typedef struct IDirectDrawColorControl FAR *LPDIRECTDRAWCOLORCONTROL;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L130) `typedef struct IDirectDrawGammaControl FAR *LPDIRECTDRAWGAMMACONTROL;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L132) `typedef struct _DDFXROP FAR *LPDDFXROP;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L133) `typedef struct _DDSURFACEDESC FAR *LPDDSURFACEDESC;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L134) `typedef struct _DDSURFACEDESC2 FAR *LPDDSURFACEDESC2;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L135) `typedef struct _DDCOLORCONTROL FAR *LPDDCOLORCONTROL;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L142) `typedef BOOL (FAR PASCAL * LPDDENUMCALLBACKA)(GUID FAR *, LPSTR, LPSTR, LPVOID);`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L143) `typedef BOOL (FAR PASCAL * LPDDENUMCALLBACKW)(GUID FAR *, LPWSTR, LPWSTR, LPVOID);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L153) `typedef BOOL (FAR PASCAL * LPDDENUMCALLBACKEXA)(GUID FAR *, LPSTR, LPSTR, LPVOID, HMONITOR);`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L154) `typedef BOOL (FAR PASCAL * LPDDENUMCALLBACKEXW)(GUID FAR *, LPWSTR, LPWSTR, LPVOID, HMONITOR);`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L157) `typedef HRESULT (WINAPI * LPDIRECTDRAWENUMERATEEXA)( LPDDENUMCALLBACKEXA lpCallback, LPVOID lpContext, DWORD dwFlags);`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L158) `typedef HRESULT (WINAPI * LPDIRECTDRAWENUMERATEEXW)( LPDDENUMCALLBACKEXW lpCallback, LPVOID lpContext, DWORD dwFlags);`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L173) `extern HRESULT WINAPI DirectDrawCreate( GUID FAR *lpGUID, LPDIRECTDRAW FAR *lplpDD, IUnknown FAR *pUnkOuter );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L174) `extern HRESULT WINAPI DirectDrawCreateEx( GUID FAR * lpGuid, LPVOID *lplpDD, REFIID iid,IUnknown FAR *pUnkOuter );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L175) `extern HRESULT WINAPI DirectDrawCreateClipper( DWORD dwFlags, LPDIRECTDRAWCLIPPER FAR *lplpDDClipper, IUnknown FAR *pUnkOuter );`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L215) `typedef HRESULT (FAR PASCAL * LPDDENUMMODESCALLBACK)(LPDDSURFACEDESC, LPVOID);`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L216) `typedef HRESULT (FAR PASCAL * LPDDENUMMODESCALLBACK2)(LPDDSURFACEDESC2, LPVOID);`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L217) `typedef HRESULT (FAR PASCAL * LPDDENUMSURFACESCALLBACK)(LPDIRECTDRAWSURFACE, LPDDSURFACEDESC, LPVOID);`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/ddraw.h#L218) `typedef HRESULT (FAR PASCAL * LPDDENUMSURFACESCALLBACK2)(LPDIRECTDRAWSURFACE4, LPDDSURFACEDESC2, LPVOID);`
