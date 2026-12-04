# RanSource/Tik/DXInclude/dxtrans.h — part 3

[Back to file index](dxtrans.h.md)

- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L989) `#define IDXTransform_Execute(This,pRequestID,pClipBnds,pPlacement) \`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L992) `#define IDXTransform_MapBoundsIn2Out(This,pInBounds,ulNumInBnds,ulOutIndex,pOutBounds) \`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L995) `#define IDXTransform_MapBoundsOut2In(This,ulOutIndex,pOutBounds,ulInIndex,pInBounds) \`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L998) `#define IDXTransform_SetMiscFlags(This,dwMiscFlags) \`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1001) `#define IDXTransform_GetMiscFlags(This,pdwMiscFlags) \`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1004) `#define IDXTransform_GetInOutInfo(This,bIsOutput,ulIndex,pdwFlags,pIDs,pcIDs,ppUnkCurrentObject) \`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1007) `#define IDXTransform_SetQuality(This,fQuality) \`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1010) `#define IDXTransform_GetQuality(This,fQuality) \`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1013) `#endif`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1016) `#endif`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1146) `#endif`
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1149) `#ifndef __IDXSurfacePick_INTERFACE_DEFINED__`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1150) `#define __IDXSurfacePick_INTERFACE_DEFINED__`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1158) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1171) `#else`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1204) `#ifdef COBJMACROS`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1207) `#define IDXSurfacePick_QueryInterface(This,riid,ppvObject) \`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1210) `#define IDXSurfacePick_AddRef(This) \`
- [L1213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1213) `#define IDXSurfacePick_Release(This) \`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1217) `#define IDXSurfacePick_PointPick(This,pPoint,pulInputSurfaceIndex,pInputPoint) \`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1220) `#endif`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1223) `#endif`
- [L1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1242) `#endif`
- [L1245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1245) `#ifndef __IDXTBindHost_INTERFACE_DEFINED__`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1246) `#define __IDXTBindHost_INTERFACE_DEFINED__`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1254) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1265) `#else`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1296) `#ifdef COBJMACROS`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1299) `#define IDXTBindHost_QueryInterface(This,riid,ppvObject) \`
- [L1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1302) `#define IDXTBindHost_AddRef(This) \`
- [L1305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1305) `#define IDXTBindHost_Release(This) \`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1309) `#define IDXTBindHost_SetBindHost(This,pBindHost) \`
- [L1312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1312) `#endif`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1315) `#endif`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1332) `#endif`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1349) `#ifdef __cplusplus`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1358) `#else`
- [L1368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1368) `#endif`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1374) `#ifndef __IDXTaskManager_INTERFACE_DEFINED__`
- [L1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1375) `#define __IDXTaskManager_INTERFACE_DEFINED__`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1383) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1422) `#else`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1488) `#ifdef COBJMACROS`
- [L1491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1491) `#define IDXTaskManager_QueryInterface(This,riid,ppvObject) \`
- [L1494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1494) `#define IDXTaskManager_AddRef(This) \`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1497) `#define IDXTaskManager_Release(This) \`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1501) `#define IDXTaskManager_QueryNumProcessors(This,pulNumProc) \`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1504) `#define IDXTaskManager_SetThreadPoolSize(This,ulNumThreads) \`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1507) `#define IDXTaskManager_GetThreadPoolSize(This,pulNumThreads) \`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1510) `#define IDXTaskManager_SetConcurrencyLimit(This,ulNumThreads) \`
- [L1513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1513) `#define IDXTaskManager_GetConcurrencyLimit(This,pulNumThreads) \`
- [L1516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1516) `#define IDXTaskManager_ScheduleTasks(This,TaskInfo,Events,TaskIDs,ulNumTasks,ulWaitPeriod) \`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1519) `#define IDXTaskManager_TerminateTasks(This,TaskIDs,ulCount,ulTimeOut) \`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1522) `#define IDXTaskManager_TerminateRequest(This,RequestID,ulTimeOut) \`
- [L1525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1525) `#endif`
- [L1528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1528) `#endif`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1636) `#endif`
- [L1642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1642) `#ifdef __cplusplus`
- [L1702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1702) `#else`
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1727) `#endif`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1736) `#define DX_MAX_RUN_INFO_COUNT ( 128 )`
- [L1739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1739) `#if 0`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1745) `#endif`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1768) `#ifndef __IDXSurfaceFactory_INTERFACE_DEFINED__`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1769) `#define __IDXSurfaceFactory_INTERFACE_DEFINED__`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1777) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1840) `#else`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1929) `#ifdef COBJMACROS`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1932) `#define IDXSurfaceFactory_QueryInterface(This,riid,ppvObject) \`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1935) `#define IDXSurfaceFactory_AddRef(This) \`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1938) `#define IDXSurfaceFactory_Release(This) \`
- [L1942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1942) `#define IDXSurfaceFactory_CreateSurface(This,pDirectDraw,pDDSurfaceDesc,pFormatID,pBounds,dwFlags,punkOuter,riid,ppDXSurface) \`
- [L1945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1945) `#define IDXSurfaceFactory_CreateFromDDSurface(This,pDDrawSurface,pFormatID,dwFlags,punkOuter,riid,ppDXSurface) \`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1948) `#define IDXSurfaceFactory_LoadImage(This,pszFileName,pDirectDraw,pDDSurfaceDesc,pFormatID,riid,ppDXSurface) \`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1951) `#define IDXSurfaceFactory_LoadImageFromStream(This,pStream,pDirectDraw,pDDSurfaceDesc,pFormatID,riid,ppDXSurface) \`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1954) `#define IDXSurfaceFactory_CopySurfaceToNewFormat(This,pSrc,pDirectDraw,pDDSurfaceDesc,pDestFormatID,ppNewSurface) \`
- [L1957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1957) `#define IDXSurfaceFactory_CreateD3DRMTexture(This,pSrc,pDirectDraw,pD3DRM3,riid,ppTexture3) \`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1960) `#define IDXSurfaceFactory_BitBlt(This,pDest,pPlacement,pSrc,pClipBounds,dwFlags) \`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1963) `#endif`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1966) `#endif`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2089) `#endif`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2107) `#ifndef __IDXSurfaceModifier_INTERFACE_DEFINED__`
- [L2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2108) `#define __IDXSurfaceModifier_INTERFACE_DEFINED__`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2116) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L2167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2167) `#else`
- [L2250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2250) `#ifdef COBJMACROS`
- [L2253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2253) `#define IDXSurfaceModifier_QueryInterface(This,riid,ppvObject) \`
- [L2256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2256) `#define IDXSurfaceModifier_AddRef(This) \`
- [L2259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2259) `#define IDXSurfaceModifier_Release(This) \`
- [L2263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2263) `#define IDXSurfaceModifier_SetFillColor(This,Color) \`
- [L2266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2266) `#define IDXSurfaceModifier_GetFillColor(This,pColor) \`
- [L2269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2269) `#define IDXSurfaceModifier_SetBounds(This,pBounds) \`
- [L2272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2272) `#define IDXSurfaceModifier_SetBackground(This,pSurface) \`
- [L2275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2275) `#define IDXSurfaceModifier_GetBackground(This,ppSurface) \`
- [L2278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2278) `#define IDXSurfaceModifier_SetCompositeOperation(This,CompOp) \`
- [L2281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2281) `#define IDXSurfaceModifier_GetCompositeOperation(This,pCompOp) \`
- [L2284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2284) `#define IDXSurfaceModifier_SetForeground(This,pSurface,bTile,pOrigin) \`
- [L2287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2287) `#define IDXSurfaceModifier_GetForeground(This,ppSurface,pbTile,pOrigin) \`
- [L2290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2290) `#define IDXSurfaceModifier_SetOpacity(This,Opacity) \`
- [L2293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2293) `#define IDXSurfaceModifier_GetOpacity(This,pOpacity) \`
- [L2296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2296) `#define IDXSurfaceModifier_SetLookup(This,pLookupTable) \`
- [L2299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2299) `#define IDXSurfaceModifier_GetLookup(This,ppLookupTable) \`
- [L2302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2302) `#endif`
- [L2305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2305) `#endif`
- [L2470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2470) `#endif`
- [L2527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2527) `#ifndef __IDXSurface_INTERFACE_DEFINED__`
- [L2528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2528) `#define __IDXSurface_INTERFACE_DEFINED__`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2536) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L2587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2587) `#else`
- [L2680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2680) `#ifdef COBJMACROS`
- [L2683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2683) `#define IDXSurface_QueryInterface(This,riid,ppvObject) \`
- [L2686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2686) `#define IDXSurface_AddRef(This) \`
- [L2689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2689) `#define IDXSurface_Release(This) \`
- [L2693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2693) `#define IDXSurface_GetGenerationId(This,pID) \`
- [L2696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2696) `#define IDXSurface_IncrementGenerationId(This,bRefresh) \`
- [L2699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2699) `#define IDXSurface_GetObjectSize(This,pcbSize) \`
- [L2703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2703) `#define IDXSurface_GetPixelFormat(This,pFormatID,pSampleFormatEnum) \`
- [L2706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2706) `#define IDXSurface_GetBounds(This,pBounds) \`
- [L2709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2709) `#define IDXSurface_GetStatusFlags(This,pdwStatusFlags) \`
- [L2712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2712) `#define IDXSurface_SetStatusFlags(This,dwStatusFlags) \`
- [L2715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2715) `#define IDXSurface_LockSurface(This,pBounds,ulTimeOut,dwFlags,riid,ppPointer,pulGenerationId) \`
- [L2718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2718) `#define IDXSurface_GetDirectDrawSurface(This,riid,ppSurface) \`
- [L2721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2721) `#define IDXSurface_GetColorKey(This,pColorKey) \`
- [L2724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2724) `#define IDXSurface_SetColorKey(This,ColorKey) \`
- [L2727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2727) `#define IDXSurface_LockSurfaceDC(This,pBounds,ulTimeOut,dwFlags,ppDCLock) \`
- [L2730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2730) `#define IDXSurface_SetAppData(This,dwAppData) \`
- [L2733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2733) `#define IDXSurface_GetAppData(This,pdwAppData) \`
- [L2736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2736) `#endif`
- [L2739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2739) `#endif`
- [L2886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2886) `#endif`
- [L2889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2889) `#ifndef __IDXSurfaceInit_INTERFACE_DEFINED__`
- [L2890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2890) `#define __IDXSurfaceInit_INTERFACE_DEFINED__`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2898) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L2913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2913) `#else`
- [L2948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2948) `#ifdef COBJMACROS`
- [L2951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2951) `#define IDXSurfaceInit_QueryInterface(This,riid,ppvObject) \`
- [L2954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2954) `#define IDXSurfaceInit_AddRef(This) \`
- [L2957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2957) `#define IDXSurfaceInit_Release(This) \`
- [L2961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2961) `#define IDXSurfaceInit_InitSurface(This,pDirectDraw,pDDSurfaceDesc,pFormatID,pBounds,dwFlags) \`
- [L2964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2964) `#endif`
- [L2967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2967) `#endif`
- [L2988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2988) `#endif`
- [L2991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2991) `#ifndef __IDXARGBSurfaceInit_INTERFACE_DEFINED__`
- [L2992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2992) `#define __IDXARGBSurfaceInit_INTERFACE_DEFINED__`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3000) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L3016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3016) `#else`
- [L3061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3061) `#ifdef COBJMACROS`
- [L3064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3064) `#define IDXARGBSurfaceInit_QueryInterface(This,riid,ppvObject) \`
- [L3067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3067) `#define IDXARGBSurfaceInit_AddRef(This) \`
- [L3070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3070) `#define IDXARGBSurfaceInit_Release(This) \`
- [L3074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3074) `#define IDXARGBSurfaceInit_InitSurface(This,pDirectDraw,pDDSurfaceDesc,pFormatID,pBounds,dwFlags) \`
- [L3078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3078) `#define IDXARGBSurfaceInit_InitFromDDSurface(This,pDDrawSurface,pFormatID,dwFlags) \`
- [L3081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3081) `#define IDXARGBSurfaceInit_InitFromRawSurface(This,pRawSurface) \`
- [L3084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3084) `#endif`
- [L3087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3087) `#endif`
- [L3118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3118) `#endif`
- [L3151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3151) `#ifndef __IDXARGBReadPtr_INTERFACE_DEFINED__`
- [L3152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3152) `#define __IDXARGBReadPtr_INTERFACE_DEFINED__`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3160) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L3202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3202) `#else`
- [L3272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3272) `#ifdef COBJMACROS`
- [L3275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3275) `#define IDXARGBReadPtr_QueryInterface(This,riid,ppvObject) \`
- [L3278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3278) `#define IDXARGBReadPtr_AddRef(This) \`
- [L3281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3281) `#define IDXARGBReadPtr_Release(This) \`
- [L3285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3285) `#define IDXARGBReadPtr_GetSurface(This,riid,ppSurface) \`
- [L3288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3288) `#define IDXARGBReadPtr_GetNativeType(This,pInfo) \`
- [L3291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3291) `#define IDXARGBReadPtr_Move(This,cSamples) \`
- [L3294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3294) `#define IDXARGBReadPtr_MoveToRow(This,y) \`
- [L3297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3297) `#define IDXARGBReadPtr_MoveToXY(This,x,y) \`
- [L3300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3300) `#define IDXARGBReadPtr_MoveAndGetRunInfo(This,Row,ppInfo) \`
- [L3303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3303) `#define IDXARGBReadPtr_Unpack(This,pSamples,cSamples,bMove) \`
- [L3306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3306) `#define IDXARGBReadPtr_UnpackPremult(This,pSamples,cSamples,bMove) \`
- [L3309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3309) `#define IDXARGBReadPtr_UnpackRect(This,pRectDesc) \`
- [L3312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3312) `#endif`
- [L3315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3315) `#endif`
- [L3435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3435) `#endif`
- [L3438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3438) `#ifndef __IDXARGBReadWritePtr_INTERFACE_DEFINED__`
- [L3439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3439) `#define __IDXARGBReadWritePtr_INTERFACE_DEFINED__`
- [L3447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3447) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L3498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3498) `#else`
- [L3620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3620) `#ifdef COBJMACROS`
- [L3623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3623) `#define IDXARGBReadWritePtr_QueryInterface(This,riid,ppvObject) \`
- [L3626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3626) `#define IDXARGBReadWritePtr_AddRef(This) \`
- [L3629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3629) `#define IDXARGBReadWritePtr_Release(This) \`
- [L3633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3633) `#define IDXARGBReadWritePtr_GetSurface(This,riid,ppSurface) \`
- [L3636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3636) `#define IDXARGBReadWritePtr_GetNativeType(This,pInfo) \`
- [L3639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3639) `#define IDXARGBReadWritePtr_Move(This,cSamples) \`
- [L3642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3642) `#define IDXARGBReadWritePtr_MoveToRow(This,y) \`
- [L3645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3645) `#define IDXARGBReadWritePtr_MoveToXY(This,x,y) \`
- [L3648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3648) `#define IDXARGBReadWritePtr_MoveAndGetRunInfo(This,Row,ppInfo) \`
- [L3651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3651) `#define IDXARGBReadWritePtr_Unpack(This,pSamples,cSamples,bMove) \`
- [L3654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3654) `#define IDXARGBReadWritePtr_UnpackPremult(This,pSamples,cSamples,bMove) \`
- [L3657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3657) `#define IDXARGBReadWritePtr_UnpackRect(This,pRectDesc) \`
- [L3661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3661) `#define IDXARGBReadWritePtr_PackAndMove(This,pSamples,cSamples) \`
- [L3664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3664) `#define IDXARGBReadWritePtr_PackPremultAndMove(This,pSamples,cSamples) \`
- [L3667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3667) `#define IDXARGBReadWritePtr_PackRect(This,pRectDesc) \`
- [L3670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3670) `#define IDXARGBReadWritePtr_CopyAndMoveBoth(This,pScratchBuffer,pSrc,cSamples,bIsOpaque) \`
- [L3673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3673) `#define IDXARGBReadWritePtr_CopyRect(This,pScratchBuffer,pDestRect,pSrc,pSrcOrigin,bIsOpaque) \`
- [L3676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3676) `#define IDXARGBReadWritePtr_FillAndMove(This,pScratchBuffer,SampVal,cSamples,bDoOver) \`
- [L3679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3679) `#define IDXARGBReadWritePtr_FillRect(This,pRect,SampVal,bDoOver) \`
- [L3682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3682) `#define IDXARGBReadWritePtr_OverSample(This,pOverDesc) \`
- [L3685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3685) `#define IDXARGBReadWritePtr_OverArrayAndMove(This,pScratchBuffer,pSrc,cSamples) \`
- [L3688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3688) `#endif`
- [L3691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3691) `#endif`
- [L3820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3820) `#endif`
- [L3823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3823) `#ifndef __IDXDCLock_INTERFACE_DEFINED__`
- [L3824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3824) `#define __IDXDCLock_INTERFACE_DEFINED__`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3832) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L3842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3842) `#else`
- [L3872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3872) `#ifdef COBJMACROS`
- [L3875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3875) `#define IDXDCLock_QueryInterface(This,riid,ppvObject) \`
- [L3878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3878) `#define IDXDCLock_AddRef(This) \`
- [L3881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3881) `#define IDXDCLock_Release(This) \`
- [L3885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3885) `#define IDXDCLock_GetDC(This) \`
- [L3888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3888) `#endif`
- [L3891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3891) `#endif`
- [L3907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3907) `#endif`
- [L3910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3910) `#ifndef __IDXTScaleOutput_INTERFACE_DEFINED__`
- [L3911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3911) `#define __IDXTScaleOutput_INTERFACE_DEFINED__`
- [L3919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3919) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L3931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3931) `#else`
- [L3963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3963) `#ifdef COBJMACROS`
- [L3966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3966) `#define IDXTScaleOutput_QueryInterface(This,riid,ppvObject) \`
- [L3969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3969) `#define IDXTScaleOutput_AddRef(This) \`
- [L3972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3972) `#define IDXTScaleOutput_Release(This) \`
- [L3976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3976) `#define IDXTScaleOutput_SetOutputSize(This,OutSize,bMaintainAspect) \`
- [L3979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3979) `#endif`
- [L3982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3982) `#endif`
- [L4000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4000) `#endif`
- [L4003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4003) `#ifndef __IDXGradient_INTERFACE_DEFINED__`
- [L4004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4004) `#define __IDXGradient_INTERFACE_DEFINED__`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4012) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L4028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4028) `#else`
- [L4070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4070) `#ifdef COBJMACROS`
- [L4073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4073) `#define IDXGradient_QueryInterface(This,riid,ppvObject) \`
- [L4076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4076) `#define IDXGradient_AddRef(This) \`
- [L4079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4079) `#define IDXGradient_Release(This) \`
- [L4083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4083) `#define IDXGradient_SetOutputSize(This,OutSize,bMaintainAspect) \`
- [L4087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4087) `#define IDXGradient_SetGradient(This,StartColor,EndColor,bHorizontal) \`
- [L4090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4090) `#define IDXGradient_GetOutputSize(This,pOutSize) \`
- [L4093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4093) `#endif`
- [L4096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4096) `#endif`
- [L4127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4127) `#endif`
- [L4130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4130) `#ifndef __IDXTScale_INTERFACE_DEFINED__`
- [L4131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4131) `#define __IDXTScale_INTERFACE_DEFINED__`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4139) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L4158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4158) `#else`
- [L4199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4199) `#ifdef COBJMACROS`
- [L4202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4202) `#define IDXTScale_QueryInterface(This,riid,ppvObject) \`
- [L4205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4205) `#define IDXTScale_AddRef(This) \`
- [L4208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4208) `#define IDXTScale_Release(This) \`
- [L4212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4212) `#define IDXTScale_SetScales(This,Scales) \`
- [L4215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4215) `#define IDXTScale_GetScales(This,Scales) \`
- [L4218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4218) `#define IDXTScale_ScaleFitToSize(This,pClipBounds,FitToSize,bMaintainAspect) \`
- [L4221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4221) `#endif`
- [L4224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4224) `#endif`
- [L4267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4267) `#endif`
- [L4293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4293) `#ifndef __IDXEffect_INTERFACE_DEFINED__`
- [L4294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4294) `#define __IDXEffect_INTERFACE_DEFINED__`
- [L4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4302) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L4328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4328) `#else`
- [L4408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4408) `#ifdef COBJMACROS`
- [L4411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4411) `#define IDXEffect_QueryInterface(This,riid,ppvObject) \`
- [L4414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4414) `#define IDXEffect_AddRef(This) \`
- [L4417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4417) `#define IDXEffect_Release(This) \`
- [L4421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4421) `#define IDXEffect_GetTypeInfoCount(This,pctinfo) \`
- [L4424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4424) `#define IDXEffect_GetTypeInfo(This,iTInfo,lcid,ppTInfo) \`
- [L4427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4427) `#define IDXEffect_GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId) \`
- [L4430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4430) `#define IDXEffect_Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr) \`
- [L4434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4434) `#define IDXEffect_get_Capabilities(This,pVal) \`
- [L4437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4437) `#define IDXEffect_get_Progress(This,pVal) \`
- [L4440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4440) `#define IDXEffect_put_Progress(This,newVal) \`
- [L4443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4443) `#define IDXEffect_get_StepResolution(This,pVal) \`
- [L4446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4446) `#define IDXEffect_get_Duration(This,pVal) \`
- [L4449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4449) `#define IDXEffect_put_Duration(This,newVal) \`
- [L4452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4452) `#endif`
- [L4455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4455) `#endif`
- [L4532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4532) `#endif`
- [L4535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4535) `#ifndef __IDXLookupTable_INTERFACE_DEFINED__`
- [L4536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4536) `#define __IDXLookupTable_INTERFACE_DEFINED__`
- [L4544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4544) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L4569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4569) `#else`
- [L4629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4629) `#ifdef COBJMACROS`
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4632) `#define IDXLookupTable_QueryInterface(This,riid,ppvObject) \`
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4635) `#define IDXLookupTable_AddRef(This) \`
- [L4638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4638) `#define IDXLookupTable_Release(This) \`
- [L4642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4642) `#define IDXLookupTable_GetGenerationId(This,pID) \`
- [L4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4645) `#define IDXLookupTable_IncrementGenerationId(This,bRefresh) \`
- [L4648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4648) `#define IDXLookupTable_GetObjectSize(This,pcbSize) \`
- [L4652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4652) `#define IDXLookupTable_GetTables(This,RedLUT,GreenLUT,BlueLUT,AlphaLUT) \`
- [L4655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4655) `#define IDXLookupTable_IsChannelIdentity(This,pSampleBools) \`
- [L4658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4658) `#define IDXLookupTable_GetIndexValues(This,Index,pSample) \`
- [L4661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4661) `#define IDXLookupTable_ApplyTables(This,pSamples,cSamples) \`
- [L4664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4664) `#endif`
- [L4667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4667) `#endif`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4725) `#endif`
- [L4748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4748) `#ifndef __IDXRawSurface_INTERFACE_DEFINED__`
- [L4749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4749) `#define __IDXRawSurface_INTERFACE_DEFINED__`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4757) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L4768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4768) `#else`
- [L4799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4799) `#ifdef COBJMACROS`
- [L4802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4802) `#define IDXRawSurface_QueryInterface(This,riid,ppvObject) \`
- [L4805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4805) `#define IDXRawSurface_AddRef(This) \`
- [L4808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4808) `#define IDXRawSurface_Release(This) \`
- [L4812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4812) `#define IDXRawSurface_GetSurfaceInfo(This,pSurfaceInfo) \`
- [L4815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4815) `#endif`
- [L4818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4818) `#endif`
- [L4835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4835) `#endif`
- [L4838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4838) `#ifndef __IHTMLDXTransform_INTERFACE_DEFINED__`
- [L4839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4839) `#define __IHTMLDXTransform_INTERFACE_DEFINED__`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4847) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L4858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4858) `#else`
- [L4889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4889) `#ifdef COBJMACROS`
- [L4892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4892) `#define IHTMLDXTransform_QueryInterface(This,riid,ppvObject) \`
- [L4895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4895) `#define IHTMLDXTransform_AddRef(This) \`
- [L4898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4898) `#define IHTMLDXTransform_Release(This) \`
- [L4902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4902) `#define IHTMLDXTransform_SetHostUrl(This,bstrHostUrl) \`
- [L4905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4905) `#endif`
- [L4908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4908) `#endif`
- [L4925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4925) `#endif`
- [L4956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4956) `#ifndef __ICSSFilterDispatch_INTERFACE_DEFINED__`
- [L4957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4957) `#define __ICSSFilterDispatch_INTERFACE_DEFINED__`
- [L4965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4965) `#if defined(__cplusplus) && !defined(CINTERFACE)`
- [L5001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5001) `#else`
- [L5095](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5095) `#ifdef COBJMACROS`
- [L5098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5098) `#define ICSSFilterDispatch_QueryInterface(This,riid,ppvObject) \`
- [L5101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5101) `#define ICSSFilterDispatch_AddRef(This) \`
- [L5104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5104) `#define ICSSFilterDispatch_Release(This) \`
- [L5108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5108) `#define ICSSFilterDispatch_GetTypeInfoCount(This,pctinfo) \`
- [L5111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5111) `#define ICSSFilterDispatch_GetTypeInfo(This,iTInfo,lcid,ppTInfo) \`
- [L5114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5114) `#define ICSSFilterDispatch_GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId) \`
- [L5117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5117) `#define ICSSFilterDispatch_Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr) \`
- [L5121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5121) `#define ICSSFilterDispatch_get_Percent(This,pVal) \`
- [L5124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5124) `#define ICSSFilterDispatch_put_Percent(This,newVal) \`
- [L5127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5127) `#define ICSSFilterDispatch_get_Duration(This,pVal) \`
- [L5130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5130) `#define ICSSFilterDispatch_put_Duration(This,newVal) \`
- [L5133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5133) `#define ICSSFilterDispatch_get_Enabled(This,pfVal) \`
- [L5136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5136) `#define ICSSFilterDispatch_put_Enabled(This,fVal) \`
- [L5139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5139) `#define ICSSFilterDispatch_get_Status(This,peVal) \`
- [L5142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5142) `#define ICSSFilterDispatch_Apply(This) \`
- [L5145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5145) `#define ICSSFilterDispatch_Play(This,varDuration) \`
- [L5148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5148) `#define ICSSFilterDispatch_Stop(This) \`
- [L5151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5151) `#endif`
- [L5154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5154) `#endif`
- [L5277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5277) `#endif`
- [L5281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5281) `#ifndef __DXTRANSLib_LIBRARY_DEFINED__`
- [L5282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5282) `#define __DXTRANSLib_LIBRARY_DEFINED__`
- [L5292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5292) `#ifdef __cplusplus`
- [L5296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5296) `#endif`
- [L5300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5300) `#ifdef __cplusplus`
- [L5304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5304) `#endif`
- [L5308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5308) `#ifdef __cplusplus`
- [L5312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5312) `#endif`
- [L5316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5316) `#ifdef __cplusplus`
- [L5320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5320) `#endif`
- [L5324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5324) `#ifdef __cplusplus`
- [L5328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5328) `#endif`
- [L5332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5332) `#ifdef __cplusplus`
- [L5336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5336) `#endif`
- [L5340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5340) `#ifdef __cplusplus`
- [L5344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5344) `#endif`
- [L5345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5345) `#endif`
- [L5356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5356) `#ifdef __cplusplus`
- [L5358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5358) `#endif`
- [L5360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5360) `#endif`


