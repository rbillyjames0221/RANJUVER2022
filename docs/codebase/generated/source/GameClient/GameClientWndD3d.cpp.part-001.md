# RanSource/GameClient/GameClientWndD3d.cpp — part 1

[Back to file index](GameClientWndD3d.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L2) `SubPath.h` — basename-candidate: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L4) `Dxviewport.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L5) `dxincommand.h` — basename-candidate: [RanSource/Lib_Client/dxincommand.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/dxincommand.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L6) `DxInputDevice.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L7) `DxEffectMan.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L8) `DxSurfaceTex.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxSurfaceTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSurfaceTex.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L10) `DxGlowMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxGlowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L11) `DxPostProcess.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxPostProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPostProcess.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L12) `GLPeriod.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L14) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L15) `DxGlobalStage.h` — basename-candidate: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L16) `s_NetClient.h` — basename-candidate: [RanSource/Lib_Network/s_NetClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetClient.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L17) `DxShadowMap.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L18) `dxparamset.h` — basename-candidate: [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L19) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L20) `DxGlobalStage.h` — basename-candidate: [RanSource/Lib_Client/DxGlobalStage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxGlobalStage.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L21) `GLGaeaClient.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaClient.h)
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L22) `NsSMeshSceneGraph.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L23) `GameClient.h` — relative-exact: [RanSource/GameClient/GameClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L25) `GameClientWnd.h` — relative-exact: [RanSource/GameClient/GameClientWnd.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L26) `D3DFont.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/d3dfont.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/d3dfont.h)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L28) `BlockProg.h` — basename-candidate: [RanSource/Lib_Engine/Utils/BlockProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L29) `CommonWeb.h` — basename-candidate: [RanSource/Lib_Engine/Common/CommonWeb.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CommonWeb.h)
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L31) `DxMeshTexMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L32) `LoadingThread.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/LoadingThread.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/LoadingThread.h)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L34) `InnerInterface.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/InnerInterface.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/InnerInterface.h)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L35) `WaitServerDialogue.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/WaitServerDialogue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/WaitServerDialogue.h)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L36) `GameTextControl.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L37) `DxFontMan.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L39) `Cursor.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/Cursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/Cursor.h)
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L40) `DxSoundMan.h` — basename-candidate: [RanSource/Lib_Engine/DxSound/DxSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundMan.h)
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L42) `BgmSound.h` — basename-candidate: [RanSource/Lib_Engine/DxSound/BgmSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.h)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L43) `accctrl.h` — external/unresolved
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L46) `aclapi.h` — external/unresolved
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L47) `StdAfx.h` — relative-casefold: [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h)
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L48) `tlhelp32.h` — external/unresolved
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L49) `windows.h` — external/unresolved
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L50) `stdlib.h` — external/unresolved
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L51) `shellapi.h` — external/unresolved
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L52) `stdio.h` — external/unresolved
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L53) `time.h` — external/unresolved
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L54) `shlwapi.h` — external/unresolved
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L64) `windows.h` — external/unresolved


## Types, fields, declarations, enumerators and macros
- [L62–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L62-L63) **preproc_def** `#define new DEBUG_NEW`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L67) **declaration** `HANDLE MAINTHREADACTIVE = 0;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L68) **declaration** `BOOL bSpdHackMsgSent(FALSE);`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L129) **declaration** `extern HWND g_hWnd;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L130) **declaration** `HANDLE hDumpDetector = NULL;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L132) **declaration** `HANDLE hTitleDetector = NULL;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L133) **declaration** `HANDLE hTerminator = NULL;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L134) **declaration** `HANDLE hClasseDetector = NULL;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L135) **type_definition** `typedef std::queue<UINT> UINT_QUEUE;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L136) **declaration** `UINT_QUEUE g_AuthMsgBuffer;`


## Conditional compilation and directives
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L61) `#ifdef _DEBUG`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L62) `#define new DEBUG_NEW`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L63) `#endif`