## Function list
- [L426–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L426-L429) `interface IDXBaseObject` → [`IDXBaseObject`](../../../symbols/78.md#sym-7856133bc11b875cf5726b3adb3a6a2cd6a0382a)
- [L686–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L686-L689) `interface IDXTransformFactory` → [`IDXTransformFactory`](../../../symbols/28.md#sym-284cca6aae9cbbb629d39b9a0da9c07b5b792b3d)
- [L956–959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L956-L959) `interface IDXTransform` → [`IDXTransform`](../../../symbols/d4.md#sym-d4f40c4c7e18ff343592c08f34f2dc7872a67c8c)
- [L1197–1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1197-L1200) `interface IDXSurfacePick` → [`IDXSurfacePick`](../../../symbols/10.md#sym-104b69f19d1c5fe130c1ba2aff04a729f0a427cb)
- [L1289–1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1289-L1292) `interface IDXTBindHost` → [`IDXTBindHost`](../../../symbols/66.md#sym-669454c4d1970c90e359f34c893185d95c71ae23)
- [L1481–1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1481-L1484) `interface IDXTaskManager` → [`IDXTaskManager`](../../../symbols/28.md#sym-28dff40b5bb304201839fc3464d37d356da2d89a)
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1658) `DXBASESAMPLE()` → [`DXBASESAMPLE`](../../../symbols/8b.md#sym-8b4cd6729c3a33dddd23b87aab581e48ff2f3f91)
- [L1659–1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1659-L1663) `DXBASESAMPLE(const BYTE alpha, const BYTE red, const BYTE green, const BYTE blue) : Alpha(alpha), Red(red), Green(green), Blue(blue)` → [`DXBASESAMPLE`](../../../symbols/8b.md#sym-8b4cd6729c3a33dddd23b87aab581e48ff2f3f91)
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1664) `DXBASESAMPLE(const DWORD val)` → [`DXBASESAMPLE`](../../../symbols/8b.md#sym-8b4cd6729c3a33dddd23b87aab581e48ff2f3f91)
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1665) `operator DWORD () const` → [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a)
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1666) `DWORD operator=(const DWORD val)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1674) `DXSAMPLE()` → [`DXSAMPLE`](../../../symbols/49.md#sym-49dbd68ab2f5c9d5f119f90cdd27ae3da52f2542)
- [L1675–1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1675-L1676) `DXSAMPLE(const BYTE alpha, const BYTE red, const BYTE green, const BYTE blue) : DXBASESAMPLE(alpha, red, green, blue)` → [`DXSAMPLE`](../../../symbols/49.md#sym-49dbd68ab2f5c9d5f119f90cdd27ae3da52f2542)
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1677) `DXSAMPLE(const DWORD val)` → [`DXSAMPLE`](../../../symbols/49.md#sym-49dbd68ab2f5c9d5f119f90cdd27ae3da52f2542)
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1678) `operator DWORD () const` → [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a)
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1679) `DWORD operator=(const DWORD val)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1688) `DXPMSAMPLE()` → [`DXPMSAMPLE`](../../../symbols/04.md#sym-041d98b15c529bbf8e6e8d1396f5b0b934396466)
- [L1689–1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1689-L1690) `DXPMSAMPLE(const BYTE alpha, const BYTE red, const BYTE green, const BYTE blue) : DXBASESAMPLE(alpha, red, green, blue)` → [`DXPMSAMPLE`](../../../symbols/04.md#sym-041d98b15c529bbf8e6e8d1396f5b0b934396466)
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1691) `DXPMSAMPLE(const DWORD val)` → [`DXPMSAMPLE`](../../../symbols/04.md#sym-041d98b15c529bbf8e6e8d1396f5b0b934396466)
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1692) `operator DWORD () const` → [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a)
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1693) `DWORD operator=(const DWORD val)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1700) `inline DXSAMPLE::operator DXPMSAMPLE() const` → [`DXPMSAMPLE`](../../../symbols/04.md#sym-041d98b15c529bbf8e6e8d1396f5b0b934396466)
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1701) `inline DXPMSAMPLE::operator DXSAMPLE() const` → [`DXSAMPLE`](../../../symbols/49.md#sym-49dbd68ab2f5c9d5f119f90cdd27ae3da52f2542)
- [L1922–1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1922-L1925) `interface IDXSurfaceFactory` → [`IDXSurfaceFactory`](../../../symbols/9a.md#sym-9a7c2b788a4612e76d3192134e53637d767c0d73)
- [L2243–2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2243-L2246) `interface IDXSurfaceModifier` → [`IDXSurfaceModifier`](../../../symbols/0a.md#sym-0a27c2dacd451e55e0250c59523e6e57cc4ec945)
- [L2673–2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2673-L2676) `interface IDXSurface` → [`IDXSurface`](../../../symbols/87.md#sym-87776963f5306526a14e8a9b94638f37c8e25d90)
- [L2941–2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2941-L2944) `interface IDXSurfaceInit` → [`IDXSurfaceInit`](../../../symbols/66.md#sym-66089d09205db1b982b81c109fa13b6b6d794a6f)
- [L3054–3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3054-L3057) `interface IDXARGBSurfaceInit` → [`IDXARGBSurfaceInit`](../../../symbols/e3.md#sym-e32d0d02021f9f91503e004550ed07999d65ae1a)
- [L3265–3268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3265-L3268) `interface IDXARGBReadPtr` → [`IDXARGBReadPtr`](../../../symbols/6e.md#sym-6e13cfa119d01fb778f2e4540d55098339a96ab3)
- [L3613–3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3613-L3616) `interface IDXARGBReadWritePtr` → [`IDXARGBReadWritePtr`](../../../symbols/3a.md#sym-3a236db66f223aa96fe6fe592f5277e6a7422f37)
- [L3865–3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3865-L3868) `interface IDXDCLock` → [`IDXDCLock`](../../../symbols/21.md#sym-21145f9db20cc750ca8dd60c168b977e561db41c)
- [L3956–3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3956-L3959) `interface IDXTScaleOutput` → [`IDXTScaleOutput`](../../../symbols/00.md#sym-00ea78c1a03b8fb1e0bcbcc2e2495f7c2bafde92)
- [L4063–4066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4063-L4066) `interface IDXGradient` → [`IDXGradient`](../../../symbols/55.md#sym-5522fa6a6b8f1a5a1b34d9c9a63a9c4a7589e4f9)
- [L4192–4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4192-L4195) `interface IDXTScale` → [`IDXTScale`](../../../symbols/8c.md#sym-8c267fa4e7701cb1a2d0be54692f3bc46390a0c8)
- [L4401–4404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4401-L4404) `interface IDXEffect` → [`IDXEffect`](../../../symbols/c1.md#sym-c14ab6fc8fff4ce485e0270c209ce0992c0082f5)
- [L4622–4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4622-L4625) `interface IDXLookupTable` → [`IDXLookupTable`](../../../symbols/99.md#sym-99a52ea82c751cb50b8f7a8883439ea519194b98)
- [L4792–4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4792-L4795) `interface IDXRawSurface` → [`IDXRawSurface`](../../../symbols/27.md#sym-2799d5112e2dcb94718f033c675b391982047598)
- [L4882–4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4882-L4885) `interface IHTMLDXTransform` → [`IHTMLDXTransform`](../../../symbols/c8.md#sym-c83c81773d1f4f2303860e92606dcd17e4b0dbff)
- [L5088–5091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5088-L5091) `interface ICSSFilterDispatch` → [`ICSSFilterDispatch`](../../../symbols/3d.md#sym-3db7ae9abb195cfb993adf6f08fe97b1159990e6)


### IDXBaseObject — [L426–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L426-L429)

`interface IDXBaseObject`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXTransformFactory — [L686–689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L686-L689)

`interface IDXTransformFactory`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXTransform — [L956–959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L956-L959)

`interface IDXTransform`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXSurfacePick — [L1197–1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1197-L1200)

`interface IDXSurfacePick`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXTBindHost — [L1289–1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1289-L1292)

`interface IDXTBindHost`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXTaskManager — [L1481–1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1481-L1484)

`interface IDXTaskManager`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXBASESAMPLE — [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1658)

`DXBASESAMPLE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXBASESAMPLE — [L1659–1663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1659-L1663)

`DXBASESAMPLE(const BYTE alpha, const BYTE red, const BYTE green, const BYTE blue) : Alpha(alpha), Red(red), Green(green), Blue(blue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXBASESAMPLE — [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1664)

`DXBASESAMPLE(const DWORD val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1664) **assignment_expression** `*this = (*(DXBASESAMPLE *)&val)`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1664) **cast_expression** `(DXBASESAMPLE *)&val`


### operator DWORD — [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1665)

`operator DWORD () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1665) **cast_expression** `(DWORD *)this`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1665) **return_statement** `return *((DWORD *)this);`


### operator= — [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1666)

`DWORD operator=(const DWORD val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1666) **assignment_expression** `*this = *((DXBASESAMPLE *)&val)`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1666) **cast_expression** `(DXBASESAMPLE *)&val`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1666) **return_statement** `return *this = *((DXBASESAMPLE *)&val);`


### DXSAMPLE — [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1674)

`DXSAMPLE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXSAMPLE — [L1675–1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1675-L1676)

`DXSAMPLE(const BYTE alpha, const BYTE red, const BYTE green, const BYTE blue) : DXBASESAMPLE(alpha, red, green, blue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXSAMPLE — [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1677)

`DXSAMPLE(const DWORD val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1677) **assignment_expression** `*this = (*(DXSAMPLE *)&val)`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1677) **cast_expression** `(DXSAMPLE *)&val`


### operator DWORD — [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1678)

`operator DWORD () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1678) **cast_expression** `(DWORD *)this`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1678) **return_statement** `return *((DWORD *)this);`


### operator= — [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1679)

`DWORD operator=(const DWORD val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1679) **assignment_expression** `*this = *((DXSAMPLE *)&val)`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1679) **cast_expression** `(DXSAMPLE *)&val`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1679) **return_statement** `return *this = *((DXSAMPLE *)&val);`


### DXPMSAMPLE — [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1688)

`DXPMSAMPLE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXPMSAMPLE — [L1689–1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1689-L1690)

`DXPMSAMPLE(const BYTE alpha, const BYTE red, const BYTE green, const BYTE blue) : DXBASESAMPLE(alpha, red, green, blue)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### DXPMSAMPLE — [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1691)

`DXPMSAMPLE(const DWORD val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1691) **assignment_expression** `*this = (*(DXPMSAMPLE *)&val)`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1691) **cast_expression** `(DXPMSAMPLE *)&val`


### operator DWORD — [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1692)

`operator DWORD () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1692) **cast_expression** `(DWORD *)this`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1692) **return_statement** `return *((DWORD *)this);`


### operator= — [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1693)

`DWORD operator=(const DWORD val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1693) **assignment_expression** `*this = *((DXPMSAMPLE *)&val)`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1693) **cast_expression** `(DXPMSAMPLE *)&val`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1693) **return_statement** `return *this = *((DXPMSAMPLE *)&val);`