## Function list
- [L70–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L70-L72) `void CheatDetected(CString Msg)` → [`CheatDetected`](../../symbols/8e.md#sym-8e94792828fb8510d1a051135a42120c1881bf20)
- [L74–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L74-L78) `bool IsAddressHooked(unsigned long address)` → [`IsAddressHooked`](../../symbols/67.md#sym-678cd0fcaeb93b2e0803ccdfcbc4d3811f5834c4)
- [L80–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L80-L126) `void MainThreadACH()` → [`MainThreadACH`](../../symbols/bc.md#sym-bc7c083712855428baa52d65d8ff5f80357f872c)
- [L138–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L138-L159) `void killProcessByName(const char *filename)` → [`killProcessByName`](../../symbols/4c.md#sym-4caef89264ad7a289c38bb850254bbd1a28258a4)
- [L160–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L160-L166) `bool TitleWindow(LPCSTR WindowTitle)` → [`TitleWindow`](../../symbols/8a.md#sym-8a3557c6fa0f8db60b2baca9b37b7aa1e5c008c9)
- [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L167-L174) `bool ClasseWindow(LPCSTR WindowClasse)` → [`ClasseWindow`](../../symbols/7d.md#sym-7d47c93e6a2694162d9514e03a3a2dd9e2c4cfa4)
- [L175–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L175-L395) `void TerminatorCheckWindow()` → [`TerminatorCheckWindow`](../../symbols/70.md#sym-70ef70c12badcd77241557e0be0549cff00afe2d)
- [L396–704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L396-L704) `void TitleCheckWindow()` → [`TitleCheckWindow`](../../symbols/8a.md#sym-8add075d52e272c2f674c2a4a3a9ad11b7f04365)
- [L705–711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L705-L711) `void ClasseCheckWindow()` → [`ClasseCheckWindow`](../../symbols/6b.md#sym-6bef8fcc07373ab5e30374e79adb025815302c05)
- [L713–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L713-L719) `HRESULT CGameClientWnd::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )` → [`ConfirmDevice`](../../symbols/15.md#sym-15ed46dfc80cff2a4c702c33ac1f1aab54f08893)
- [L721–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L721-L730) `HRESULT CGameClientWnd::Resize3DEnvironment()` → [`Resize3DEnvironment`](../../symbols/ad.md#sym-addafef309b416c3115b87714ef92ba4a3e2d6ff)
- [L732–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L732-L758) `void CGameClientWnd::OnSize(UINT nType, int cx, int cy)` → [`OnSize`](../../symbols/db.md#sym-db64bbb6cc9609968df36da2bec2e445e6c0b66f)
- [L760–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L760-L778) `HRESULT CGameClientWnd::OneTimeSceneInit()` → [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L780–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L780-L807) `HRESULT CGameClientWnd::CreateObjects()` → [`CreateObjects`](../../symbols/b9.md#sym-b9749dfc9cb99261af503ff79df3839c4ec9c28e)
- [L809–846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L809-L846) `HRESULT CGameClientWnd::InitDeviceObjects()` → [`InitDeviceObjects`](../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L848–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L848-L860) `HRESULT CGameClientWnd::RestoreDeviceObjects()` → [`RestoreDeviceObjects`](../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L862–876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L862-L876) `HRESULT CGameClientWnd::FrameMove3DEnvironment ()` → [`FrameMove3DEnvironment`](../../symbols/d3.md#sym-d3f85d0d293233ec9ec68fa0663866ff1d0b2421)
- [L878–889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L878-L889) `HRESULT CGameClientWnd::Render3DEnvironment ()` → [`Render3DEnvironment`](../../symbols/e8.md#sym-e8fb894b2095e3420ec191512dedb7938d640087)
- [L891–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L891-L926) `HRESULT CGameClientWnd::FrameMove()` → [`FrameMove`](../../symbols/8b.md#sym-8b04baee3a3bc7d13c63de260e8f2bdd197f1799)
- [L928–1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L928-L1024) `HRESULT CGameClientWnd::Render()` → [`Render`](../../symbols/b2.md#sym-b2e402b4da01a2a43c98d68b263f9ea2e8503ccf)
- [L1026–1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1026-L1058) `HRESULT CGameClientWnd::RenderText()` → [`RenderText`](../../symbols/b8.md#sym-b8278da50860fd2311b6617b5a6a43098e659935)
- [L1060–1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1060-L1066) `HRESULT CGameClientWnd::InvalidateDeviceObjects()` → [`InvalidateDeviceObjects`](../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L1068–1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1068-L1075) `HRESULT CGameClientWnd::DeleteDeviceObjects()` → [`DeleteDeviceObjects`](../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L1077–1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1077-L1082) `HRESULT CGameClientWnd::FinalCleanup()` → [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L1084–1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1084-L1088) `void CGameClientWnd::OnSysCommand(UINT nID, LPARAM lParam)` → [`OnSysCommand`](../../symbols/0d.md#sym-0d24e780d42e57b795d7459f8b6f3136036df03e)
- [L1090–1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1090-L1099) `BOOL CGameClientWnd::OnWndMsg(UINT message, WPARAM wParam, LPARAM lParam, LRESULT* pResult)` → [`OnWndMsg`](../../symbols/05.md#sym-0573a1a1d12d3e4069bf91707bc1581f4a31e24c)
- [L1102–1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1102-L1108) `void CGameClientWnd::OnGetMinMaxInfo(MINMAXINFO* lpMMI)` → [`OnGetMinMaxInfo`](../../symbols/42.md#sym-42ec429387c5b1ce1ef6adfd816c5f9f91e28f91)
- [L1110–1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1110-L1115) `BOOL CGameClientWnd::OnNcActivate(BOOL bActive)` → [`OnNcActivate`](../../symbols/7f.md#sym-7fdc9c19023ec784db91d088ff67428226b5535e)
- [L1117–1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1117-L1120) `void CGameClientWnd::OnTimer(UINT nIDEvent)` → [`OnTimer`](../../symbols/3d.md#sym-3d5441d0bbff0f8d768de0b1760ce311173b318d)
- [L1122–1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L1122-L1126) `void CGameClientWnd::OnActivate(UINT nState, CWnd* pWndOther, BOOL bMinimized)` → [`OnActivate`](../../symbols/c7.md#sym-c74bdd4e80bbdb88b2b1ce6a0a1a508d8da3cd54)


### CheatDetected — [L70–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L70-L72)

`void CheatDetected(CString Msg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L71) **call_expression** `DxGlobalStage::GetInstance()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L71) **call_expression** `DxGlobalStage::GetInstance().CloseGame( Msg )`


### IsAddressHooked — [L74–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L74-L78)

`bool IsAddressHooked(unsigned long address)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L76) **cast_expression** `(BYTE*)address`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L76) **init_declarator** `* offsetValue = (BYTE*)address`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0x74`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0x7E`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xE8`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xE8 \|\| *offsetValue == 0xE9`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xE8 \|\| *offsetValue == 0xE9 \|\| *offsetValue == 0x7E`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xE8 \|\| *offsetValue == 0xE9 \|\| *offsetValue == 0x7E \|\| *offsetValue == 0x74`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xE8 \|\| *offsetValue == 0xE9 \|\| *offsetValue == 0x7E \|\| *offsetValue == 0x74 \|\| *offsetValue == 0xFF`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xE9`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **binary_expression** `*offsetValue == 0xFF`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L77) **return_statement** `return (*offsetValue == 0xE8 \|\| *offsetValue == 0xE9 \|\| *offsetValue == 0x7E \|\| *offsetValue == 0x74 \|\| *offsetValue == 0xFF);`


### MainThreadACH — [L80–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L80-L126)

`void MainThreadACH()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L82) **init_declarator** `orig[5] = "<string>"`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L83) **init_declarator** `tocheck[5] = "<string>"`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L84) **init_declarator** `ErrorMsg = "<string>"`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L87) **init_declarator** `*tGTa = NULL`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L88) **call_expression** `GetModuleHandle("<string>")`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L88) **unary_expression** `!GetModuleHandle("<string>")`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L88) **while_statement** `while(!GetModuleHandle("<string>"))`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L90) **call_expression** `Sleep(100)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L93) **call_expression** `GetModuleHandle("<string>")`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L93) **init_declarator** `hMod = GetModuleHandle("<string>")`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L94) **call_expression** `GetProcAddress(hMod, "<string>")`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L96) **call_expression** `memcpy(orig, tGTa, 5)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L99) **call_expression** `GetCurrentThread()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L99) **call_expression** `SetThreadPriority(GetCurrentThread(), THREAD_PRIORITY_LOWEST)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L100) **call_expression** `GetCurrentThread()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L100) **call_expression** `SetThreadPriority(GetCurrentThread(), 0x00010000)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L102) **call_expression** `GetModuleHandleA("<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L102) **call_expression** `GetProcAddress(GetModuleHandleA("<string>"), "<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L102) **cast_expression** `(DWORD)GetProcAddress(GetModuleHandleA("<string>"), "<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L102) **init_declarator** `getTickCount = (DWORD)GetProcAddress(GetModuleHandleA("<string>"), "<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L103) **call_expression** `GetModuleHandleA("<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L103) **call_expression** `GetProcAddress(GetModuleHandleA("<string>"), "<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L103) **cast_expression** `(DWORD)GetProcAddress(GetModuleHandleA("<string>"), "<string>")`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L103) **init_declarator** `queryPerformanceCounter = (DWORD)GetProcAddress(GetModuleHandleA("<string>"), "<string>")`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L105) **while_statement** `while(true)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L108) **call_expression** `VirtualProtect(tGTa, 5, PAGE_EXECUTE_READWRITE, &dwOld)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L109) **call_expression** `memcpy(tocheck, tGTa, 5)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L110) **call_expression** `VirtualProtect(tGTa, 5, dwOld, &dwOld)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **binary_expression** `GetModuleHandleA ("<string>") != NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **binary_expression** `IsAddressHooked(getTickCount) \|\| IsAddressHooked(queryPerformanceCounter)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **binary_expression** `IsAddressHooked(getTickCount) \|\| IsAddressHooked(queryPerformanceCounter) \|\| GetModuleHandleA ("<string>") != NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **binary_expression** `IsAddressHooked(getTickCount) \|\| IsAddressHooked(queryPerformanceCounter) \|\| GetModuleHandleA ("<string>") != NULL \|\| GetModuleHandleA ("<string>") != NULL`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **call_expression** `GetModuleHandleA ("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **call_expression** `IsAddressHooked(getTickCount)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **call_expression** `IsAddressHooked(queryPerformanceCounter)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L112) **if_statement** `if ( IsAddressHooked(getTickCount) \|\| IsAddressHooked(queryPerformanceCounter) \|\| GetModuleHandleA ("<string>") != NULL \|\| GetModuleHandleA ("<string>") != NULL )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L114) **binary_expression** `GLGaeaClient::GetInstance().GetCharacter()->m_wLevel >= 130`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L114) **call_expression** `GLGaeaClient::GetInstance()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L114) **call_expression** `GLGaeaClient::GetInstance().GetCharacter()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L114) **if_statement** `if( GLGaeaClient::GetInstance().GetCharacter()->m_wLevel >= 130 )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L116) **if_statement** `if(!bSpdHackMsgSent)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L116) **unary_expression** `!bSpdHackMsgSent`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L118) **call_expression** `NETSEND ( (NET_MSG_GENERIC*)&NetMsg )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L118) **cast_expression** `(NET_MSG_GENERIC*)&NetMsg`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L119) **assignment_expression** `bSpdHackMsgSent = TRUE`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L124) **call_expression** `Sleep (5000)`


### killProcessByName — [L138–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L138-L159)

`void killProcessByName(const char *filename)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L140) **call_expression** `CreateToolhelp32Snapshot(TH32CS_SNAPALL, NULL)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L140) **init_declarator** `hSnapShot = CreateToolhelp32Snapshot(TH32CS_SNAPALL, NULL)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L142) **assignment_expression** `pEntry.dwSize = sizeof (pEntry)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L142) **sizeof_expression** `sizeof (pEntry)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L143) **call_expression** `Process32First(hSnapShot, &pEntry)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L143) **init_declarator** `hRes = Process32First(hSnapShot, &pEntry)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L144) **while_statement** `while (hRes)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L146) **binary_expression** `strcmp(pEntry.szExeFile, filename) == 0`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L146) **call_expression** `strcmp(pEntry.szExeFile, filename)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L146) **if_statement** `if (strcmp(pEntry.szExeFile, filename) == 0)`
- [L148–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L148-L149) **call_expression** `OpenProcess(PROCESS_TERMINATE, 0, (DWORD) pEntry.th32ProcessID)`
- [L148–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L148-L149) **init_declarator** `hProcess = OpenProcess(PROCESS_TERMINATE, 0, (DWORD) pEntry.th32ProcessID)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L149) **cast_expression** `(DWORD) pEntry.th32ProcessID`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L150) **binary_expression** `hProcess != NULL`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L150) **if_statement** `if (hProcess != NULL)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L152) **call_expression** `TerminateProcess(hProcess, 9)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L153) **call_expression** `CloseHandle(hProcess)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L156) **assignment_expression** `hRes = Process32Next(hSnapShot, &pEntry)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L156) **call_expression** `Process32Next(hSnapShot, &pEntry)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L158) **call_expression** `CloseHandle(hSnapShot)`


### TitleWindow — [L160–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L160-L166)

`bool TitleWindow(LPCSTR WindowTitle)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L161) **call_expression** `FindWindowA(NULL,WindowTitle)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L161) **init_declarator** `WinTitle = FindWindowA(NULL,WindowTitle)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L162) **binary_expression** `WinTitle > 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L162) **if_statement** `if( WinTitle > 0)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L163) **call_expression** `DxGlobalStage::GetInstance()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L163) **call_expression** `DxGlobalStage::GetInstance().CloseGame()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L165) **return_statement** `return true;`


### ClasseWindow — [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L167-L174)

`bool ClasseWindow(LPCSTR WindowClasse)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L168) **call_expression** `FindWindowExA(NULL,NULL,WindowClasse,NULL)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L168) **init_declarator** `WinClasse = FindWindowExA(NULL,NULL,WindowClasse,NULL)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L169) **binary_expression** `WinClasse > 0`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L169) **if_statement** `if( WinClasse > 0)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L170) **call_expression** `DxGlobalStage::GetInstance()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L170) **call_expression** `DxGlobalStage::GetInstance().CloseGame()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L173) **return_statement** `return true;`


### TerminatorCheckWindow — [L175–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L175-L395)

`void TerminatorCheckWindow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L177) **call_expression** `killProcessByName("<string>")`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L178) **call_expression** `killProcessByName("<string>")`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L179) **call_expression** `killProcessByName("<string>")`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L180) **call_expression** `killProcessByName("<string>")`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L181) **call_expression** `killProcessByName("<string>")`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L182) **call_expression** `killProcessByName("<string>")`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L183) **call_expression** `killProcessByName("<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L184) **call_expression** `killProcessByName("<string>")`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L185) **call_expression** `killProcessByName("<string>")`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L186) **call_expression** `killProcessByName("<string>")`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L187) **call_expression** `killProcessByName("<string>")`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L188) **call_expression** `killProcessByName("<string>")`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L189) **call_expression** `killProcessByName("<string>")`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L190) **call_expression** `killProcessByName("<string>")`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L191) **call_expression** `killProcessByName("<string>")`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L192) **call_expression** `killProcessByName("<string>")`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L193) **call_expression** `killProcessByName("<string>")`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L194) **call_expression** `killProcessByName("<string>")`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L195) **call_expression** `killProcessByName("<string>")`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L196) **call_expression** `killProcessByName("<string>")`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L197) **call_expression** `killProcessByName("<string>")`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L198) **call_expression** `killProcessByName("<string>")`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L199) **call_expression** `killProcessByName("<string>")`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L200) **call_expression** `killProcessByName("<string>")`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L201) **call_expression** `killProcessByName("<string>")`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L202) **call_expression** `killProcessByName("<string>")`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L203) **call_expression** `killProcessByName("<string>")`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L204) **call_expression** `killProcessByName("<string>")`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L205) **call_expression** `killProcessByName("<string>")`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L206) **call_expression** `killProcessByName("<string>")`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L207) **call_expression** `killProcessByName("<string>")`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L208) **call_expression** `killProcessByName("<string>")`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L209) **call_expression** `killProcessByName("<string>")`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L210) **call_expression** `killProcessByName("<string>")`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L211) **call_expression** `killProcessByName("<string>")`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L214) **call_expression** `killProcessByName("<string>")`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L215) **call_expression** `killProcessByName("<string>")`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L216) **call_expression** `killProcessByName("<string>")`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L217) **call_expression** `killProcessByName("<string>")`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L218) **call_expression** `killProcessByName("<string>")`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L219) **call_expression** `killProcessByName("<string>")`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L220) **call_expression** `killProcessByName("<string>")`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L221) **call_expression** `killProcessByName("<string>")`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L222) **call_expression** `killProcessByName("<string>")`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L223) **call_expression** `killProcessByName("<string>")`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L224) **call_expression** `killProcessByName("<string>")`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L225) **call_expression** `killProcessByName("<string>")`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L226) **call_expression** `killProcessByName("<string>")`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L227) **call_expression** `killProcessByName("<string>")`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L228) **call_expression** `killProcessByName("<string>")`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L229) **call_expression** `killProcessByName("<string>")`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L230) **call_expression** `killProcessByName("<string>")`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L231) **call_expression** `killProcessByName("<string>")`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L232) **call_expression** `killProcessByName("<string>")`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L233) **call_expression** `killProcessByName("<string>")`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L234) **call_expression** `killProcessByName("<string>")`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L235) **call_expression** `killProcessByName("<string>")`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L236) **call_expression** `killProcessByName("<string>")`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L237) **call_expression** `killProcessByName("<string>")`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L238) **call_expression** `killProcessByName("<string>")`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L239) **call_expression** `killProcessByName("<string>")`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L240) **call_expression** `killProcessByName("<string>")`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L241) **call_expression** `killProcessByName("<string>")`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L242) **call_expression** `killProcessByName("<string>")`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L243) **call_expression** `killProcessByName("<string>")`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L244) **call_expression** `killProcessByName("<string>")`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L245) **call_expression** `killProcessByName("<string>")`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L246) **call_expression** `killProcessByName("<string>")`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L247) **call_expression** `killProcessByName("<string>")`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L248) **call_expression** `killProcessByName("<string>")`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L249) **call_expression** `killProcessByName("<string>")`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L250) **call_expression** `killProcessByName("<string>")`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L251) **call_expression** `killProcessByName("<string>")`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L252) **call_expression** `killProcessByName("<string>")`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L253) **call_expression** `killProcessByName("<string>")`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L254) **call_expression** `killProcessByName("<string>")`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L255) **call_expression** `killProcessByName("<string>")`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L256) **call_expression** `killProcessByName("<string>")`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L257) **call_expression** `killProcessByName("<string>")`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L259) **call_expression** `killProcessByName("<string>")`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L260) **call_expression** `killProcessByName("<string>")`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L261) **call_expression** `killProcessByName("<string>")`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L262) **call_expression** `killProcessByName("<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L263) **call_expression** `killProcessByName("<string>")`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L264) **call_expression** `killProcessByName("<string>")`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L265) **call_expression** `killProcessByName("<string>")`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L266) **call_expression** `killProcessByName("<string>")`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L267) **call_expression** `killProcessByName("<string>")`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L268) **call_expression** `killProcessByName("<string>")`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L269) **call_expression** `killProcessByName("<string>")`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L270) **call_expression** `killProcessByName("<string>")`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L271) **call_expression** `killProcessByName("<string>")`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L272) **call_expression** `killProcessByName("<string>")`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L273) **call_expression** `killProcessByName("<string>")`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L274) **call_expression** `killProcessByName("<string>")`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L275) **call_expression** `killProcessByName("<string>")`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L276) **call_expression** `killProcessByName("<string>")`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L277) **call_expression** `killProcessByName("<string>")`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L278) **call_expression** `killProcessByName("<string>")`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L279) **call_expression** `killProcessByName("<string>")`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L280) **call_expression** `killProcessByName("<string>")`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L281) **call_expression** `killProcessByName("<string>")`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L282) **call_expression** `killProcessByName("<string>")`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L283) **call_expression** `killProcessByName("<string>")`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L284) **call_expression** `killProcessByName("<string>")`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L285) **call_expression** `killProcessByName("<string>")`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L286) **call_expression** `killProcessByName("<string>")`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L287) **call_expression** `killProcessByName("<string>")`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L288) **call_expression** `killProcessByName("<string>")`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L289) **call_expression** `killProcessByName("<string>")`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L290) **call_expression** `killProcessByName("<string>")`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L291) **call_expression** `killProcessByName("<string>")`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L292) **call_expression** `killProcessByName("<string>")`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L293) **call_expression** `killProcessByName("<string>")`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L294) **call_expression** `killProcessByName("<string>")`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L295) **call_expression** `killProcessByName("<string>")`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L296) **call_expression** `killProcessByName("<string>")`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L297) **call_expression** `killProcessByName("<string>")`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L298) **call_expression** `killProcessByName("<string>")`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L299) **call_expression** `killProcessByName("<string>")`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L300) **call_expression** `killProcessByName("<string>")`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L301) **call_expression** `killProcessByName("<string>")`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L302) **call_expression** `killProcessByName("<string>")`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L303) **call_expression** `killProcessByName("<string>")`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L304) **call_expression** `killProcessByName("<string>")`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L305) **call_expression** `killProcessByName("<string>")`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L306) **call_expression** `killProcessByName("<string>")`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L307) **call_expression** `killProcessByName("<string>")`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L308) **call_expression** `killProcessByName("<string>")`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L309) **call_expression** `killProcessByName("<string>")`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L310) **call_expression** `killProcessByName("<string>")`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L311) **call_expression** `killProcessByName("<string>")`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L312) **call_expression** `killProcessByName("<string>")`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L313) **call_expression** `killProcessByName("<string>")`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L314) **call_expression** `killProcessByName("<string>")`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L315) **call_expression** `killProcessByName("<string>")`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L316) **call_expression** `killProcessByName("<string>")`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L317) **call_expression** `killProcessByName("<string>")`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L318) **call_expression** `killProcessByName("<string>")`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L319) **call_expression** `killProcessByName("<string>")`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L320) **call_expression** `killProcessByName("<string>")`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L321) **call_expression** `killProcessByName("<string>")`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L322) **call_expression** `killProcessByName("<string>")`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L323) **call_expression** `killProcessByName("<string>")`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L324) **call_expression** `killProcessByName("<string>")`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L325) **call_expression** `killProcessByName("<string>")`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L326) **call_expression** `killProcessByName("<string>")`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L327) **call_expression** `killProcessByName("<string>")`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L328) **call_expression** `killProcessByName("<string>")`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L329) **call_expression** `killProcessByName("<string>")`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L330) **call_expression** `killProcessByName("<string>")`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L331) **call_expression** `killProcessByName("<string>")`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L332) **call_expression** `killProcessByName("<string>")`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L333) **call_expression** `killProcessByName("<string>")`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L334) **call_expression** `killProcessByName("<string>")`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L335) **call_expression** `killProcessByName("<string>")`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L336) **call_expression** `killProcessByName("<string>")`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L337) **call_expression** `killProcessByName("<string>")`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L338) **call_expression** `killProcessByName("<string>")`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L339) **call_expression** `killProcessByName("<string>")`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L340) **call_expression** `killProcessByName("<string>")`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L341) **call_expression** `killProcessByName("<string>")`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L342) **call_expression** `killProcessByName("<string>")`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L343) **call_expression** `killProcessByName("<string>")`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L344) **call_expression** `killProcessByName("<string>")`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L345) **call_expression** `killProcessByName("<string>")`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L346) **call_expression** `killProcessByName("<string>")`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L347) **call_expression** `killProcessByName("<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L348) **call_expression** `killProcessByName("<string>")`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L349) **call_expression** `killProcessByName("<string>")`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L350) **call_expression** `killProcessByName("<string>")`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L351) **call_expression** `killProcessByName("<string>")`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L352) **call_expression** `killProcessByName("<string>")`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L353) **call_expression** `killProcessByName("<string>")`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L354) **call_expression** `killProcessByName("<string>")`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L355) **call_expression** `killProcessByName("<string>")`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L356) **call_expression** `killProcessByName("<string>")`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L357) **call_expression** `killProcessByName("<string>")`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L358) **call_expression** `killProcessByName("<string>")`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L359) **call_expression** `killProcessByName("<string>")`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L360) **call_expression** `killProcessByName("<string>")`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L361) **call_expression** `killProcessByName("<string>")`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L362) **call_expression** `killProcessByName("<string>")`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L363) **call_expression** `killProcessByName("<string>")`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L364) **call_expression** `killProcessByName("<string>")`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L365) **call_expression** `killProcessByName("<string>")`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L366) **call_expression** `killProcessByName("<string>")`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L367) **call_expression** `killProcessByName("<string>")`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L368) **call_expression** `killProcessByName("<string>")`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L369) **call_expression** `killProcessByName("<string>")`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L370) **call_expression** `killProcessByName("<string>")`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L371) **call_expression** `killProcessByName("<string>")`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L372) **call_expression** `killProcessByName("<string>")`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L373) **call_expression** `killProcessByName("<string>")`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L374) **call_expression** `killProcessByName("<string>")`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L375) **call_expression** `killProcessByName("<string>")`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L376) **call_expression** `killProcessByName("<string>")`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L377) **call_expression** `killProcessByName("<string>")`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L378) **call_expression** `killProcessByName("<string>")`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L379) **call_expression** `killProcessByName("<string>")`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L380) **call_expression** `killProcessByName("<string>")`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L381) **call_expression** `killProcessByName("<string>")`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L382) **call_expression** `killProcessByName("<string>")`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L383) **call_expression** `killProcessByName("<string>")`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L384) **call_expression** `killProcessByName("<string>")`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L385) **call_expression** `killProcessByName("<string>")`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L386) **call_expression** `killProcessByName("<string>")`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L387) **call_expression** `killProcessByName("<string>")`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L388) **call_expression** `killProcessByName("<string>")`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L389) **call_expression** `killProcessByName("<string>")`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L390) **call_expression** `killProcessByName("<string>")`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L391) **call_expression** `killProcessByName("<string>")`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L392) **call_expression** `killProcessByName("<string>")`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L393) **call_expression** `killProcessByName("<string>")`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L394) **call_expression** `killProcessByName("<string>")`


### TitleCheckWindow — [L396–704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L396-L704)

`void TitleCheckWindow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L398) **call_expression** `TitleWindow("<string>")`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L399) **call_expression** `TitleWindow("<string>")`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L400) **call_expression** `TitleWindow("<string>")`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L401) **call_expression** `TitleWindow("<string>")`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L402) **call_expression** `TitleWindow("<string>")`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L403) **call_expression** `TitleWindow("<string>")`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L404) **call_expression** `TitleWindow("<string>")`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L405) **call_expression** `TitleWindow("<string>")`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L406) **call_expression** `TitleWindow("<string>")`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L407) **call_expression** `TitleWindow("<string>")`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L408) **call_expression** `TitleWindow("<string>")`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L409) **call_expression** `TitleWindow("<string>")`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L410) **call_expression** `TitleWindow("<string>")`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L411) **call_expression** `TitleWindow("<string>")`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L412) **call_expression** `TitleWindow("<string>")`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L413) **call_expression** `TitleWindow("<string>")`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L414) **call_expression** `TitleWindow("<string>")`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L415) **call_expression** `TitleWindow("<string>")`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L416) **call_expression** `TitleWindow("<string>")`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L417) **call_expression** `TitleWindow("<string>")`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L418) **call_expression** `TitleWindow("<string>")`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L419) **call_expression** `TitleWindow("<string>")`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L420) **call_expression** `TitleWindow("<string>")`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L421) **call_expression** `TitleWindow("<string>")`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L422) **call_expression** `TitleWindow("<string>")`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L423) **call_expression** `TitleWindow("<string>")`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L424) **call_expression** `TitleWindow("<string>")`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L425) **call_expression** `TitleWindow("<string>")`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L426) **call_expression** `TitleWindow("<string>")`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L427) **call_expression** `TitleWindow("<string>")`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L428) **call_expression** `TitleWindow("<string>")`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L429) **call_expression** `TitleWindow("<string>")`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L430) **call_expression** `TitleWindow("<string>")`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L431) **call_expression** `TitleWindow("<string>")`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L433) **call_expression** `TitleWindow("<string>")`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L434) **call_expression** `TitleWindow("<string>")`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L435) **call_expression** `TitleWindow("<string>")`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L436) **call_expression** `TitleWindow("<string>")`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L437) **call_expression** `TitleWindow("<string>")`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L438) **call_expression** `TitleWindow("<string>")`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L439) **call_expression** `TitleWindow("<string>")`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L440) **call_expression** `TitleWindow("<string>")`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L441) **call_expression** `TitleWindow("<string>")`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L442) **call_expression** `TitleWindow("<string>")`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L443) **call_expression** `TitleWindow("<string>")`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L444) **call_expression** `TitleWindow("<string>")`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L445) **call_expression** `TitleWindow("<string>")`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L446) **call_expression** `TitleWindow("<string>")`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L447) **call_expression** `TitleWindow("<string>")`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L448) **call_expression** `TitleWindow("<string>")`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L449) **call_expression** `TitleWindow("<string>")`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L450) **call_expression** `TitleWindow("<string>")`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L451) **call_expression** `TitleWindow("<string>")`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L452) **call_expression** `TitleWindow("<string>")`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L453) **call_expression** `TitleWindow("<string>")`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L454) **call_expression** `TitleWindow("<string>")`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L455) **call_expression** `TitleWindow("<string>")`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L456) **call_expression** `TitleWindow("<string>")`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L457) **call_expression** `TitleWindow("<string>")`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L458) **call_expression** `TitleWindow("<string>")`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L459) **call_expression** `TitleWindow("<string>")`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L460) **call_expression** `TitleWindow("<string>")`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L461) **call_expression** `TitleWindow("<string>")`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L466) **call_expression** `TitleWindow("<string>")`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L467) **call_expression** `TitleWindow("<string>")`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L468) **call_expression** `TitleWindow("<string>")`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L469) **call_expression** `TitleWindow("<string>")`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L473) **call_expression** `TitleWindow("<string>")`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L478) **call_expression** `TitleWindow("<string>")`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L479) **call_expression** `TitleWindow("<string>")`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L480) **call_expression** `TitleWindow("<string>")`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L481) **call_expression** `TitleWindow("<string>")`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L482) **call_expression** `TitleWindow("<string>")`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L483) **call_expression** `TitleWindow("<string>")`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L484) **call_expression** `TitleWindow("<string>")`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L485) **call_expression** `TitleWindow("<string>")`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L486) **call_expression** `TitleWindow("<string>")`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L489) **call_expression** `TitleWindow("<string>")`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L490) **call_expression** `TitleWindow("<string>")`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L491) **call_expression** `TitleWindow("<string>")`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L492) **call_expression** `TitleWindow("<string>")`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L493) **call_expression** `TitleWindow("<string>")`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L494) **call_expression** `TitleWindow("<string>")`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L495) **call_expression** `TitleWindow("<string>")`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L496) **call_expression** `TitleWindow("<string>")`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L497) **call_expression** `TitleWindow("<string>")`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L498) **call_expression** `TitleWindow("<string>")`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L499) **call_expression** `TitleWindow("<string>")`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L500) **call_expression** `TitleWindow("<string>")`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L501) **call_expression** `TitleWindow("<string>")`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L502) **call_expression** `TitleWindow("<string>")`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L503) **call_expression** `TitleWindow("<string>")`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L504) **call_expression** `TitleWindow("<string>")`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L505) **call_expression** `TitleWindow("<string>")`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L506) **call_expression** `TitleWindow("<string>")`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L507) **call_expression** `TitleWindow("<string>")`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L508) **call_expression** `TitleWindow("<string>")`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L509) **call_expression** `TitleWindow("<string>")`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L510) **call_expression** `TitleWindow("<string>")`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L511) **call_expression** `TitleWindow("<string>")`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L512) **call_expression** `TitleWindow("<string>")`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L513) **call_expression** `TitleWindow("<string>")`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L514) **call_expression** `TitleWindow("<string>")`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L515) **call_expression** `TitleWindow("<string>")`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L516) **call_expression** `TitleWindow("<string>")`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L517) **call_expression** `TitleWindow("<string>")`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L518) **call_expression** `TitleWindow("<string>")`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L519) **call_expression** `TitleWindow("<string>")`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L520) **call_expression** `TitleWindow("<string>")`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L521) **call_expression** `TitleWindow("<string>")`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L522) **call_expression** `TitleWindow("<string>")`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L523) **call_expression** `TitleWindow("<string>")`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L524) **call_expression** `TitleWindow("<string>")`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L525) **call_expression** `TitleWindow("<string>")`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L526) **call_expression** `TitleWindow("<string>")`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L527) **call_expression** `TitleWindow("<string>")`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L528) **call_expression** `TitleWindow("<string>")`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L529) **call_expression** `TitleWindow("<string>")`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L530) **call_expression** `TitleWindow("<string>")`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L531) **call_expression** `TitleWindow("<string>")`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L532) **call_expression** `TitleWindow("<string>")`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L533) **call_expression** `TitleWindow("<string>")`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L534) **call_expression** `TitleWindow("<string>")`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L535) **call_expression** `TitleWindow("<string>")`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L536) **call_expression** `TitleWindow("<string>")`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L537) **call_expression** `TitleWindow("<string>")`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L538) **call_expression** `TitleWindow("<string>")`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L539) **call_expression** `TitleWindow("<string>")`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L540) **call_expression** `TitleWindow("<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L541) **call_expression** `TitleWindow("<string>")`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L542) **call_expression** `TitleWindow("<string>")`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L543) **call_expression** `TitleWindow("<string>")`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L544) **call_expression** `TitleWindow("<string>")`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L545) **call_expression** `TitleWindow("<string>")`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L546) **call_expression** `TitleWindow("<string>")`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L547) **call_expression** `TitleWindow("<string>")`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L548) **call_expression** `TitleWindow("<string>")`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L549) **call_expression** `TitleWindow("<string>")`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L550) **call_expression** `TitleWindow("<string>")`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L551) **call_expression** `TitleWindow("<string>")`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L552) **call_expression** `TitleWindow("<string>")`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L553) **call_expression** `TitleWindow("<string>")`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L554) **call_expression** `TitleWindow("<string>")`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L555) **call_expression** `TitleWindow("<string>")`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L556) **call_expression** `TitleWindow("<string>")`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L557) **call_expression** `TitleWindow("<string>")`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L558) **call_expression** `TitleWindow("<string>")`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L559) **call_expression** `TitleWindow("<string>")`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L560) **call_expression** `TitleWindow("<string>")`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L561) **call_expression** `TitleWindow("<string>")`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L562) **call_expression** `TitleWindow("<string>")`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L563) **call_expression** `TitleWindow("<string>")`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L564) **call_expression** `TitleWindow("<string>")`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L565) **call_expression** `TitleWindow("<string>")`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L566) **call_expression** `TitleWindow("<string>")`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L567) **call_expression** `TitleWindow("<string>")`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L568) **call_expression** `TitleWindow("<string>")`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L569) **call_expression** `TitleWindow("<string>")`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L570) **call_expression** `TitleWindow("<string>")`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L571) **call_expression** `TitleWindow("<string>")`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L572) **call_expression** `TitleWindow("<string>")`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L573) **call_expression** `TitleWindow("<string>")`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L574) **call_expression** `TitleWindow("<string>")`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L575) **call_expression** `TitleWindow("<string>")`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L576) **call_expression** `TitleWindow("<string>")`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L577) **call_expression** `TitleWindow("<string>")`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L578) **call_expression** `TitleWindow("<string>")`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L579) **call_expression** `TitleWindow("<string>")`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L580) **call_expression** `TitleWindow("<string>")`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L581) **call_expression** `TitleWindow("<string>")`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L582) **call_expression** `TitleWindow("<string>")`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L583) **call_expression** `TitleWindow("<string>")`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L584) **call_expression** `TitleWindow("<string>")`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L585) **call_expression** `TitleWindow("<string>")`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L586) **call_expression** `TitleWindow("<string>")`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L587) **call_expression** `TitleWindow("<string>")`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L588) **call_expression** `TitleWindow("<string>")`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L589) **call_expression** `TitleWindow("<string>")`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L590) **call_expression** `TitleWindow("<string>")`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L591) **call_expression** `TitleWindow("<string>")`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L592) **call_expression** `TitleWindow("<string>")`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L593) **call_expression** `TitleWindow("<string>")`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L594) **call_expression** `TitleWindow("<string>")`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L595) **call_expression** `TitleWindow("<string>")`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L596) **call_expression** `TitleWindow("<string>")`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L597) **call_expression** `TitleWindow("<string>")`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L598) **call_expression** `TitleWindow("<string>")`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L599) **call_expression** `TitleWindow("<string>")`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L600) **call_expression** `TitleWindow("<string>")`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L601) **call_expression** `TitleWindow("<string>")`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L602) **call_expression** `TitleWindow("<string>")`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L603) **call_expression** `TitleWindow("<string>")`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L604) **call_expression** `TitleWindow("<string>")`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L605) **call_expression** `TitleWindow("<string>")`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L606) **call_expression** `TitleWindow("<string>")`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L607) **call_expression** `TitleWindow("<string>")`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L608) **call_expression** `TitleWindow("<string>")`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L609) **call_expression** `TitleWindow("<string>")`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L610) **call_expression** `TitleWindow("<string>")`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L611) **call_expression** `TitleWindow("<string>")`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L612) **call_expression** `TitleWindow("<string>")`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L613) **call_expression** `TitleWindow("<string>")`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L614) **call_expression** `TitleWindow("<string>")`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L615) **call_expression** `TitleWindow("<string>")`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L616) **call_expression** `TitleWindow("<string>")`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L617) **call_expression** `TitleWindow("<string>")`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L618) **call_expression** `TitleWindow("<string>")`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L619) **call_expression** `TitleWindow("<string>")`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L620) **call_expression** `TitleWindow("<string>")`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L621) **call_expression** `TitleWindow("<string>")`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L622) **call_expression** `TitleWindow("<string>")`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L623) **call_expression** `TitleWindow("<string>")`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L624) **call_expression** `TitleWindow("<string>")`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L625) **call_expression** `TitleWindow("<string>")`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L626) **call_expression** `TitleWindow("<string>")`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L627) **call_expression** `TitleWindow("<string>")`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L628) **call_expression** `TitleWindow("<string>")`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L629) **call_expression** `TitleWindow("<string>")`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L630) **call_expression** `TitleWindow("<string>")`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L631) **call_expression** `TitleWindow("<string>")`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L632) **call_expression** `TitleWindow("<string>")`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L633) **call_expression** `TitleWindow("<string>")`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L634) **call_expression** `TitleWindow("<string>")`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L635) **call_expression** `TitleWindow("<string>")`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L636) **call_expression** `TitleWindow("<string>")`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L637) **call_expression** `TitleWindow("<string>")`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L638) **call_expression** `TitleWindow("<string>")`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L639) **call_expression** `TitleWindow("<string>")`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L640) **call_expression** `TitleWindow("<string>")`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L641) **call_expression** `TitleWindow("<string>")`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L642) **call_expression** `TitleWindow("<string>")`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L643) **call_expression** `TitleWindow("<string>")`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L644) **call_expression** `TitleWindow("<string>")`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L645) **call_expression** `TitleWindow("<string>")`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L646) **call_expression** `TitleWindow("<string>")`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L647) **call_expression** `TitleWindow("<string>")`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L648) **call_expression** `TitleWindow("<string>")`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L649) **call_expression** `TitleWindow("<string>")`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L650) **call_expression** `TitleWindow("<string>")`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L651) **call_expression** `TitleWindow("<string>")`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L652) **call_expression** `TitleWindow("<string>")`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L653) **call_expression** `TitleWindow("<string>")`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L654) **call_expression** `TitleWindow("<string>")`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L655) **call_expression** `TitleWindow("<string>")`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L656) **call_expression** `TitleWindow("<string>")`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L657) **call_expression** `TitleWindow("<string>")`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L658) **call_expression** `TitleWindow("<string>")`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L659) **call_expression** `TitleWindow("<string>")`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L660) **call_expression** `TitleWindow("<string>")`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L661) **call_expression** `TitleWindow("<string>")`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L662) **call_expression** `TitleWindow("<string>")`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L663) **call_expression** `TitleWindow("<string>")`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L664) **call_expression** `TitleWindow("<string>")`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L665) **call_expression** `TitleWindow("<string>")`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L666) **call_expression** `TitleWindow("<string>")`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L667) **call_expression** `TitleWindow("<string>")`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L668) **call_expression** `TitleWindow("<string>")`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L669) **call_expression** `TitleWindow("<string>")`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L670) **call_expression** `TitleWindow("<string>")`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L671) **call_expression** `TitleWindow("<string>")`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L672) **call_expression** `TitleWindow("<string>")`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L673) **call_expression** `TitleWindow("<string>")`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L674) **call_expression** `TitleWindow("<string>")`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L675) **call_expression** `TitleWindow("<string>")`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L676) **call_expression** `TitleWindow("<string>")`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L677) **call_expression** `TitleWindow("<string>")`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L678) **call_expression** `TitleWindow("<string>")`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L679) **call_expression** `TitleWindow("<string>")`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L680) **call_expression** `TitleWindow("<string>")`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L681) **call_expression** `TitleWindow("<string>")`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L682) **call_expression** `TitleWindow("<string>")`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L683) **call_expression** `TitleWindow("<string>")`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L684) **call_expression** `TitleWindow("<string>")`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L685) **call_expression** `TitleWindow("<string>")`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L686) **call_expression** `TitleWindow("<string>")`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L687) **call_expression** `TitleWindow("<string>")`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L688) **call_expression** `TitleWindow("<string>")`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L689) **call_expression** `TitleWindow("<string>")`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L690) **call_expression** `TitleWindow("<string>")`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L691) **call_expression** `TitleWindow("<string>")`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L692) **call_expression** `TitleWindow("<string>")`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L693) **call_expression** `TitleWindow("<string>")`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L694) **call_expression** `TitleWindow("<string>")`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L695) **call_expression** `TitleWindow("<string>")`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L696) **call_expression** `TitleWindow("<string>")`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L697) **call_expression** `TitleWindow("<string>")`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L698) **call_expression** `TitleWindow("<string>")`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L699) **call_expression** `TitleWindow("<string>")`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L700) **call_expression** `TitleWindow("<string>")`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L701) **call_expression** `TitleWindow("<string>")`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L702) **call_expression** `TitleWindow("<string>")`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L703) **call_expression** `TitleWindow("<string>")`


### ClasseCheckWindow — [L705–711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L705-L711)

`void ClasseCheckWindow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CGameClientWnd::ConfirmDevice — [L713–719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L713-L719)