### DXPMSAMPLE — [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1700)

`inline DXSAMPLE::operator DXPMSAMPLE() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1700) **cast_expression** `(DXPMSAMPLE *)this`
- [L1700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1700) **return_statement** `return *((DXPMSAMPLE *)this);`


### DXSAMPLE — [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1701)

`inline DXPMSAMPLE::operator DXSAMPLE() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1701) **cast_expression** `(DXSAMPLE *)this`
- [L1701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1701) **return_statement** `return *((DXSAMPLE *)this);`


### IDXSurfaceFactory — [L1922–1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1922-L1925)

`interface IDXSurfaceFactory`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXSurfaceModifier — [L2243–2246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2243-L2246)

`interface IDXSurfaceModifier`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXSurface — [L2673–2676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2673-L2676)

`interface IDXSurface`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXSurfaceInit — [L2941–2944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2941-L2944)

`interface IDXSurfaceInit`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXARGBSurfaceInit — [L3054–3057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3054-L3057)

`interface IDXARGBSurfaceInit`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXARGBReadPtr — [L3265–3268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3265-L3268)

`interface IDXARGBReadPtr`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXARGBReadWritePtr — [L3613–3616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3613-L3616)

`interface IDXARGBReadWritePtr`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXDCLock — [L3865–3868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3865-L3868)

`interface IDXDCLock`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXTScaleOutput — [L3956–3959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3956-L3959)

`interface IDXTScaleOutput`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXGradient — [L4063–4066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4063-L4066)

`interface IDXGradient`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXTScale — [L4192–4195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4192-L4195)

`interface IDXTScale`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXEffect — [L4401–4404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4401-L4404)

`interface IDXEffect`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXLookupTable — [L4622–4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4622-L4625)

`interface IDXLookupTable`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IDXRawSurface — [L4792–4795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4792-L4795)

`interface IDXRawSurface`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### IHTMLDXTransform — [L4882–4885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4882-L4885)

`interface IHTMLDXTransform`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### ICSSFilterDispatch — [L5088–5091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5088-L5091)

`interface ICSSFilterDispatch`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


## Global, member initializer and inline expression evidence
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L39) **binary_expression** `_MSC_VER >= 1020`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L39) **binary_expression** `defined(_MSC_VER) && (_MSC_VER >= 1020)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L377) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L377) **unary_expression** `!defined(CINTERFACE)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L379) **call_expression** `MIDL_INTERFACE("<string>")`
- [L380–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L380-L384) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE GetGenerationId( /* [out] */ ULONG *pID) = 0`
- [L383–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L383-L384) **assignment_expression** `GetGenerationId( /* [out] */ ULONG *pID) = 0`
- [L383–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L383-L384) **call_expression** `GetGenerationId( /* [out] */ ULONG *pID)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L384) **binary_expression** `ULONG *pID`
- [L386–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L386-L387) **init_declarator** `STDMETHODCALLTYPE IncrementGenerationId( /* [in] */ BOOL bRefresh) = 0`
- [L389–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L389-L390) **init_declarator** `STDMETHODCALLTYPE GetObjectSize( /* [out] */ ULONG *pcbSize) = 0`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L516) **binary_expression** `DXBT_DISCRETE + 1`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L517) **binary_expression** `DXBT_DISCRETE64 + 1`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L518) **binary_expression** `DXBT_CONTINUOUS + 1`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L599) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L599) **unary_expression** `!defined(CINTERFACE)`
- [L602–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L602-L608) **init_declarator** `IServiceProvider { public: virtual HRESULT STDMETHODCALLTYPE SetService( /* [in] */ REFGUID guidService, /* [in] */ IUnknown *pUnkService, /* [in] */ BOOL bWeakReference) = 0`
- [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L605-L608) **assignment_expression** `SetService( /* [in] */ REFGUID guidService, /* [in] */ IUnknown *pUnkService, /* [in] */ BOOL bWeakReference) = 0`
- [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L605-L608) **call_expression** `SetService( /* [in] */ REFGUID guidService, /* [in] */ IUnknown *pUnkService, /* [in] */ BOOL bWeakReference)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L607) **binary_expression** `IUnknown *pUnkService`
- [L610–619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L610-L619) **init_declarator** `STDMETHODCALLTYPE CreateTransform( /* [size_is][in] */ IUnknown **punkInputs, /* [in] */ ULONG ulNumInputs, /* [size_is][in] */ IUnknown **punkOutputs, /* [in] */ ULONG ulNumOutputs, /* [in] */ IPropertyBag *pInitProps, /* [in] */ IErrorLog *pErrLog, /* [in] */ REFCLSID TransCLSID, /* [in] */ REFIID TransIID, /* [iid_is][out] */ void **ppTransform) = 0`
- [L621–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L621-L628) **init_declarator** `STDMETHODCALLTYPE InitializeTransform( /* [in] */ IDXTransform *pTransform, /* [size_is][in] */ IUnknown **punkInputs, /* [in] */ ULONG ulNumInputs, /* [size_is][in] */ IUnknown **punkOutputs, /* [in] */ ULONG ulNumOutputs, /* [in] */ IPropertyBag *pInitProps, /* [in] */ IErrorLog *pErrLog) = 0`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L787) **binary_expression** `1L << 0`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L788) **binary_expression** `1L << 1`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L790) **binary_expression** `DXTMF_BLEND_WITH_OUTPUT \| DXTMF_DITHER_OUTPUT`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L791) **binary_expression** `1L << 16`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L792) **binary_expression** `1L << 17`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L793) **binary_expression** `1L << 24`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L794) **binary_expression** `1L << 25`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L795) **binary_expression** `1L << 26`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L796) **binary_expression** `1L << 27`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L797) **binary_expression** `1L << 28`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L802) **binary_expression** `1L << 0`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L819) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L819) **unary_expression** `!defined(CINTERFACE)`
- [L822–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L822-L830) **init_declarator** `IDXBaseObject { public: virtual HRESULT STDMETHODCALLTYPE Setup( /* [size_is][in] */ IUnknown *const *punkInputs, /* [in] */ ULONG ulNumInputs, /* [size_is][in] */ IUnknown *const *punkOutputs, /* [in] */ ULONG ulNumOutputs, /* [in] */ DWORD dwFlags) = 0`
- [L825–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L825-L830) **assignment_expression** `Setup( /* [size_is][in] */ IUnknown *const *punkInputs, /* [in] */ ULONG ulNumInputs, /* [size_is][in] */ IUnknown *const *punkOutputs, /* [in] */ ULONG ulNumOutputs, /* [in] */ DWORD dwFlags) = 0`
- [L825–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L825-L830) **call_expression** `Setup( /* [size_is][in] */ IUnknown *const *punkInputs, /* [in] */ ULONG ulNumInputs, /* [size_is][in] */ IUnknown *const *punkOutputs, /* [in] */ ULONG ulNumOutputs, /* [in] */ DWORD dwFlags)`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L826) **binary_expression** `IUnknown *const`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L826) **binary_expression** `IUnknown *const *punkInputs`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L828) **binary_expression** `IUnknown *const`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L828) **binary_expression** `IUnknown *const *punkOutputs`
- [L832–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L832-L835) **init_declarator** `STDMETHODCALLTYPE Execute( /* [in] */ const GUID *pRequestID, /* [in] */ const DXBNDS *pClipBnds, /* [in] */ const DXVEC *pPlacement) = 0`
- [L837–841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L837-L841) **init_declarator** `STDMETHODCALLTYPE MapBoundsIn2Out( /* [in] */ const DXBNDS *pInBounds, /* [in] */ ULONG ulNumInBnds, /* [in] */ ULONG ulOutIndex, /* [out] */ DXBNDS *pOutBounds) = 0`
- [L843–847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L843-L847) **init_declarator** `STDMETHODCALLTYPE MapBoundsOut2In( /* [in] */ ULONG ulOutIndex, /* [in] */ const DXBNDS *pOutBounds, /* [in] */ ULONG ulInIndex, /* [out] */ DXBNDS *pInBounds) = 0`
- [L849–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L849-L850) **init_declarator** `STDMETHODCALLTYPE SetMiscFlags( /* [in] */ DWORD dwMiscFlags) = 0`
- [L852–853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L852-L853) **init_declarator** `STDMETHODCALLTYPE GetMiscFlags( /* [out] */ DWORD *pdwMiscFlags) = 0`
- [L855–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L855-L861) **init_declarator** `STDMETHODCALLTYPE GetInOutInfo( /* [in] */ BOOL bIsOutput, /* [in] */ ULONG ulIndex, /* [out] */ DWORD *pdwFlags, /* [size_is][out] */ GUID *pIDs, /* [out][in] */ ULONG *pcIDs, /* [out] */ IUnknown **ppUnkCurrentObject) = 0`
- [L863–864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L863-L864) **init_declarator** `STDMETHODCALLTYPE SetQuality( /* [in] */ float fQuality) = 0`
- [L866–867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L866-L867) **init_declarator** `STDMETHODCALLTYPE GetQuality( /* [out] */ float *fQuality) = 0`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1158) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1158) **unary_expression** `!defined(CINTERFACE)`
- [L1161–1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1161-L1169) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE PointPick( /* [in] */ const DXVEC *pPoint, /* [out] */ ULONG *pulInputSurfaceIndex, /* [out] */ DXVEC *pInputPoint) = 0; }`
- [L1164–1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1164-L1167) **assignment_expression** `PointPick( /* [in] */ const DXVEC *pPoint, /* [out] */ ULONG *pulInputSurfaceIndex, /* [out] */ DXVEC *pInputPoint) = 0`
- [L1164–1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1164-L1167) **call_expression** `PointPick( /* [in] */ const DXVEC *pPoint, /* [out] */ ULONG *pulInputSurfaceIndex, /* [out] */ DXVEC *pInputPoint)`
- [L1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1165) **binary_expression** `DXVEC *pPoint`
- [L1166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1166) **binary_expression** `ULONG *pulInputSurfaceIndex`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1167) **binary_expression** `DXVEC *pInputPoint`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1254) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1254) **unary_expression** `!defined(CINTERFACE)`
- [L1257–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1257-L1263) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE SetBindHost( /* [in] */ IBindHost *pBindHost) = 0; }`
- [L1260–1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1260-L1261) **assignment_expression** `SetBindHost( /* [in] */ IBindHost *pBindHost) = 0`
- [L1260–1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1260-L1261) **call_expression** `SetBindHost( /* [in] */ IBindHost *pBindHost)`
- [L1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1261) **binary_expression** `IBindHost *pBindHost`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1383) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1383) **unary_expression** `!defined(CINTERFACE)`
- [L1386–1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1386-L1390) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE QueryNumProcessors( /* [out] */ ULONG *pulNumProc) = 0`
- [L1389–1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1389-L1390) **assignment_expression** `QueryNumProcessors( /* [out] */ ULONG *pulNumProc) = 0`
- [L1389–1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1389-L1390) **call_expression** `QueryNumProcessors( /* [out] */ ULONG *pulNumProc)`
- [L1390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1390) **binary_expression** `ULONG *pulNumProc`
- [L1392–1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1392-L1393) **init_declarator** `STDMETHODCALLTYPE SetThreadPoolSize( /* [in] */ ULONG ulNumThreads) = 0`
- [L1395–1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1395-L1396) **init_declarator** `STDMETHODCALLTYPE GetThreadPoolSize( /* [out] */ ULONG *pulNumThreads) = 0`
- [L1398–1399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1398-L1399) **init_declarator** `STDMETHODCALLTYPE SetConcurrencyLimit( /* [in] */ ULONG ulNumThreads) = 0`
- [L1401–1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1401-L1402) **init_declarator** `STDMETHODCALLTYPE GetConcurrencyLimit( /* [out] */ ULONG *pulNumThreads) = 0`
- [L1404–1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1404-L1409) **init_declarator** `STDMETHODCALLTYPE ScheduleTasks( /* [in] */ DXTMTASKINFO TaskInfo[ ], /* [in] */ HANDLE Events[ ], /* [out] */ DWORD TaskIDs[ ], /* [in] */ ULONG ulNumTasks, /* [in] */ ULONG ulWaitPeriod) = 0`
- [L1411–1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1411-L1414) **init_declarator** `STDMETHODCALLTYPE TerminateTasks( /* [in] */ DWORD TaskIDs[ ], /* [in] */ ULONG ulCount, /* [in] */ ULONG ulTimeOut) = 0`
- [L1416–1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1416-L1418) **init_declarator** `STDMETHODCALLTYPE TerminateRequest( /* [in] */ REFIID RequestID, /* [in] */ ULONG ulTimeOut) = 0`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1753) **binary_expression** `1L << 0`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1754) **binary_expression** `1L << 1`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1759) **binary_expression** `1L << 0`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1760) **binary_expression** `1L << 1`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1777) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1777) **unary_expression** `!defined(CINTERFACE)`
- [L1780–1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1780-L1791) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE CreateSurface( /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ const DXBNDS *pBounds, /* [in] */ DWORD dwFlags, /* [in] */ IUnknown *punkOuter, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppDXSurface) = 0`
- [L1783–1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1783-L1791) **assignment_expression** `CreateSurface( /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ const DXBNDS *pBounds, /* [in] */ DWORD dwFlags, /* [in] */ IUnknown *punkOuter, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppDXSurface) = 0`
- [L1783–1791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1783-L1791) **call_expression** `CreateSurface( /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ const DXBNDS *pBounds, /* [in] */ DWORD dwFlags, /* [in] */ IUnknown *punkOuter, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppDXSurface)`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1784) **binary_expression** `IUnknown *pDirectDraw`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1785) **binary_expression** `DDSURFACEDESC *pDDSurfaceDesc`
- [L1786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1786) **binary_expression** `const GUID *pFormatID`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1787) **binary_expression** `DXBNDS *pBounds`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1789) **binary_expression** `IUnknown *punkOuter`
- [L1793–1799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1793-L1799) **init_declarator** `STDMETHODCALLTYPE CreateFromDDSurface( /* [in] */ IUnknown *pDDrawSurface, /* [in] */ const GUID *pFormatID, /* [in] */ DWORD dwFlags, /* [in] */ IUnknown *punkOuter, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppDXSurface) = 0`
- [L1801–1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1801-L1807) **init_declarator** `STDMETHODCALLTYPE LoadImage( /* [in] */ const LPWSTR pszFileName, /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppDXSurface) = 0`
- [L1809–1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1809-L1815) **init_declarator** `STDMETHODCALLTYPE LoadImageFromStream( /* [in] */ IStream *pStream, /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppDXSurface) = 0`
- [L1817–1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1817-L1822) **init_declarator** `STDMETHODCALLTYPE CopySurfaceToNewFormat( /* [in] */ IDXSurface *pSrc, /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pDestFormatID, /* [out] */ IDXSurface **ppNewSurface) = 0`
- [L1824–1829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1824-L1829) **init_declarator** `STDMETHODCALLTYPE CreateD3DRMTexture( /* [in] */ IDXSurface *pSrc, /* [in] */ IUnknown *pDirectDraw, /* [in] */ IUnknown *pD3DRM3, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppTexture3) = 0`
- [L1831–1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1831-L1836) **init_declarator** `STDMETHODCALLTYPE BitBlt( /* [in] */ IDXSurface *pDest, /* [in] */ const DXVEC *pPlacement, /* [in] */ IDXSurface *pSrc, /* [in] */ const DXBNDS *pClipBounds, /* [in] */ DWORD dwFlags) = 0`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2116) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2116) **unary_expression** `!defined(CINTERFACE)`
- [L2119–2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2119-L2123) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE SetFillColor( /* [in] */ DXSAMPLE Color) = 0`
- [L2122–2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2122-L2123) **assignment_expression** `SetFillColor( /* [in] */ DXSAMPLE Color) = 0`
- [L2122–2123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2122-L2123) **call_expression** `SetFillColor( /* [in] */ DXSAMPLE Color)`
- [L2125–2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2125-L2126) **init_declarator** `STDMETHODCALLTYPE GetFillColor( /* [out] */ DXSAMPLE *pColor) = 0`
- [L2128–2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2128-L2129) **init_declarator** `STDMETHODCALLTYPE SetBounds( /* [in] */ const DXBNDS *pBounds) = 0`
- [L2131–2132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2131-L2132) **init_declarator** `STDMETHODCALLTYPE SetBackground( /* [in] */ IDXSurface *pSurface) = 0`
- [L2134–2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2134-L2135) **init_declarator** `STDMETHODCALLTYPE GetBackground( /* [out] */ IDXSurface **ppSurface) = 0`
- [L2137–2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2137-L2138) **init_declarator** `STDMETHODCALLTYPE SetCompositeOperation( /* [in] */ DXSURFMODCOMPOP CompOp) = 0`
- [L2140–2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2140-L2141) **init_declarator** `STDMETHODCALLTYPE GetCompositeOperation( /* [out] */ DXSURFMODCOMPOP *pCompOp) = 0`
- [L2143–2146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2143-L2146) **init_declarator** `STDMETHODCALLTYPE SetForeground( /* [in] */ IDXSurface *pSurface, /* [in] */ BOOL bTile, /* [in] */ const POINT *pOrigin) = 0`
- [L2148–2151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2148-L2151) **init_declarator** `STDMETHODCALLTYPE GetForeground( /* [out] */ IDXSurface **ppSurface, /* [out] */ BOOL *pbTile, /* [out] */ POINT *pOrigin) = 0`
- [L2153–2154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2153-L2154) **init_declarator** `STDMETHODCALLTYPE SetOpacity( /* [in] */ float Opacity) = 0`
- [L2156–2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2156-L2157) **init_declarator** `STDMETHODCALLTYPE GetOpacity( /* [out] */ float *pOpacity) = 0`
- [L2159–2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2159-L2160) **init_declarator** `STDMETHODCALLTYPE SetLookup( /* [in] */ IDXLookupTable *pLookupTable) = 0`
- [L2162–2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2162-L2163) **init_declarator** `STDMETHODCALLTYPE GetLookup( /* [out] */ IDXLookupTable **ppLookupTable) = 0`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2488) **binary_expression** `1 \| DXPF_TRANSPARENCY`
- [L2488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2488) **binary_expression** `1 \| DXPF_TRANSPARENCY \| DXPF_TRANSLUCENCY`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2489) **binary_expression** `2 \| DXPF_NONPREMULT`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2489) **binary_expression** `2 \| DXPF_NONPREMULT \| DXPF_TRANSPARENCY`
- [L2489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2489) **binary_expression** `2 \| DXPF_NONPREMULT \| DXPF_TRANSPARENCY \| DXPF_TRANSLUCENCY`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2490) **binary_expression** `3 \| DXPF_NONPREMULT`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2490) **binary_expression** `3 \| DXPF_NONPREMULT \| DXPF_TRANSPARENCY`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2490) **binary_expression** `3 \| DXPF_NONPREMULT \| DXPF_TRANSPARENCY \| DXPF_TRANSLUCENCY`
- [L2490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2490) **binary_expression** `3 \| DXPF_NONPREMULT \| DXPF_TRANSPARENCY \| DXPF_TRANSLUCENCY \| DXPF_4BITERROR`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2491) **binary_expression** `4 \| DXPF_TRANSPARENCY`
- [L2491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2491) **binary_expression** `4 \| DXPF_TRANSPARENCY \| DXPF_TRANSLUCENCY`
- [L2494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2494) **binary_expression** `7 \| DXPF_3BITERROR`
- [L2495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2495) **binary_expression** `8 \| DXPF_3BITERROR`
- [L2496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2496) **binary_expression** `9 \| DXPF_5BITERROR`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2497) **binary_expression** `10 \| DXPF_TRANSPARENCY`
- [L2497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2497) **binary_expression** `10 \| DXPF_TRANSPARENCY \| DXPF_3BITERROR`
- [L2498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2498) **binary_expression** `DXPF_RGB32 \| DXPF_TRANSPARENCY`
- [L2499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2499) **binary_expression** `DXPF_RGB24 \| DXPF_TRANSPARENCY`
- [L2500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2500) **binary_expression** `DXPF_RGB555 \| DXPF_TRANSPARENCY`
- [L2501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2501) **binary_expression** `DXPF_RGB565 \| DXPF_TRANSPARENCY`
- [L2502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2502) **binary_expression** `DXPF_RGB8 \| DXPF_TRANSPARENCY`
- [L2508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2508) **binary_expression** `1 << 0`
- [L2509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2509) **binary_expression** `1 << 1`
- [L2510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2510) **binary_expression** `1 << 2`
- [L2511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2511) **binary_expression** `1 << 16`
- [L2512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2512) **binary_expression** `DXLOCKF_READWRITE \| DXLOCKF_EXISTINGINFOONLY`
- [L2512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2512) **binary_expression** `DXLOCKF_READWRITE \| DXLOCKF_EXISTINGINFOONLY \| DXLOCKF_WANTRUNINFO`
- [L2512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2512) **binary_expression** `DXLOCKF_READWRITE \| DXLOCKF_EXISTINGINFOONLY \| DXLOCKF_WANTRUNINFO \| DXLOCKF_NONPREMULT`
- [L2517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2517) **binary_expression** `1 << 0`
- [L2518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2518) **binary_expression** `1 << 1`
- [L2519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2519) **binary_expression** `DXSURF_TRANSIENT \| DXSURF_READONLY`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2536) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L2536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2536) **unary_expression** `!defined(CINTERFACE)`
- [L2539–2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2539-L2544) **init_declarator** `IDXBaseObject { public: virtual HRESULT STDMETHODCALLTYPE GetPixelFormat( /* [out] */ GUID *pFormatID, /* [out] */ DXSAMPLEFORMATENUM *pSampleFormatEnum) = 0`
- [L2542–2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2542-L2544) **assignment_expression** `GetPixelFormat( /* [out] */ GUID *pFormatID, /* [out] */ DXSAMPLEFORMATENUM *pSampleFormatEnum) = 0`
- [L2542–2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2542-L2544) **call_expression** `GetPixelFormat( /* [out] */ GUID *pFormatID, /* [out] */ DXSAMPLEFORMATENUM *pSampleFormatEnum)`
- [L2543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2543) **binary_expression** `GUID *pFormatID`
- [L2544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2544) **binary_expression** `DXSAMPLEFORMATENUM *pSampleFormatEnum`
- [L2546–2547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2546-L2547) **init_declarator** `STDMETHODCALLTYPE GetBounds( /* [out] */ DXBNDS *pBounds) = 0`
- [L2549–2550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2549-L2550) **init_declarator** `STDMETHODCALLTYPE GetStatusFlags( /* [out] */ DWORD *pdwStatusFlags) = 0`
- [L2552–2553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2552-L2553) **init_declarator** `STDMETHODCALLTYPE SetStatusFlags( /* [in] */ DWORD dwStatusFlags) = 0`
- [L2555–2561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2555-L2561) **init_declarator** `STDMETHODCALLTYPE LockSurface( /* [in] */ const DXBNDS *pBounds, /* [in] */ ULONG ulTimeOut, /* [in] */ DWORD dwFlags, /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppPointer, /* [out] */ ULONG *pulGenerationId) = 0`
- [L2563–2565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2563-L2565) **init_declarator** `STDMETHODCALLTYPE GetDirectDrawSurface( /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppSurface) = 0`
- [L2567–2568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2567-L2568) **init_declarator** `STDMETHODCALLTYPE GetColorKey( DXSAMPLE *pColorKey) = 0`
- [L2570–2571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2570-L2571) **init_declarator** `STDMETHODCALLTYPE SetColorKey( DXSAMPLE ColorKey) = 0`
- [L2573–2577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2573-L2577) **init_declarator** `STDMETHODCALLTYPE LockSurfaceDC( /* [in] */ const DXBNDS *pBounds, /* [in] */ ULONG ulTimeOut, /* [in] */ DWORD dwFlags, /* [out] */ IDXDCLock **ppDCLock) = 0`
- [L2579–2580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2579-L2580) **init_declarator** `STDMETHODCALLTYPE SetAppData( DWORD_PTR dwAppData) = 0`
- [L2582–2583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2582-L2583) **init_declarator** `STDMETHODCALLTYPE GetAppData( DWORD_PTR *pdwAppData) = 0`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2898) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L2898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2898) **unary_expression** `!defined(CINTERFACE)`
- [L2901–2911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2901-L2911) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE InitSurface( /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ const DXBNDS *pBounds, /* [in] */ DWORD dwFlags) = 0; }`
- [L2904–2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2904-L2909) **assignment_expression** `InitSurface( /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ const DXBNDS *pBounds, /* [in] */ DWORD dwFlags) = 0`
- [L2904–2909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2904-L2909) **call_expression** `InitSurface( /* [in] */ IUnknown *pDirectDraw, /* [in] */ const DDSURFACEDESC *pDDSurfaceDesc, /* [in] */ const GUID *pFormatID, /* [in] */ const DXBNDS *pBounds, /* [in] */ DWORD dwFlags)`
- [L2905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2905) **binary_expression** `IUnknown *pDirectDraw`
- [L2906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2906) **binary_expression** `DDSURFACEDESC *pDDSurfaceDesc`
- [L2907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2907) **binary_expression** `const GUID *pFormatID`
- [L2908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2908) **binary_expression** `DXBNDS *pBounds`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3000) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L3000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3000) **unary_expression** `!defined(CINTERFACE)`
- [L3003–3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3003-L3009) **init_declarator** `IDXSurfaceInit { public: virtual HRESULT STDMETHODCALLTYPE InitFromDDSurface( /* [in] */ IUnknown *pDDrawSurface, /* [in] */ const GUID *pFormatID, /* [in] */ DWORD dwFlags) = 0`
- [L3006–3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3006-L3009) **assignment_expression** `InitFromDDSurface( /* [in] */ IUnknown *pDDrawSurface, /* [in] */ const GUID *pFormatID, /* [in] */ DWORD dwFlags) = 0`
- [L3006–3009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3006-L3009) **call_expression** `InitFromDDSurface( /* [in] */ IUnknown *pDDrawSurface, /* [in] */ const GUID *pFormatID, /* [in] */ DWORD dwFlags)`
- [L3007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3007) **binary_expression** `IUnknown *pDDrawSurface`
- [L3008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3008) **binary_expression** `const GUID *pFormatID`
- [L3011–3012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3011-L3012) **init_declarator** `STDMETHODCALLTYPE InitFromRawSurface( /* [in] */ IDXRawSurface *pRawSurface) = 0`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3160) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L3160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3160) **unary_expression** `!defined(CINTERFACE)`
- [L3163–3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3163-L3168) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE GetSurface( /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppSurface) = 0`
- [L3166–3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3166-L3168) **assignment_expression** `GetSurface( /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppSurface) = 0`
- [L3166–3168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3166-L3168) **call_expression** `GetSurface( /* [in] */ REFIID riid, /* [iid_is][out] */ void **ppSurface)`
- [L3170–3171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3170-L3171) **init_declarator** `STDMETHODCALLTYPE GetNativeType( /* [out] */ DXNATIVETYPEINFO *pInfo) = 0`
- [L3173–3174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3173-L3174) **init_declarator** `STDMETHODCALLTYPE Move( /* [in] */ long cSamples) = 0`
- [L3176–3177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3176-L3177) **init_declarator** `STDMETHODCALLTYPE MoveToRow( /* [in] */ ULONG y) = 0`
- [L3179–3181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3179-L3181) **init_declarator** `STDMETHODCALLTYPE MoveToXY( /* [in] */ ULONG x, /* [in] */ ULONG y) = 0`
- [L3183–3185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3183-L3185) **init_declarator** `STDMETHODCALLTYPE MoveAndGetRunInfo( /* [in] */ ULONG Row, /* [out] */ const DXRUNINFO **ppInfo) = 0`
- [L3187–3190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3187-L3190) **init_declarator** `*STDMETHODCALLTYPE Unpack( /* [in] */ DXSAMPLE *pSamples, /* [in] */ ULONG cSamples, /* [in] */ BOOL bMove) = 0`
- [L3192–3195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3192-L3195) **init_declarator** `*STDMETHODCALLTYPE UnpackPremult( /* [in] */ DXPMSAMPLE *pSamples, /* [in] */ ULONG cSamples, /* [in] */ BOOL bMove) = 0`
- [L3197–3198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3197-L3198) **init_declarator** `STDMETHODCALLTYPE UnpackRect( /* [in] */ const DXPACKEDRECTDESC *pRectDesc) = 0`
- [L3447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3447) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L3447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3447) **unary_expression** `!defined(CINTERFACE)`
- [L3450–3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3450-L3455) **init_declarator** `IDXARGBReadPtr { public: virtual void STDMETHODCALLTYPE PackAndMove( /* [in] */ const DXSAMPLE *pSamples, /* [in] */ ULONG cSamples) = 0`
- [L3453–3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3453-L3455) **assignment_expression** `PackAndMove( /* [in] */ const DXSAMPLE *pSamples, /* [in] */ ULONG cSamples) = 0`
- [L3453–3455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3453-L3455) **call_expression** `PackAndMove( /* [in] */ const DXSAMPLE *pSamples, /* [in] */ ULONG cSamples)`
- [L3454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3454) **binary_expression** `DXSAMPLE *pSamples`
- [L3457–3459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3457-L3459) **init_declarator** `STDMETHODCALLTYPE PackPremultAndMove( /* [in] */ const DXPMSAMPLE *pSamples, /* [in] */ ULONG cSamples) = 0`
- [L3461–3462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3461-L3462) **init_declarator** `STDMETHODCALLTYPE PackRect( /* [in] */ const DXPACKEDRECTDESC *pRectDesc) = 0`
- [L3464–3468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3464-L3468) **init_declarator** `STDMETHODCALLTYPE CopyAndMoveBoth( /* [in] */ DXBASESAMPLE *pScratchBuffer, /* [in] */ IDXARGBReadPtr *pSrc, /* [in] */ ULONG cSamples, /* [in] */ BOOL bIsOpaque) = 0`
- [L3470–3475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3470-L3475) **init_declarator** `STDMETHODCALLTYPE CopyRect( /* [in] */ DXBASESAMPLE *pScratchBuffer, /* [in] */ const RECT *pDestRect, /* [in] */ IDXARGBReadPtr *pSrc, /* [in] */ const POINT *pSrcOrigin, /* [in] */ BOOL bIsOpaque) = 0`
- [L3477–3481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3477-L3481) **init_declarator** `STDMETHODCALLTYPE FillAndMove( /* [in] */ DXBASESAMPLE *pScratchBuffer, /* [in] */ DXPMSAMPLE SampVal, /* [in] */ ULONG cSamples, /* [in] */ BOOL bDoOver) = 0`
- [L3483–3486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3483-L3486) **init_declarator** `STDMETHODCALLTYPE FillRect( /* [in] */ const RECT *pRect, /* [in] */ DXPMSAMPLE SampVal, /* [in] */ BOOL bDoOver) = 0`
- [L3488–3489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3488-L3489) **init_declarator** `STDMETHODCALLTYPE OverSample( /* [in] */ const DXOVERSAMPLEDESC *pOverDesc) = 0`
- [L3491–3494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3491-L3494) **init_declarator** `STDMETHODCALLTYPE OverArrayAndMove( /* [in] */ DXBASESAMPLE *pScratchBuffer, /* [in] */ const DXPMSAMPLE *pSrc, /* [in] */ ULONG cSamples) = 0`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3832) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L3832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3832) **unary_expression** `!defined(CINTERFACE)`
- [L3835–3840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3835-L3840) **init_declarator** `IUnknown { public: virtual HDC STDMETHODCALLTYPE GetDC( void) = 0; }`
- [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3838) **assignment_expression** `GetDC( void) = 0`
- [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3838) **call_expression** `GetDC( void)`
- [L3919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3919) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L3919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3919) **unary_expression** `!defined(CINTERFACE)`
- [L3922–3929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3922-L3929) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE SetOutputSize( /* [in] */ const SIZE OutSize, /* [in] */ BOOL bMaintainAspect) = 0; }`
- [L3925–3927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3925-L3927) **assignment_expression** `SetOutputSize( /* [in] */ const SIZE OutSize, /* [in] */ BOOL bMaintainAspect) = 0`
- [L3925–3927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3925-L3927) **call_expression** `SetOutputSize( /* [in] */ const SIZE OutSize, /* [in] */ BOOL bMaintainAspect)`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4012) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4012) **unary_expression** `!defined(CINTERFACE)`
- [L4015–4021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4015-L4021) **init_declarator** `IDXTScaleOutput { public: virtual HRESULT STDMETHODCALLTYPE SetGradient( DXSAMPLE StartColor, DXSAMPLE EndColor, BOOL bHorizontal) = 0`
- [L4018–4021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4018-L4021) **assignment_expression** `SetGradient( DXSAMPLE StartColor, DXSAMPLE EndColor, BOOL bHorizontal) = 0`
- [L4018–4021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4018-L4021) **call_expression** `SetGradient( DXSAMPLE StartColor, DXSAMPLE EndColor, BOOL bHorizontal)`
- [L4023–4024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4023-L4024) **init_declarator** `STDMETHODCALLTYPE GetOutputSize( /* [out] */ SIZE *pOutSize) = 0`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4139) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4139) **unary_expression** `!defined(CINTERFACE)`
- [L4142–4146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4142-L4146) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE SetScales( /* [in] */ float Scales[ 2 ]) = 0`
- [L4145–4146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4145-L4146) **assignment_expression** `SetScales( /* [in] */ float Scales[ 2 ]) = 0`
- [L4145–4146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4145-L4146) **call_expression** `SetScales( /* [in] */ float Scales[ 2 ])`
- [L4148–4149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4148-L4149) **init_declarator** `STDMETHODCALLTYPE GetScales( /* [out] */ float Scales[ 2 ]) = 0`
- [L4151–4154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4151-L4154) **init_declarator** `STDMETHODCALLTYPE ScaleFitToSize( /* [out][in] */ DXBNDS *pClipBounds, /* [in] */ SIZE FitToSize, /* [in] */ BOOL bMaintainAspect) = 0`
- [L4276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4276) **binary_expression** `DISPID_DXECAPABILITIES + 1`
- [L4277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4277) **binary_expression** `DISPID_DXEPROGRESS + 1`
- [L4278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4278) **binary_expression** `DISPID_DXESTEP + 1`
- [L4279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4279) **binary_expression** `DISPID_DXEDURATION + 1`
- [L4284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4284) **binary_expression** `1 << 0`
- [L4285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4285) **binary_expression** `1 << 1`
- [L4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4302) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4302) **unary_expression** `!defined(CINTERFACE)`
- [L4305–4309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4305-L4309) **init_declarator** `IDispatch { public: virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_Capabilities( /* [retval][out] */ long *pVal) = 0`
- [L4308–4309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4308-L4309) **assignment_expression** `get_Capabilities( /* [retval][out] */ long *pVal) = 0`
- [L4308–4309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4308-L4309) **call_expression** `get_Capabilities( /* [retval][out] */ long *pVal)`
- [L4309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4309) **binary_expression** `long *pVal`
- [L4311–4312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4311-L4312) **init_declarator** `STDMETHODCALLTYPE get_Progress( /* [retval][out] */ float *pVal) = 0`
- [L4314–4315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4314-L4315) **init_declarator** `STDMETHODCALLTYPE put_Progress( /* [in] */ float newVal) = 0`
- [L4317–4318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4317-L4318) **init_declarator** `STDMETHODCALLTYPE get_StepResolution( /* [retval][out] */ float *pVal) = 0`
- [L4320–4321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4320-L4321) **init_declarator** `STDMETHODCALLTYPE get_Duration( /* [retval][out] */ float *pVal) = 0`
- [L4323–4324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4323-L4324) **init_declarator** `STDMETHODCALLTYPE put_Duration( /* [in] */ float newVal) = 0`
- [L4544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4544) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4544) **unary_expression** `!defined(CINTERFACE)`
- [L4547–4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4547-L4554) **init_declarator** `IDXBaseObject { public: virtual HRESULT STDMETHODCALLTYPE GetTables( /* [out] */ BYTE RedLUT[ 256 ], /* [out] */ BYTE GreenLUT[ 256 ], /* [out] */ BYTE BlueLUT[ 256 ], /* [out] */ BYTE AlphaLUT[ 256 ]) = 0`
- [L4550–4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4550-L4554) **assignment_expression** `GetTables( /* [out] */ BYTE RedLUT[ 256 ], /* [out] */ BYTE GreenLUT[ 256 ], /* [out] */ BYTE BlueLUT[ 256 ], /* [out] */ BYTE AlphaLUT[ 256 ]) = 0`
- [L4550–4554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4550-L4554) **call_expression** `GetTables( /* [out] */ BYTE RedLUT[ 256 ], /* [out] */ BYTE GreenLUT[ 256 ], /* [out] */ BYTE BlueLUT[ 256 ], /* [out] */ BYTE AlphaLUT[ 256 ])`
- [L4556–4557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4556-L4557) **init_declarator** `STDMETHODCALLTYPE IsChannelIdentity( /* [out] */ DXBASESAMPLE *pSampleBools) = 0`
- [L4559–4561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4559-L4561) **init_declarator** `STDMETHODCALLTYPE GetIndexValues( /* [in] */ ULONG Index, /* [out] */ DXBASESAMPLE *pSample) = 0`
- [L4563–4565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4563-L4565) **init_declarator** `STDMETHODCALLTYPE ApplyTables( /* [out][in] */ DXSAMPLE *pSamples, /* [in] */ ULONG cSamples) = 0`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4757) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4757) **unary_expression** `!defined(CINTERFACE)`
- [L4760–4766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4760-L4766) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE GetSurfaceInfo( DXRAWSURFACEINFO *pSurfaceInfo) = 0; }`
- [L4763–4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4763-L4764) **assignment_expression** `GetSurfaceInfo( DXRAWSURFACEINFO *pSurfaceInfo) = 0`
- [L4763–4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4763-L4764) **call_expression** `GetSurfaceInfo( DXRAWSURFACEINFO *pSurfaceInfo)`
- [L4764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4764) **binary_expression** `DXRAWSURFACEINFO *pSurfaceInfo`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4847) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4847) **unary_expression** `!defined(CINTERFACE)`
- [L4850–4856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4850-L4856) **init_declarator** `IUnknown { public: virtual HRESULT STDMETHODCALLTYPE SetHostUrl( BSTR bstrHostUrl) = 0; }`
- [L4853–4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4853-L4854) **assignment_expression** `SetHostUrl( BSTR bstrHostUrl) = 0`
- [L4853–4854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4853-L4854) **call_expression** `SetHostUrl( BSTR bstrHostUrl)`
- [L4934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4934) **binary_expression** `DXTFILTER_STATUS_Stopped + 1`
- [L4935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4935) **binary_expression** `DXTFILTER_STATUS_Applied + 1`
- [L4936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4936) **binary_expression** `DXTFILTER_STATUS_Playing + 1`
- [L4942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4942) **binary_expression** `DISPID_DXTFilter_Percent + 1`
- [L4943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4943) **binary_expression** `DISPID_DXTFilter_Duration + 1`
- [L4944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4944) **binary_expression** `DISPID_DXTFilter_Enabled + 1`
- [L4945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4945) **binary_expression** `DISPID_DXTFilter_Status + 1`
- [L4946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4946) **binary_expression** `DISPID_DXTFilter_Apply + 1`
- [L4947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4947) **binary_expression** `DISPID_DXTFilter_Play + 1`
- [L4948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4948) **binary_expression** `DISPID_DXTFilter_Stop + 1`
- [L4965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4965) **binary_expression** `defined(__cplusplus) && !defined(CINTERFACE)`
- [L4965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4965) **unary_expression** `!defined(CINTERFACE)`
- [L4968–4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4968-L4972) **init_declarator** `IDispatch { public: virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_Percent( /* [retval][out] */ float *pVal) = 0`
- [L4971–4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4971-L4972) **assignment_expression** `get_Percent( /* [retval][out] */ float *pVal) = 0`
- [L4971–4972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4971-L4972) **call_expression** `get_Percent( /* [retval][out] */ float *pVal)`
- [L4974–4975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4974-L4975) **init_declarator** `STDMETHODCALLTYPE put_Percent( /* [in] */ float newVal) = 0`
- [L4977–4978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4977-L4978) **init_declarator** `STDMETHODCALLTYPE get_Duration( /* [retval][out] */ float *pVal) = 0`
- [L4980–4981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4980-L4981) **init_declarator** `STDMETHODCALLTYPE put_Duration( /* [in] */ float newVal) = 0`
- [L4983–4984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4983-L4984) **init_declarator** `STDMETHODCALLTYPE get_Enabled( /* [retval][out] */ VARIANT_BOOL *pfVal) = 0`
- [L4986–4987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4986-L4987) **init_declarator** `STDMETHODCALLTYPE put_Enabled( /* [in] */ VARIANT_BOOL fVal) = 0`
- [L4989–4990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4989-L4990) **init_declarator** `STDMETHODCALLTYPE get_Status( /* [retval][out] */ DXTFILTER_STATUS *peVal) = 0`
- [L4992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4992) **init_declarator** `STDMETHODCALLTYPE Apply( void) = 0`
- [L4994–4995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4994-L4995) **init_declarator** `STDMETHODCALLTYPE Play( /* [optional][in] */ VARIANT varDuration) = 0`
- [L4997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4997) **init_declarator** `STDMETHODCALLTYPE Stop( void) = 0`
- [L5342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5342) **binary_expression** `385A91BC-1E8A`
- [L5342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5342) **binary_expression** `385A91BC-1E8A-4e4a`
- [L5342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5342) **binary_expression** `385A91BC-1E8A-4e4a-A7A6`
- [L5342–5343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L5342-L5343) **binary_expression** `385A91BC-1E8A-4e4a-A7A6-F4FC1E6CA1BD") DXTFilter`


## Call-name cross-reference candidates
- [`CreateSurface`](../../../symbols/23.md#sym-2341a70624b690c74bc70e5e5d9f28e320341556): [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1783)
- [`GetDC`](../../../symbols/ec.md#sym-ec6b18272d100c2c9393e38b888d139e0d1f66a6): [L3838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3838)
- [`GetGenerationId`](../../../symbols/59.md#sym-59a819a39db653ecf9c13438516e52235202a380): [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L383)
- [`GetPixelFormat`](../../../symbols/77.md#sym-77a0a0da6c93e8e011227320864350d741e4566f): [L2542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2542)
- [`GetSurface`](../../../symbols/30.md#sym-306d374c1d3259afc0422c52d378396fadf9628b): [L3166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3166)
- [`GetSurfaceInfo`](../../../symbols/25.md#sym-25ab9d44fc6a7b83a480ad5f0e6864f05ab9d9bf): [L4763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4763)
- [`GetTables`](../../../symbols/52.md#sym-5222c304b471bed679040745254bf1399a47bea2): [L4550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4550)
- [`InitFromDDSurface`](../../../symbols/f0.md#sym-f04dc0511ff11a30ebd447ccfbd073ea0257bb5c): [L3006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3006)
- [`InitSurface`](../../../symbols/f2.md#sym-f22c400fde44cfdc7d2194821acc57a113e84b66): [L2904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2904)
- [`MIDL_INTERFACE`](../../../symbols/83.md#sym-83325ef8b05ba88ea61d62b60c7618c17309a453): [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L379)
- [`PackAndMove`](../../../symbols/c5.md#sym-c5d5ab940c3b74b4ba735441a1526a6f52e3e0fb): [L3453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3453)
- [`PointPick`](../../../symbols/3c.md#sym-3cdcd09b7de87d926b5c787d5be59e44beae07d0): [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1164)
- [`QueryNumProcessors`](../../../symbols/8d.md#sym-8df6baf425ecd5631384fa3f5a97e80f4c2f85c3): [L1389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1389)
- [`SetBindHost`](../../../symbols/5d.md#sym-5d867e3f4e6ba830947e30a5686094660c956eec): [L1260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L1260)
- [`SetFillColor`](../../../symbols/38.md#sym-380414fe716938cdb38ef3ad1a10729e60fb8e21): [L2122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L2122)
- [`SetGradient`](../../../symbols/79.md#sym-79156e30c46470413aeea7beaaba86323959afdb): [L4018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4018)
- [`SetHostUrl`](../../../symbols/98.md#sym-9877ffdab32f54c20317112d0b40020b1683b354): [L4853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4853)
- [`SetOutputSize`](../../../symbols/52.md#sym-524e68cc3f571119a83e53fa2ee5d26a5698a2de): [L3925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L3925)
- [`SetScales`](../../../symbols/82.md#sym-8237a37b3991b4e9b9707fed9ed4fee69a874659): [L4145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4145)
- [`SetService`](../../../symbols/2b.md#sym-2b6ee04a714fb2181a7bfd1b20fa97a9cb9c50c2): [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L605)
- [`Setup`](../../../symbols/cd.md#sym-cdd7bb2816b7a8f88bce0e47be39943bc369516b): [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L825)
- [`get_Capabilities`](../../../symbols/da.md#sym-dae46b6b5c70bff03d4ac7a3be22b24d7da6e056): [L4308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4308)
- [`get_Percent`](../../../symbols/cb.md#sym-cba82575634120c9646c1aebf782353c48d634e7): [L4971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L4971)


## Lexical fallback (review macro or parser coverage)
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L270) `void * __RPC_USER MIDL_user_allocate(size_t);`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L271) `void __RPC_USER MIDL_user_free( void * );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L291) `typedef void *LPSECURITY_ATTRIBUTES;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L400) `HRESULT ( STDMETHODCALLTYPE *QueryInterface )(`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L401) `IDXBaseObject * This,`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L403) `void **ppvObject);`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L405) `ULONG ( STDMETHODCALLTYPE *AddRef )(`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L406) `IDXBaseObject * This);`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L408) `ULONG ( STDMETHODCALLTYPE *Release )(`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L409) `IDXBaseObject * This);`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L411) `HRESULT ( STDMETHODCALLTYPE *GetGenerationId )(`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L412) `IDXBaseObject * This,`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L413) `ULONG *pID);`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L415) `HRESULT ( STDMETHODCALLTYPE *IncrementGenerationId )(`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L416) `IDXBaseObject * This,`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L419) `HRESULT ( STDMETHODCALLTYPE *GetObjectSize )(`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L420) `IDXBaseObject * This,`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L421) `ULONG *pcbSize);`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L428) `CONST_VTBL struct IDXBaseObjectVtbl *lpVtbl;`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L463) `IDXBaseObject * This,`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L464) `ULONG *pID);`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L468) `IRpcStubBuffer *This,`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L469) `IRpcChannelBuffer *_pRpcChannelBuffer,`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L471) `DWORD *_pdwStubPhase);`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L475) `IDXBaseObject * This,`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dxtrans.h#L480) `IRpcStubBuffer *This,`