`HRESULT CGameClientWnd::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L715) **binary_expression** `dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L715) **if_statement** `if ( dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L716) **return_statement** `return E_FAIL;`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L718) **return_statement** `return S_OK;`


### CGameClientWnd::Resize3DEnvironment — [L721–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L721-L730)

`HRESULT CGameClientWnd::Resize3DEnvironment()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L723) **init_declarator** `hr=S_OK`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L724) **assignment_expression** `hr = CD3DApplication::Resize3DEnvironment()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L724) **call_expression** `CD3DApplication::Resize3DEnvironment()`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L725) **call_expression** `FAILED(hr)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L725) **if_statement** `if ( FAILED(hr) )`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L725) **return_statement** `return hr;`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L727) **call_expression** `DxGlobalStage::GetInstance()`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L727) **call_expression** `DxGlobalStage::GetInstance().ReSizeWindow ( m_d3dpp.BackBufferWidth, m_d3dpp.BackBufferHeight )`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L729) **return_statement** `return S_OK;`


### CGameClientWnd::OnSize — [L732–758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L732-L758)

`void CGameClientWnd::OnSize(UINT nType, int cx, int cy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L734) **call_expression** `CWnd::OnSize(nType, cx, cy)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L737) **call_expression** `GetClientRect ( &rectWnd )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L739) **call_expression** `rectWnd.Width()`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L739) **init_declarator** `wWidth = rectWnd.Width()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L740) **call_expression** `rectWnd.Height()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L740) **init_declarator** `wHeight = rectWnd.Height()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L742) **binary_expression** `!RANPARAM::bScrWindowed && GetD3dDevice()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L742) **call_expression** `GetD3dDevice()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L742) **if_statement** `if ( !RANPARAM::bScrWindowed && GetD3dDevice() )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L742) **unary_expression** `!RANPARAM::bScrWindowed`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L744) **init_declarator** `pBackBuffer=NULL`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L745) **call_expression** `GetD3dDevice()`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L745) **call_expression** `GetD3dDevice()->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L747) **if_statement** `if ( pBackBuffer )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L749) **call_expression** `pBackBuffer->GetDesc( &m_d3dsdBackBuffer )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L750) **call_expression** `pBackBuffer->Release()`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L752) **assignment_expression** `wWidth = static_cast<WORD> ( m_d3dsdBackBuffer.Width )`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L752) **call_expression** `static_cast<WORD> ( m_d3dsdBackBuffer.Width )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L753) **assignment_expression** `wHeight = static_cast<WORD> ( m_d3dsdBackBuffer.Height )`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L753) **call_expression** `static_cast<WORD> ( m_d3dsdBackBuffer.Height )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L757) **call_expression** `ReSizeWindow ( wWidth, wHeight )`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L757) **if_statement** `if ( m_bCreated )`


### CGameClientWnd::OneTimeSceneInit — [L760–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L760-L778)

`HRESULT CGameClientWnd::OneTimeSceneInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L763) **call_expression** `AfxGetApp()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L763) **cast_expression** `(CGameClientApp *) AfxGetApp()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L763) **init_declarator** `*pFrame = (CGameClientApp *) AfxGetApp()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L765) **assignment_expression** `hr = DxResponseMan::GetInstance().OneTimeSceneInit ( pFrame->m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L765) **call_expression** `DxResponseMan::GetInstance()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L765) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( pFrame->m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L767) **call_expression** `FAILED(hr)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L767) **if_statement** `if ( FAILED(hr) )`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L769) **return_statement** `return E_FAIL;`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L772) **assignment_expression** `dxincommand::bDISP_CONSOLE = RANPARAM::bDISP_CONSOLE`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L773) **assignment_expression** `dxincommand::bDISP_FPS = RANPARAM::bDISP_FPS`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L775) **call_expression** `CCommonWeb::Get()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L775) **call_expression** `CCommonWeb::Get()->Create( (CWnd*)this, &m_bVisibleGUI, &m_rtBoundGUI )`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L775) **cast_expression** `(CWnd*)this`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L775) **if_statement** `if( m_bEnableGUI )`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L777) **return_statement** `return S_OK;`


### CGameClientWnd::CreateObjects — [L780–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L780-L807)

`HRESULT CGameClientWnd::CreateObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L782) **call_expression** `DxFontMan::GetInstance()`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L782) **call_expression** `DxFontMan::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L783) **call_expression** `DxFontMan::GetInstance()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L783) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L783) **init_declarator** `* pD3dFont9 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L784) **binary_expression** `D3DFONT_SHADOW\|D3DFONT_ASCII`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L784) **call_expression** `DxFontMan::GetInstance()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L784) **call_expression** `DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 8, D3DFONT_SHADOW\|D3DFONT_ASCII )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L784) **init_declarator** `* pD3dFont8 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 8, D3DFONT_SHADOW\|D3DFONT_ASCII )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L785) **call_expression** `CDebugSet::InitDeviceObjects( pD3dFont9 )`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L787) **init_declarator** `hr = S_OK`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L789) **assignment_expression** `hr = NLOADINGTHREAD::StartThreadLOAD ( &m_pd3dDevice, m_hWnd, ((CGameClientApp*)AfxGetApp())->m_szAppPath, CString("<string>"), CString("<string>"), FALSE )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L789) **call_expression** `AfxGetApp()`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L789) **call_expression** `CString("<string>")`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L789) **call_expression** `NLOADINGTHREAD::StartThreadLOAD ( &m_pd3dDevice, m_hWnd, ((CGameClientApp*)AfxGetApp())->m_szAppPath, CString("<string>"), CString("<string>"), FALSE )`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L789) **cast_expression** `(CGameClientApp*)AfxGetApp()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L790) **call_expression** `FAILED(hr)`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L790) **if_statement** `if( FAILED(hr) )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L790) **return_statement** `return E_FAIL;`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L792) **call_expression** `NLOADINGTHREAD::WaitThread ()`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L794) **assignment_expression** `hr = InitDeviceObjects ()`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L794) **call_expression** `InitDeviceObjects ()`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L795) **call_expression** `FAILED(hr)`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L795) **if_statement** `if( FAILED(hr) )`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L797) **call_expression** `NLOADINGTHREAD::EndThread ()`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L798) **return_statement** `return hr;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L801) **call_expression** `NLOADINGTHREAD::EndThread ()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L803) **assignment_expression** `hr = RestoreDeviceObjects()`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L803) **call_expression** `RestoreDeviceObjects()`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L804) **call_expression** `FAILED(hr)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L804) **if_statement** `if( FAILED(hr) )`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L804) **return_statement** `return hr;`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L806) **return_statement** `return hr;`


### CGameClientWnd::InitDeviceObjects — [L809–846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L809-L846)

`HRESULT CGameClientWnd::InitDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L811) **init_declarator** `hr = S_OK`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L812) **call_expression** `AfxGetApp()`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L812) **cast_expression** `(CGameClientApp *) AfxGetApp()`
- [L812](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L812) **init_declarator** `*pFrame = (CGameClientApp *) AfxGetApp()`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L814) **call_expression** `DxViewPort::GetInstance()`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L814) **call_expression** `DxViewPort::GetInstance().InitDeviceObjects ( m_pd3dDevice, m_hWnd )`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L815) **call_expression** `DxResponseMan::GetInstance()`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L815) **call_expression** `DxResponseMan::GetInstance().InitDeviceObjects ( m_pd3dDevice, TRUE )`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L818) **call_expression** `sDirectional.SetDefault()`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L819) **assignment_expression** `sDirectional.m_Light.Diffuse = D3DXCOLOR(0,0,0,1)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L819) **call_expression** `D3DXCOLOR(0,0,0,1)`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L820) **assignment_expression** `sDirectional.m_Light.Ambient = D3DXCOLOR(0,0,0,1)`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L820) **call_expression** `D3DXCOLOR(0,0,0,1)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L821) **call_expression** `DxLightMan::SetDefDirect ( sDirectional )`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L823) **init_declarator** `wWidth = m_wndSizeX`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L824) **init_declarator** `wHeight = m_wndSizeY`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L826) **call_expression** `DxGlobalStage::GetInstance()`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L826) **call_expression** `DxGlobalStage::GetInstance().SetD3DApp(this)`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L827) **assignment_expression** `hr = DxGlobalStage::GetInstance().OneTimeSceneInit ( pFrame->m_szAppPath, m_hWndApp, FALSE, wWidth, wHeight )`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L827) **call_expression** `DxGlobalStage::GetInstance()`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L827) **call_expression** `DxGlobalStage::GetInstance().OneTimeSceneInit ( pFrame->m_szAppPath, m_hWndApp, FALSE, wWidth, wHeight )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L828) **call_expression** `FAILED(hr)`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L828) **if_statement** `if ( FAILED(hr) )`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L828) **return_statement** `return hr;`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L830) **assignment_expression** `hr = DxGlobalStage::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L830) **call_expression** `DxGlobalStage::GetInstance()`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L830) **call_expression** `DxGlobalStage::GetInstance().InitDeviceObjects ( m_pd3dDevice )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L831) **call_expression** `FAILED(hr)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L831) **if_statement** `if ( FAILED(hr) )`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L831) **return_statement** `return hr;`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L833) **call_expression** `NSOCTREE::EnableDynamicLoad()`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L835) **call_expression** `LOADINGSTEP::SETSTEP ( 11 )`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L837) **init_declarator** `szFullPath[MAX_PATH] = {0}`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L838) **call_expression** `StringCchCopy ( szFullPath, MAX_PATH, pFrame->m_szAppPath )`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L839) **call_expression** `StringCchCat ( szFullPath, MAX_PATH, SUBPATH::OBJ_FILE_EDIT )`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L841) **call_expression** `CCursor::GetInstance()`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L841) **call_expression** `CCursor::GetInstance().SetGameCursor ( RANPARAM::bGameCursor )`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L842) **call_expression** `CCursor::GetInstance()`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L842) **call_expression** `CCursor::GetInstance().OneTimeSceneInit(szFullPath,m_hWnd)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L843) **call_expression** `CCursor::GetInstance()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L843) **call_expression** `CCursor::GetInstance().InitDeviceObjects ()`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L845) **return_statement** `return S_OK;`


### CGameClientWnd::RestoreDeviceObjects — [L848–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L848-L860)

`HRESULT CGameClientWnd::RestoreDeviceObjects()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L850) **init_declarator** `hr=S_OK`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWndD3d.cpp#L851) **call_expression** `DxResponseMan::GetInstance()`
