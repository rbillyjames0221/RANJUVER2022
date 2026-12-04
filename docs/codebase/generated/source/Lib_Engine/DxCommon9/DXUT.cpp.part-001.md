# RanSource/Lib_Engine/DxCommon9/DXUT.cpp — part 1

[Back to file index](DXUT.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L18) `multimon.h` — basename-candidate: [RanSource/Tik/DXInclude/multimon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/multimon.h)


## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L7-L8) **preproc_def** `#define DXUT_MIN_WINDOW_SIZE_X 200`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L8-L9) **preproc_def** `#define DXUT_MIN_WINDOW_SIZE_Y 200`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L17-L18) **preproc_def** `#define COMPILE_MULTIMON_STUBS`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L24) **declaration** `CRITICAL_SECTION g_cs;`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L25) **declaration** `bool g_bThreadSafe = true;`
- [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L31-L36) **class_specifier** `DXUTLock`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L43-L44) **preproc_function_def** `#define SET_ACCESSOR( x, y ) inline void Set##y( x t ) { DXUTLock l; m_state.m_##y = t; };`
- [L44–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L44-L45) **preproc_function_def** `#define GET_ACCESSOR( x, y ) inline x Get##y() { DXUTLock l; return m_state.m_##y; };`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L45-L46) **preproc_function_def** `#define GET_SET_ACCESSOR( x, y ) SET_ACCESSOR( x, y ) GET_ACCESSOR( x, y )`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L47-L48) **preproc_function_def** `#define SETP_ACCESSOR( x, y ) inline void Set##y( x* t ) { DXUTLock l; m_state.m_##y = *t; };`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L48-L49) **preproc_function_def** `#define GETP_ACCESSOR( x, y ) inline x* Get##y() { DXUTLock l; return &m_state.m_##y; };`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L49-L50) **preproc_function_def** `#define GETP_SETP_ACCESSOR( x, y ) SETP_ACCESSOR( x, y ) GETP_ACCESSOR( x, y )`
- [L55–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L55-L62) **struct_specifier** `DXUT_TIMER`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L57) **field_declaration** `LPDXUTCALLBACKTIMER pCallbackTimer;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L58) **field_declaration** `void* pCallbackUserContext;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L59) **field_declaration** `float fTimeoutInSecs;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L60) **field_declaration** `float fCountdown;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L61) **field_declaration** `bool bEnabled;`
- [L68–349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L68-L349) **class_specifier** `DXUTState`
- [L71–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L71-L197) **struct_specifier** `STATE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L73) **field_declaration** `IDirect3D9* m_D3D;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L75) **field_declaration** `IDirect3DDevice9* m_D3DDevice;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L76) **field_declaration** `CD3DEnumeration* m_D3DEnumeration;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L78) **field_declaration** `DXUTDeviceSettings* m_CurrentDeviceSettings;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L79) **field_declaration** `D3DSURFACE_DESC m_BackBufferSurfaceDesc;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L80) **field_declaration** `D3DCAPSQ m_Caps;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L82) **field_declaration** `HWND m_HWNDFocus;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L83) **field_declaration** `HWND m_HWNDDeviceFullScreen;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L84) **field_declaration** `HWND m_HWNDDeviceWindowed;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L85) **field_declaration** `HMONITOR m_AdapterMonitor;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L86) **field_declaration** `HMENU m_Menu;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L88) **field_declaration** `UINT m_FullScreenBackBufferWidthAtModeChange;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L89) **field_declaration** `UINT m_FullScreenBackBufferHeightAtModeChange;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L90) **field_declaration** `UINT m_WindowBackBufferWidthAtModeChange;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L91) **field_declaration** `UINT m_WindowBackBufferHeightAtModeChange;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L92) **field_declaration** `DWORD m_WindowedStyleAtModeChange;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L93) **field_declaration** `WINDOWPLACEMENT m_WindowedPlacement;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L94) **field_declaration** `bool m_Minimized;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L95) **field_declaration** `bool m_Maximized;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L96) **field_declaration** `bool m_MinimizedWhileFullscreen;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L97) **field_declaration** `bool m_IgnoreSizeChange;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L99) **field_declaration** `double m_Time;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L100) **field_declaration** `float m_ElapsedTime;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L102) **field_declaration** `HINSTANCE m_HInstance;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L103) **field_declaration** `double m_LastStatsUpdateTime;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L104) **field_declaration** `DWORD m_LastStatsUpdateFrames;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L105) **field_declaration** `float m_FPS;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L106) **field_declaration** `int m_CurrentFrameNumber;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L107) **field_declaration** `HHOOK m_KeyboardHook;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L108) **field_declaration** `bool m_AllowShortcutKeysWhenFullscreen;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L109) **field_declaration** `bool m_AllowShortcutKeysWhenWindowed;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L110) **field_declaration** `bool m_AllowShortcutKeys;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L111) **field_declaration** `STICKYKEYS m_StartupStickyKeys;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L112) **field_declaration** `TOGGLEKEYS m_StartupToggleKeys;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L113) **field_declaration** `FILTERKEYS m_StartupFilterKeys;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L115) **field_declaration** `bool m_HandleDefaultHotkeys;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L116) **field_declaration** `bool m_ShowMsgBoxOnError;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L117) **field_declaration** `bool m_ClipCursorWhenFullScreen;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L118) **field_declaration** `bool m_ShowCursorWhenFullScreen;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L119) **field_declaration** `bool m_ConstantFrameTime;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L120) **field_declaration** `float m_TimePerFrame;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L121) **field_declaration** `bool m_WireframeMode;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L122) **field_declaration** `bool m_AutoChangeAdapter;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L123) **field_declaration** `bool m_WindowCreatedWithDefaultPositions;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L124) **field_declaration** `int m_ExitCode;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L126) **field_declaration** `bool m_DXUTInited;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L127) **field_declaration** `bool m_WindowCreated;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L128) **field_declaration** `bool m_DeviceCreated;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L130) **field_declaration** `bool m_DXUTInitCalled;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L131) **field_declaration** `bool m_WindowCreateCalled;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L132) **field_declaration** `bool m_DeviceCreateCalled;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L134) **field_declaration** `bool m_DeviceObjectsCreated;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L135) **field_declaration** `bool m_DeviceObjectsReset;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L136) **field_declaration** `bool m_InsideDeviceCallback;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L137) **field_declaration** `bool m_InsideMainloop;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L138) **field_declaration** `bool m_Active;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L139) **field_declaration** `bool m_TimePaused;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L140) **field_declaration** `bool m_RenderingPaused;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L141) **field_declaration** `int m_PauseRenderingCount;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L142) **field_declaration** `int m_PauseTimeCount;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L143) **field_declaration** `bool m_DeviceLost;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L144) **field_declaration** `bool m_NotifyOnMouseMove;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L145) **field_declaration** `bool m_Automation;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L146) **field_declaration** `bool m_InSizeMove;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L148) **field_declaration** `int m_OverrideAdapterOrdinal;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L149) **field_declaration** `bool m_OverrideWindowed;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L150) **field_declaration** `bool m_OverrideFullScreen;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L151) **field_declaration** `int m_OverrideStartX;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L152) **field_declaration** `int m_OverrideStartY;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L153) **field_declaration** `int m_OverrideWidth;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L154) **field_declaration** `int m_OverrideHeight;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L155) **field_declaration** `bool m_OverrideForceHAL;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L156) **field_declaration** `bool m_OverrideForceREF;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L157) **field_declaration** `bool m_OverrideForcePureHWVP;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L158) **field_declaration** `bool m_OverrideForceHWVP;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L159) **field_declaration** `bool m_OverrideForceSWVP;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L160) **field_declaration** `bool m_OverrideConstantFrameTime;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L161) **field_declaration** `float m_OverrideConstantTimePerFrame;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L162) **field_declaration** `int m_OverrideQuitAfterFrame;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L164) **field_declaration** `LPDXUTCALLBACKISDEVICEACCEPTABLE m_IsDeviceAcceptableFunc;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L165) **field_declaration** `LPDXUTCALLBACKMODIFYDEVICESETTINGS m_ModifyDeviceSettingsFunc;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L166) **field_declaration** `LPDXUTCALLBACKDEVICECREATED m_DeviceCreatedFunc;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L167) **field_declaration** `LPDXUTCALLBACKDEVICERESET m_DeviceResetFunc;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L168) **field_declaration** `LPDXUTCALLBACKDEVICELOST m_DeviceLostFunc;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L169) **field_declaration** `LPDXUTCALLBACKDEVICEDESTROYED m_DeviceDestroyedFunc;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L170) **field_declaration** `LPDXUTCALLBACKFRAMEMOVE m_FrameMoveFunc;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L171) **field_declaration** `LPDXUTCALLBACKFRAMERENDER m_FrameRenderFunc;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L172) **field_declaration** `LPDXUTCALLBACKKEYBOARD m_KeyboardFunc;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L173) **field_declaration** `LPDXUTCALLBACKMOUSE m_MouseFunc;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L174) **field_declaration** `LPDXUTCALLBACKMSGPROC m_WindowMsgFunc;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L176) **field_declaration** `void* m_IsDeviceAcceptableFuncUserContext;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L177) **field_declaration** `void* m_ModifyDeviceSettingsFuncUserContext;`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L178) **field_declaration** `void* m_DeviceCreatedUserContext;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L179) **field_declaration** `void* m_DeviceCreatedFuncUserContext;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L180) **field_declaration** `void* m_DeviceResetFuncUserContext;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L181) **field_declaration** `void* m_DeviceLostFuncUserContext;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L182) **field_declaration** `void* m_DeviceDestroyedFuncUserContext;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L183) **field_declaration** `void* m_FrameMoveFuncUserContext;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L184) **field_declaration** `void* m_FrameRenderFuncUserContext;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L185) **field_declaration** `void* m_KeyboardFuncUserContext;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L186) **field_declaration** `void* m_MouseFuncUserContext;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L187) **field_declaration** `void* m_WindowMsgFuncUserContext;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L189) **field_declaration** `bool m_Keys[256];`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L190) **field_declaration** `bool m_MouseButtons[5];`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L192) **field_declaration** `CGrowableArray<DXUT_TIMER>* m_TimerList;`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L193) **field_declaration** `WCHAR m_StaticFrameStats[256];`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L194) **field_declaration** `WCHAR m_FrameStats[256];`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L195) **field_declaration** `WCHAR m_DeviceStats[256];`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L196) **field_declaration** `WCHAR m_WindowTitle[256];`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L199) **field_declaration** `STATE m_state;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L230) **declaration** `GET_SET_ACCESSOR( IDirect3D9*, D3D );`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L232) **declaration** `GET_SET_ACCESSOR( IDirect3DDevice9*, D3DDevice );`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L233) **declaration** `GET_SET_ACCESSOR( CD3DEnumeration*, D3DEnumeration );`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L234) **declaration** `GET_SET_ACCESSOR( DXUTDeviceSettings*, CurrentDeviceSettings );`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L235) **declaration** `GETP_SETP_ACCESSOR( D3DSURFACE_DESC, BackBufferSurfaceDesc );`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L236) **declaration** `GETP_SETP_ACCESSOR( D3DCAPSQ, Caps );`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L238) **declaration** `GET_SET_ACCESSOR( HWND, HWNDFocus );`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L239) **declaration** `GET_SET_ACCESSOR( HWND, HWNDDeviceFullScreen );`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L240) **declaration** `GET_SET_ACCESSOR( HWND, HWNDDeviceWindowed );`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L241) **declaration** `GET_SET_ACCESSOR( HMONITOR, AdapterMonitor );`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L242) **declaration** `GET_SET_ACCESSOR( HMENU, Menu );`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L244) **declaration** `GET_SET_ACCESSOR( UINT, FullScreenBackBufferWidthAtModeChange );`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L245) **declaration** `GET_SET_ACCESSOR( UINT, FullScreenBackBufferHeightAtModeChange );`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L246) **declaration** `GET_SET_ACCESSOR( UINT, WindowBackBufferWidthAtModeChange );`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L247) **declaration** `GET_SET_ACCESSOR( UINT, WindowBackBufferHeightAtModeChange );`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L248) **declaration** `GETP_SETP_ACCESSOR( WINDOWPLACEMENT, WindowedPlacement );`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L249) **declaration** `GET_SET_ACCESSOR( DWORD, WindowedStyleAtModeChange );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L250) **declaration** `GET_SET_ACCESSOR( bool, Minimized );`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L251) **declaration** `GET_SET_ACCESSOR( bool, Maximized );`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L252) **declaration** `GET_SET_ACCESSOR( bool, MinimizedWhileFullscreen );`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L253) **declaration** `GET_SET_ACCESSOR( bool, IgnoreSizeChange );`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L255) **declaration** `GET_SET_ACCESSOR( double, Time );`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L256) **declaration** `GET_SET_ACCESSOR( float, ElapsedTime );`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L258) **declaration** `GET_SET_ACCESSOR( HINSTANCE, HInstance );`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L259) **declaration** `GET_SET_ACCESSOR( double, LastStatsUpdateTime );`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L260) **declaration** `GET_SET_ACCESSOR( DWORD, LastStatsUpdateFrames );`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L261) **declaration** `GET_SET_ACCESSOR( float, FPS );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L262) **declaration** `GET_SET_ACCESSOR( int, CurrentFrameNumber );`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L263) **declaration** `GET_SET_ACCESSOR( HHOOK, KeyboardHook );`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L264) **declaration** `GET_SET_ACCESSOR( bool, AllowShortcutKeysWhenFullscreen );`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L265) **declaration** `GET_SET_ACCESSOR( bool, AllowShortcutKeysWhenWindowed );`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L266) **declaration** `GET_SET_ACCESSOR( bool, AllowShortcutKeys );`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L267) **declaration** `GET_SET_ACCESSOR( STICKYKEYS, StartupStickyKeys );`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L268) **declaration** `GET_SET_ACCESSOR( TOGGLEKEYS, StartupToggleKeys );`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L269) **declaration** `GET_SET_ACCESSOR( FILTERKEYS, StartupFilterKeys );`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L271) **declaration** `GET_SET_ACCESSOR( bool, HandleDefaultHotkeys );`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L272) **declaration** `GET_SET_ACCESSOR( bool, ShowMsgBoxOnError );`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L273) **declaration** `GET_SET_ACCESSOR( bool, ClipCursorWhenFullScreen );`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L274) **declaration** `GET_SET_ACCESSOR( bool, ShowCursorWhenFullScreen );`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L275) **declaration** `GET_SET_ACCESSOR( bool, ConstantFrameTime );`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L276) **declaration** `GET_SET_ACCESSOR( float, TimePerFrame );`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L277) **declaration** `GET_SET_ACCESSOR( bool, WireframeMode );`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L278) **declaration** `GET_SET_ACCESSOR( bool, AutoChangeAdapter );`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L279) **declaration** `GET_SET_ACCESSOR( bool, WindowCreatedWithDefaultPositions );`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L280) **declaration** `GET_SET_ACCESSOR( int, ExitCode );`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L282) **declaration** `GET_SET_ACCESSOR( bool, DXUTInited );`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L283) **declaration** `GET_SET_ACCESSOR( bool, WindowCreated );`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L284) **declaration** `GET_SET_ACCESSOR( bool, DeviceCreated );`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L285) **declaration** `GET_SET_ACCESSOR( bool, DXUTInitCalled );`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L286) **declaration** `GET_SET_ACCESSOR( bool, WindowCreateCalled );`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L287) **declaration** `GET_SET_ACCESSOR( bool, DeviceCreateCalled );`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L288) **declaration** `GET_SET_ACCESSOR( bool, InsideDeviceCallback );`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L289) **declaration** `GET_SET_ACCESSOR( bool, InsideMainloop );`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L290) **declaration** `GET_SET_ACCESSOR( bool, DeviceObjectsCreated );`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L291) **declaration** `GET_SET_ACCESSOR( bool, DeviceObjectsReset );`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L292) **declaration** `GET_SET_ACCESSOR( bool, Active );`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L293) **declaration** `GET_SET_ACCESSOR( bool, RenderingPaused );`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L294) **declaration** `GET_SET_ACCESSOR( bool, TimePaused );`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L295) **declaration** `GET_SET_ACCESSOR( int, PauseRenderingCount );`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L296) **declaration** `GET_SET_ACCESSOR( int, PauseTimeCount );`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L297) **declaration** `GET_SET_ACCESSOR( bool, DeviceLost );`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L298) **declaration** `GET_SET_ACCESSOR( bool, NotifyOnMouseMove );`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L299) **declaration** `GET_SET_ACCESSOR( bool, Automation );`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L300) **declaration** `GET_SET_ACCESSOR( bool, InSizeMove );`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L302) **declaration** `GET_SET_ACCESSOR( int, OverrideAdapterOrdinal );`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L303) **declaration** `GET_SET_ACCESSOR( bool, OverrideWindowed );`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L304) **declaration** `GET_SET_ACCESSOR( bool, OverrideFullScreen );`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L305) **declaration** `GET_SET_ACCESSOR( int, OverrideStartX );`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L306) **declaration** `GET_SET_ACCESSOR( int, OverrideStartY );`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L307) **declaration** `GET_SET_ACCESSOR( int, OverrideWidth );`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L308) **declaration** `GET_SET_ACCESSOR( int, OverrideHeight );`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L309) **declaration** `GET_SET_ACCESSOR( bool, OverrideForceHAL );`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L310) **declaration** `GET_SET_ACCESSOR( bool, OverrideForceREF );`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L311) **declaration** `GET_SET_ACCESSOR( bool, OverrideForcePureHWVP );`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L312) **declaration** `GET_SET_ACCESSOR( bool, OverrideForceHWVP );`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L313) **declaration** `GET_SET_ACCESSOR( bool, OverrideForceSWVP );`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L314) **declaration** `GET_SET_ACCESSOR( bool, OverrideConstantFrameTime );`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L315) **declaration** `GET_SET_ACCESSOR( float, OverrideConstantTimePerFrame );`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L316) **declaration** `GET_SET_ACCESSOR( int, OverrideQuitAfterFrame );`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L318) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKISDEVICEACCEPTABLE, IsDeviceAcceptableFunc );`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L319) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKMODIFYDEVICESETTINGS, ModifyDeviceSettingsFunc );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L320) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKDEVICECREATED, DeviceCreatedFunc );`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L321) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKDEVICERESET, DeviceResetFunc );`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L322) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKDEVICELOST, DeviceLostFunc );`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L323) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKDEVICEDESTROYED, DeviceDestroyedFunc );`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L324) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKFRAMEMOVE, FrameMoveFunc );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L325) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKFRAMERENDER, FrameRenderFunc );`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L326) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKKEYBOARD, KeyboardFunc );`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L327) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKMOUSE, MouseFunc );`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L328) **declaration** `GET_SET_ACCESSOR( LPDXUTCALLBACKMSGPROC, WindowMsgFunc );`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L330) **declaration** `GET_SET_ACCESSOR( void*, IsDeviceAcceptableFuncUserContext );`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L331) **declaration** `GET_SET_ACCESSOR( void*, ModifyDeviceSettingsFuncUserContext );`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L332) **declaration** `GET_SET_ACCESSOR( void*, DeviceCreatedFuncUserContext );`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L333) **declaration** `GET_SET_ACCESSOR( void*, DeviceResetFuncUserContext );`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L334) **declaration** `GET_SET_ACCESSOR( void*, DeviceLostFuncUserContext );`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L335) **declaration** `GET_SET_ACCESSOR( void*, DeviceDestroyedFuncUserContext );`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L336) **declaration** `GET_SET_ACCESSOR( void*, FrameMoveFuncUserContext );`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L337) **declaration** `GET_SET_ACCESSOR( void*, FrameRenderFuncUserContext );`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L338) **declaration** `GET_SET_ACCESSOR( void*, KeyboardFuncUserContext );`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L339) **declaration** `GET_SET_ACCESSOR( void*, MouseFuncUserContext );`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L340) **declaration** `GET_SET_ACCESSOR( void*, WindowMsgFuncUserContext );`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L342) **declaration** `GET_SET_ACCESSOR( CGrowableArray<DXUT_TIMER>*, TimerList );`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L343) **declaration** `GET_ACCESSOR( bool*, Keys );`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L344) **declaration** `GET_ACCESSOR( bool*, MouseButtons );`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L345) **declaration** `GET_ACCESSOR( WCHAR*, StaticFrameStats );`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L346) **declaration** `GET_ACCESSOR( WCHAR*, FrameStats );`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L347) **declaration** `GET_ACCESSOR( WCHAR*, DeviceStats );`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L348) **declaration** `GET_ACCESSOR( WCHAR*, WindowTitle );`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L366) **type_definition** `typedef IDirect3D9* (WINAPI* LPDIRECT3DCREATE9)(UINT SDKVersion);`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L367) **type_definition** `typedef DECLSPEC_IMPORT UINT (WINAPI* LPTIMEBEGINPERIOD)( UINT uPeriod );`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L368) **declaration** `int DXUTMapButtonToArrayIndex( BYTE vButton );`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L369) **declaration** `void DXUTParseCommandLine();`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L370) **declaration** `CD3DEnumeration* DXUTPrepareEnumerationObject( bool bEnumerate = false );`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L371) **declaration** `void DXUTBuildOptimalDeviceSettings( DXUTDeviceSettings* pOptimalDeviceSettings, DXUTDeviceSettings* pDeviceSettingsIn, DXUTMatchOptions* pMatchOptions );`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L372) **declaration** `bool DXUTDoesDeviceComboMatchPreserveOptions( CD3DEnumDeviceSettingsCombo* pDeviceSettingsCombo, DXUTDeviceSettings* pDeviceSettingsIn, DXUTMatchOptions* pMatchOptions );`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L373) **declaration** `float DXUTRankDeviceCombo( CD3DEnumDeviceSettingsCombo* pDeviceSettingsCombo, DXUTDeviceSettings* pDeviceSettingsIn, D3DDISPLAYMODE* pAdapterDesktopDisplayMode );`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L374) **declaration** `void DXUTBuildValidDeviceSettings( DXUTDeviceSettings* pDeviceSettings, CD3DEnumDeviceSettingsCombo* pBestDeviceSettingsCombo, DXUTDeviceSettings* pDeviceSettingsIn, DXUTMatchOptions* pMatchOptions );`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L375) **declaration** `HRESULT DXUTFindValidResolution( CD3DEnumDeviceSettingsCombo* pBestDeviceSettingsCombo, D3DDISPLAYMODE displayModeIn, D3DDISPLAYMODE* pBestDisplayMode );`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L376) **declaration** `HRESULT DXUTFindAdapterFormat( UINT AdapterOrdinal, D3DDEVTYPE DeviceType, D3DFORMAT BackBufferFormat, BOOL Windowed, D3DFORMAT* pAdapterFormat );`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L377) **declaration** `HRESULT DXUTChangeDevice( DXUTDeviceSettings* pNewDeviceSettings, IDirect3DDevice9* pd3dDeviceFromApp, bool bForceRecreate, bool bClipWindowToSingleAdapter );`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L378) **declaration** `void DXUTUpdateDeviceSettingsWithOverrides( DXUTDeviceSettings* pNewDeviceSettings );`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L379) **declaration** `HRESULT DXUTCreate3DEnvironment( IDirect3DDevice9* pd3dDeviceFromApp );`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L380) **declaration** `HRESULT DXUTReset3DEnvironment();`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L381) **declaration** `void DXUTRender3DEnvironment();`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L382) **declaration** `void DXUTCleanup3DEnvironment( bool bReleaseSettings = true );`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L383) **declaration** `void DXUTUpdateFrameStats();`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L384) **declaration** `void DXUTUpdateDeviceStats( D3DDEVTYPE DeviceType, DWORD BehaviorFlags, D3DADAPTER_IDENTIFIER9* pAdapterIdentifier );`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L385) **declaration** `void DXUTUpdateStaticFrameStats();`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L386) **declaration** `void DXUTHandleTimers();`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L387) **declaration** `bool DXUTGetCmdParam( WCHAR*& strCmdLine, WCHAR* strFlag, int nFlagLen );`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L388) **declaration** `void DXUTDisplayErrorMessage( HRESULT hr );`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L389) **declaration** `LRESULT CALLBACK DXUTStaticWndProc( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L390) **declaration** `void DXUTCheckForWindowSizeChange();`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L391) **declaration** `void DXUTCheckForWindowChangingMonitors();`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L392) **declaration** `UINT DXUTColorChannelBits( D3DFORMAT fmt );`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L393) **declaration** `UINT DXUTStencilBits( D3DFORMAT fmt );`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L394) **declaration** `UINT DXUTDepthBits( D3DFORMAT fmt );`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L395) **declaration** `HRESULT DXUTGetAdapterOrdinalFromMonitor( HMONITOR hMonitor, UINT* pAdapterOrdinal );`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L396) **declaration** `void DXUTAllowShortcutKeys( bool bAllowKeys );`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L397) **declaration** `void DXUTUpdateBackBufferDesc();`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L398) **declaration** `void DXUTInitHWCursor();`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L399) **declaration** `HRESULT DXUTSetDeviceCursor( IDirect3DDevice9* pd3dDevice, HCURSOR hCursor, bool bAddWatermark );`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L400) **declaration** `void DXUTGetDesktopResolution( UINT AdapterOrdinal, DWORD* pdwWidth, DWORD* pdwHeight );`
- [L4726–4727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4726-L4727) **preproc_def** `#define SM_REMOTESESSION 0x1000`


## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L7) `#define DXUT_MIN_WINDOW_SIZE_X 200`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L8) `#define DXUT_MIN_WINDOW_SIZE_Y 200`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L9) `#undef min`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L10) `#undef max`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L17) `#define COMPILE_MULTIMON_STUBS`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L43) `#define SET_ACCESSOR( x, y ) inline void Set##y( x t ) { DXUTLock l; m_state.m_##y = t; };`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L44) `#define GET_ACCESSOR( x, y ) inline x Get##y() { DXUTLock l; return m_state.m_##y; };`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L45) `#define GET_SET_ACCESSOR( x, y ) SET_ACCESSOR( x, y ) GET_ACCESSOR( x, y )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L47) `#define SETP_ACCESSOR( x, y ) inline void Set##y( x* t ) { DXUTLock l; m_state.m_##y = *t; };`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L48) `#define GETP_ACCESSOR( x, y ) inline x* Get##y() { DXUTLock l; return &m_state.m_##y; };`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L49) `#define GETP_SETP_ACCESSOR( x, y ) SETP_ACCESSOR( x, y ) GETP_ACCESSOR( x, y )`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L902) `#ifdef _WIN64`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L904) `#else`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L906) `#endif`
- [L3748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3748) `#if defined(DEBUG) \| defined(_DEBUG)`
- [L3755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3755) `#endif`
- [L4250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4250) `#ifndef PBT_APMQUERYSUSPEND`
- [L4251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4251) `#define PBT_APMQUERYSUSPEND 0x0000`
- [L4252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4252) `#endif`
- [L4260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4260) `#ifndef PBT_APMRESUMESUSPEND`
- [L4261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4261) `#define PBT_APMRESUMESUSPEND 0x0007`
- [L4262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4262) `#endif`
- [L4725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4725) `#ifndef SM_REMOTESESSION`
- [L4726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4726) `#define SM_REMOTESESSION 0x1000`
- [L4727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4727) `#endif`


## Function list
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L34) `inline DXUTLock()` → [`DXUTLock`](../../../symbols/31.md#sym-31d029a22ccf84b556dd4f5eb7b2105b486f47df)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L35) `inline ~DXUTLock()` → [`~DXUTLock`](../../../symbols/49.md#sym-4912f90168c107c9b29836f581a38dd0c7bf18a4)
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L202) `DXUTState()` → [`DXUTState`](../../../symbols/fa.md#sym-fa76577e3cdb914f3909c91a2ae7fa075f076122)
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L203) `~DXUTState()` → [`~DXUTState`](../../../symbols/f5.md#sym-f51470c28d6b170f5c631982a8f073f5e41e780d)
- [L205–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L205-L221) `void Create()` → [`Create`](../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L223–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L223-L227) `void Destroy()` → [`Destroy`](../../../symbols/57.md#sym-577ef7dc1516f4b3c43ddbe63327a8a039a0edec)
- [L355–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L355-L360) `DXUTState& GetDXUTState()` → [`GetDXUTState`](../../../symbols/eb.md#sym-eb75fa4fd32f21864426a0e12f0be4b2ec294264)
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L406) `void DXUTSetCallbackDeviceCreated( LPDXUTCALLBACKDEVICECREATED pCallbackDeviceCreated, void* pUserContext )` → [`DXUTSetCallbackDeviceCreated`](../../../symbols/56.md#sym-56100cd8f14eb0c9b992e3e91a0db39dd548537b)
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L407) `void DXUTSetCallbackDeviceReset( LPDXUTCALLBACKDEVICERESET pCallbackDeviceReset, void* pUserContext )` → [`DXUTSetCallbackDeviceReset`](../../../symbols/0e.md#sym-0eadd68611d778de217d20b327d492b8e59b8dc2)
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L408) `void DXUTSetCallbackDeviceLost( LPDXUTCALLBACKDEVICELOST pCallbackDeviceLost, void* pUserContext )` → [`DXUTSetCallbackDeviceLost`](../../../symbols/49.md#sym-4961ff58a4c383b124e7a17267753e23502d1fc9)
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L409) `void DXUTSetCallbackDeviceDestroyed( LPDXUTCALLBACKDEVICEDESTROYED pCallbackDeviceDestroyed, void* pUserContext )` → [`DXUTSetCallbackDeviceDestroyed`](../../../symbols/3c.md#sym-3c5a3946a2c77a21f913a70defe68a3df17c5588)
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L410) `void DXUTSetCallbackDeviceChanging( LPDXUTCALLBACKMODIFYDEVICESETTINGS pCallbackModifyDeviceSettings, void* pUserContext )` → [`DXUTSetCallbackDeviceChanging`](../../../symbols/e0.md#sym-e09d27ed1b48be1a406e586b388956e58b1523b6)
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L411) `void DXUTSetCallbackFrameMove( LPDXUTCALLBACKFRAMEMOVE pCallbackFrameMove, void* pUserContext )` → [`DXUTSetCallbackFrameMove`](../../../symbols/cc.md#sym-ccf38591b659d2ad58450fd9011e67bf20bc450c)
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L412) `void DXUTSetCallbackFrameRender( LPDXUTCALLBACKFRAMERENDER pCallbackFrameRender, void* pUserContext )` → [`DXUTSetCallbackFrameRender`](../../../symbols/39.md#sym-3987013753028a1cdce2d61968034f21bf6659eb)
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L413) `void DXUTSetCallbackKeyboard( LPDXUTCALLBACKKEYBOARD pCallbackKeyboard, void* pUserContext )` → [`DXUTSetCallbackKeyboard`](../../../symbols/db.md#sym-db4061954c2f5c68b77d3f9a55bcd806e3b75f7f)
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L414) `void DXUTSetCallbackMouse( LPDXUTCALLBACKMOUSE pCallbackMouse, bool bIncludeMouseMove, void* pUserContext )` → [`DXUTSetCallbackMouse`](../../../symbols/49.md#sym-49d4d7075ca8be3f9728add60ec36933eab1f58a)
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L415) `void DXUTSetCallbackMsgProc( LPDXUTCALLBACKMSGPROC pCallbackMsgProc, void* pUserContext )` → [`DXUTSetCallbackMsgProc`](../../../symbols/ec.md#sym-ec8835f780c46c50b6262c939e385e58a6975f89)
- [L448–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L448-L520) `HRESULT DXUTInit( bool bParseCommandLine, bool bHandleDefaultHotkeys, bool bShowMsgBoxOnError )` → [`DXUTInit`](../../../symbols/69.md#sym-69ac706653ee28708b1ef9eb9e0e2b8b2d3e1d35)
- [L526–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L526-L731) `void DXUTParseCommandLine()` → [`DXUTParseCommandLine`](../../../symbols/40.md#sym-403c59499a899badd65c8744d6c9cde98370d595)
- [L739–762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L739-L762) `bool DXUTGetCmdParam( WCHAR*& strCmdLine, WCHAR* strFlag, int nFlagLen )` → [`DXUTGetCmdParam`](../../../symbols/e6.md#sym-e6f1aec8e77a12566dad8f84ff742fd1f2e63133)
- [L771–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L771-L874) `HRESULT DXUTCreateWindow( const WCHAR* strWindowTitle, HINSTANCE hInstance, HICON hIcon, HMENU hMenu, int x, int y )` → [`DXUTCreateWindow`](../../../symbols/b7.md#sym-b7b0bbb00b0ecbefb1a486344a24bbdaf487a371)
- [L882–940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L882-L940) `HRESULT DXUTSetWindow( HWND hWndFocus, HWND hWndDeviceFullScreen, HWND hWndDeviceWindowed, bool bHandleMessages )` → [`DXUTSetWindow`](../../../symbols/10.md#sym-102dbb90196a481bd0965437d23d05eb94fe7565)
- [L948–1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L948-L1070) `HRESULT DXUTCreateDevice( UINT AdapterOrdinal, bool bWindowed, int nSuggestedWidth, int nSuggestedHeight, LPDXUTCALLBACKISDEVICEACCEPTABLE pCallbackIsDeviceAcceptable, LPDXUTCALLBACKMODIFYDEVICESETTINGS pCallbackModifyDeviceSettings, void* pUserContext )` → [`DXUTCreateDevice`](../../../symbols/fb.md#sym-fbd132112e5dee08d9ac69122bf1141654d80bc4)
- [L1079–1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1079-L1146) `HRESULT DXUTSetDevice( IDirect3DDevice9* pd3dDevice )` → [`DXUTSetDevice`](../../../symbols/36.md#sym-3623a429f5a3c48043835d980d127d060360458a)
- [L1155–1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1155-L1212) `HRESULT DXUTCreateDeviceFromSettings( DXUTDeviceSettings* pDeviceSettings, bool bPreserveInput, bool bClipWindowToSingleAdapter )` → [`DXUTCreateDeviceFromSettings`](../../../symbols/97.md#sym-97098929014b7186b3b7a6250831e9a45ae5d31a)
- [L1218–1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1218-L1296) `HRESULT DXUTToggleFullScreen()` → [`DXUTToggleFullScreen`](../../../symbols/aa.md#sym-aae9e1bbb5e2829697e9b2aa055fc7f0ab5721df)
- [L1302–1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1302-L1357) `HRESULT DXUTToggleREF()` → [`DXUTToggleREF`](../../../symbols/d1.md#sym-d1d7488c9a547286dd679e1c675102ee568662ce)
- [L1364–1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1364-L1393) `CD3DEnumeration* DXUTPrepareEnumerationObject( bool bEnumerate )` → [`DXUTPrepareEnumerationObject`](../../../symbols/6b.md#sym-6b8543fede8dfce381899e49f71d98c3f6da43d7)
- [L1415–1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1415-L1503) `HRESULT DXUTFindValidDeviceSettings( DXUTDeviceSettings* pOut, DXUTDeviceSettings* pIn, DXUTMatchOptions* pMatchOptions )` → [`DXUTFindValidDeviceSettings`](../../../symbols/f1.md#sym-f13aa1155c71fdd454e25faf573587dd251e6603)
- [L1512–1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1512-L1688) `void DXUTBuildOptimalDeviceSettings( DXUTDeviceSettings* pOptimalDeviceSettings, DXUTDeviceSettings* pDeviceSettingsIn, DXUTMatchOptions* pMatchOptions )` → [`DXUTBuildOptimalDeviceSettings`](../../../symbols/56.md#sym-562c0338d5000274646a6014a381a5e5e0b01afc)
- [L1695–1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1695-L1889) `bool DXUTDoesDeviceComboMatchPreserveOptions( CD3DEnumDeviceSettingsCombo* pDeviceSettingsCombo, DXUTDeviceSettings* pDeviceSettingsIn, DXUTMatchOptions* pMatchOptions )` → [`DXUTDoesDeviceComboMatchPreserveOptions`](../../../symbols/6d.md#sym-6d7fc8a57a006cbfc6d797205010ea8c8132e34b)
- [L1896–2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L1896-L2077) `float DXUTRankDeviceCombo( CD3DEnumDeviceSettingsCombo* pDeviceSettingsCombo, DXUTDeviceSettings* pOptimalDeviceSettings, D3DDISPLAYMODE* pAdapterDesktopDisplayMode )` → [`DXUTRankDeviceCombo`](../../../symbols/7e.md#sym-7eed1769ba08d8da4a96848804c5e3be3c2da2de)
- [L2084–2533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2084-L2533) `void DXUTBuildValidDeviceSettings( DXUTDeviceSettings* pValidDeviceSettings, CD3DEnumDeviceSettingsCombo* pBestDeviceSettingsCombo, DXUTDeviceSettings* pDeviceSettingsIn, DXUTMatchOptions* pMatchOptions )` → [`DXUTBuildValidDeviceSettings`](../../../symbols/03.md#sym-0322c6a3e83d415aea75cf596bab4d2cc64fb39a)
- [L2539–2589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2539-L2589) `HRESULT DXUTFindValidResolution( CD3DEnumDeviceSettingsCombo* pBestDeviceSettingsCombo, D3DDISPLAYMODE displayModeIn, D3DDISPLAYMODE* pBestDisplayMode )` → [`DXUTFindValidResolution`](../../../symbols/8b.md#sym-8bf5cba971b388989a41c9077e8abf1c9017fab3)
- [L2596–2618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2596-L2618) `HRESULT DXUTFindAdapterFormat( UINT AdapterOrdinal, D3DDEVTYPE DeviceType, D3DFORMAT BackBufferFormat, BOOL Windowed, D3DFORMAT* pAdapterFormat )` → [`DXUTFindAdapterFormat`](../../../symbols/b0.md#sym-b0e2c734313c69072f56848a7f2d387fe42b1a4a)
- [L2627–3083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L2627-L3083) `HRESULT DXUTChangeDevice( DXUTDeviceSettings* pNewDeviceSettings, IDirect3DDevice9* pd3dDeviceFromApp, bool bForceRecreate, bool bClipWindowToSingleAdapter )` → [`DXUTChangeDevice`](../../../symbols/41.md#sym-4150a35b4fb91d1f8ce2d1caac748f2fdc36999e)
- [L3089–3111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3089-L3111) `LRESULT CALLBACK LowLevelKeyboardProc( int nCode, WPARAM wParam, LPARAM lParam )` → [`LowLevelKeyboardProc`](../../../symbols/6c.md#sym-6c2dfd78bced925e778d32ad182ae690a03732d0)
- [L3119–3132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3119-L3132) `void DXUTSetShortcutKeySettings( bool bAllowWhenFullscreen, bool bAllowWhenWindowed )` → [`DXUTSetShortcutKeySettings`](../../../symbols/3d.md#sym-3d3ab7d0d0ca36166abcb0254e5724aa6086e438)
- [L3139–3210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3139-L3210) `void DXUTAllowShortcutKeys( bool bAllowKeys )` → [`DXUTAllowShortcutKeys`](../../../symbols/0e.md#sym-0ecae6cbbe200543a5d1763a1f2f194c7d9062be)
- [L3216–3254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3216-L3254) `void DXUTUpdateDeviceSettingsWithOverrides( DXUTDeviceSettings* pDeviceSettings )` → [`DXUTUpdateDeviceSettingsWithOverrides`](../../../symbols/01.md#sym-014a2e23b4aa2ff932d9b2cf3fc629b00cca2cb4)
- [L3260–3349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3260-L3349) `HRESULT DXUTCreate3DEnvironment( IDirect3DDevice9* pd3dDeviceFromApp )` → [`DXUTCreate3DEnvironment`](../../../symbols/95.md#sym-95c29193284c6c462b764c1c0ac8aa03d8a1606a)
- [L3360–3428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3360-L3428) `HRESULT DXUTReset3DEnvironment()` → [`DXUTReset3DEnvironment`](../../../symbols/7c.md#sym-7ca0c16b1e6c20bac08691bc8f8566a342688a20)
- [L3434–3461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3434-L3461) `void DXUTPause( bool bPauseTime, bool bPauseRendering )` → [`DXUTPause`](../../../symbols/b7.md#sym-b779a70a908d761754807d9bbe56dcd2cc107790)
- [L3467–3490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3467-L3490) `void DXUTCheckForWindowSizeChange()` → [`DXUTCheckForWindowSizeChange`](../../../symbols/99.md#sym-99ffdaa5c57844a44f0bca15dfaa23ed57b7c2b1)
- [L3497–3578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3497-L3578) `HRESULT DXUTMainLoop( HACCEL hAccel )` → [`DXUTMainLoop`](../../../symbols/03.md#sym-0372cf12c9ecb0f7c3d5ccd4a5f7329eaf1039af)
- [L3588–3799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3588-L3799) `void DXUTRender3DEnvironment()` → [`DXUTRender3DEnvironment`](../../../symbols/88.md#sym-889332e726f816dea1aeb23d7ccc057cbb3b9cc2)
- [L3805–3866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3805-L3866) `void DXUTUpdateDeviceStats( D3DDEVTYPE DeviceType, DWORD BehaviorFlags, D3DADAPTER_IDENTIFIER9* pAdapterIdentifier )` → [`DXUTUpdateDeviceStats`](../../../symbols/a3.md#sym-a3a2d1d631e5d2cb7d7d65ada0d5b9e22a04a8b4)
- [L3872–3894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3872-L3894) `void DXUTUpdateFrameStats()` → [`DXUTUpdateFrameStats`](../../../symbols/45.md#sym-45dcd5bb8e56e8db69a9c64f074772d02a614ad6)
- [L3900–3950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3900-L3950) `void DXUTUpdateStaticFrameStats()` → [`DXUTUpdateStaticFrameStats`](../../../symbols/6c.md#sym-6c29b418ae3165a683432272cc04b958af70e829)
- [L3956–4389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L3956-L4389) `LRESULT CALLBACK DXUTStaticWndProc( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam )` → [`DXUTStaticWndProc`](../../../symbols/e1.md#sym-e162e9506e7490b01752c60a77ebfb03fd3227a5)
- [L4395–4399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4395-L4399) `void DXUTResetFrameworkState()` → [`DXUTResetFrameworkState`](../../../symbols/d0.md#sym-d0fd921d293eb4fa48ce0dc95eccf3de9fb35258)
- [L4405–4430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4405-L4430) `void DXUTShutdown( int nExitCode )` → [`DXUTShutdown`](../../../symbols/24.md#sym-24bad8fcbbce82faa8d4126954f82e2985f0ac56)
- [L4439–4499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4439-L4499) `void DXUTCleanup3DEnvironment( bool bReleaseSettings )` → [`DXUTCleanup3DEnvironment`](../../../symbols/2e.md#sym-2e1f454768e7ac088e27f6f50ead10ec594ddf60)
- [L4505–4517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4505-L4517) `void DXUTUpdateBackBufferDesc()` → [`DXUTUpdateBackBufferDesc`](../../../symbols/da.md#sym-da4ada61bc15fb06536e4630344c0e4c69e21765)
- [L4523–4552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4523-L4552) `HRESULT DXUTSetTimer( LPDXUTCALLBACKTIMER pCallbackTimer, float fTimeoutInSecs, UINT* pnIDEvent, void* pCallbackUserContext )` → [`DXUTSetTimer`](../../../symbols/42.md#sym-426269da2b9ede32d7564081ebd0159deaf9839b)
- [L4558–4576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4558-L4576) `HRESULT DXUTKillTimer( UINT nIDEvent )` → [`DXUTKillTimer`](../../../symbols/30.md#sym-30fbc5f97014ed1a823eb820f230f6e991fd4248)
- [L4582–4607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4582-L4607) `void DXUTHandleTimers()` → [`DXUTHandleTimers`](../../../symbols/fb.md#sym-fb023fdbcd4abe5a31cce4c8bcc5f7163edd7bba)
- [L4613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4613) `IDirect3D9* DXUTGetD3DObject()` → [`DXUTGetD3DObject`](../../../symbols/bb.md#sym-bb20a3e0c4b0ad8fa5738a6a7912371fadce87b0)
- [L4614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4614) `IDirect3DDevice9* DXUTGetD3DDevice()` → [`DXUTGetD3DDevice`](../../../symbols/10.md#sym-107ec0fcc9f6e53ec11e6eb839770ea4e91e3357)
- [L4615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4615) `const D3DSURFACE_DESC* DXUTGetBackBufferSurfaceDesc()` → [`DXUTGetBackBufferSurfaceDesc`](../../../symbols/2c.md#sym-2cf7b96c1bc2c04010cfcdd46bce26e25c2523c0)
- [L4616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4616) `const D3DCAPSQ* DXUTGetDeviceCaps()` → [`DXUTGetDeviceCaps`](../../../symbols/a9.md#sym-a97875d3fbc6cc8e65f125dc5716fa346d04656d)
- [L4617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4617) `HINSTANCE DXUTGetHINSTANCE()` → [`DXUTGetHINSTANCE`](../../../symbols/af.md#sym-af089f38ced8280576429af8a02da95c5a66e197)
- [L4618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4618) `HWND DXUTGetHWND()` → [`DXUTGetHWND`](../../../symbols/16.md#sym-161d4be9c63a99d35a861bdb6b5cb359688e3abb)
- [L4619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4619) `HWND DXUTGetHWNDFocus()` → [`DXUTGetHWNDFocus`](../../../symbols/ad.md#sym-ad38a918c424566a446ad9516b6851fada68e9bb)
- [L4620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4620) `HWND DXUTGetHWNDDeviceFullScreen()` → [`DXUTGetHWNDDeviceFullScreen`](../../../symbols/97.md#sym-977a3bc037bfae85a41c2efbe52ae669643a95a4)
- [L4621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4621) `HWND DXUTGetHWNDDeviceWindowed()` → [`DXUTGetHWNDDeviceWindowed`](../../../symbols/fd.md#sym-fd942a3088bb8e15cee8d89a029613d14784f845)
- [L4622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4622) `RECT DXUTGetWindowClientRect()` → [`DXUTGetWindowClientRect`](../../../symbols/d0.md#sym-d09c25b6d1131c676cc0bc2b85855742de826ac6)
- [L4623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4623) `RECT DXUTGetWindowClientRectAtModeChange()` → [`DXUTGetWindowClientRectAtModeChange`](../../../symbols/69.md#sym-69abe9b7f6d550272f88264ae3c3664178181a93)
- [L4624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4624) `RECT DXUTGetFullsceenClientRectAtModeChange()` → [`DXUTGetFullsceenClientRectAtModeChange`](../../../symbols/5b.md#sym-5b28b89342cc961a3a8354c77b8447fab20e02f7)
- [L4625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4625) `double DXUTGetTime()` → [`DXUTGetTime`](../../../symbols/a6.md#sym-a6df817aecc1b468961f0a43d623dd5ac0dfd2c6)
- [L4626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4626) `float DXUTGetElapsedTime()` → [`DXUTGetElapsedTime`](../../../symbols/de.md#sym-dec3246f43b724970542d8b9504691c0a59abba4)
- [L4627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4627) `float DXUTGetFPS()` → [`DXUTGetFPS`](../../../symbols/9f.md#sym-9f0c414e5af0e148e1879cfebd4fe1388b24f349)
- [L4628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4628) `LPCWSTR DXUTGetWindowTitle()` → [`DXUTGetWindowTitle`](../../../symbols/62.md#sym-62414f4f534717b1d6b65dc6f19a53244b7b7ceb)
- [L4629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4629) `LPCWSTR DXUTGetFrameStats()` → [`DXUTGetFrameStats`](../../../symbols/69.md#sym-69fabd93c3324b83211ddf249a3658ab47fb33af)
- [L4630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4630) `LPCWSTR DXUTGetDeviceStats()` → [`DXUTGetDeviceStats`](../../../symbols/1e.md#sym-1e35ce98cd91415f9f4e7605c053ac079507feea)
- [L4631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4631) `bool DXUTIsRenderingPaused()` → [`DXUTIsRenderingPaused`](../../../symbols/bc.md#sym-bc6777c70c01ac6c29d013f696420d7e2db99799)
- [L4632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4632) `bool DXUTIsTimePaused()` → [`DXUTIsTimePaused`](../../../symbols/45.md#sym-45c6d7c67cadded2969dddf0e52e917fb5ea0ddf)
- [L4633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4633) `int DXUTGetExitCode()` → [`DXUTGetExitCode`](../../../symbols/e3.md#sym-e3589be79b6849e85747620d3e86c35e90260e66)
- [L4634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4634) `bool DXUTGetShowMsgBoxOnError()` → [`DXUTGetShowMsgBoxOnError`](../../../symbols/0a.md#sym-0acc7f2ff4e4bcb626c9f1f2f578d0da935adaf2)
- [L4635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4635) `bool DXUTGetAutomation()` → [`DXUTGetAutomation`](../../../symbols/2c.md#sym-2c089802e8f21672e41281b7107aec343365d4e0)
- [L4636–4645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4636-L4645) `bool DXUTIsKeyDown( BYTE vKey )` → [`DXUTIsKeyDown`](../../../symbols/12.md#sym-12b02726921e0848620511d06ee2097d3458c192)
- [L4646–4651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4646-L4651) `bool DXUTIsMouseButtonDown( BYTE vButton )` → [`DXUTIsMouseButtonDown`](../../../symbols/96.md#sym-965c1e7b46fd0bbd7cceb79cf1991934461805ee)
- [L4652–4655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4652-L4655) `void DXUTSetMultimonSettings( bool bAutoChangeAdapter )` → [`DXUTSetMultimonSettings`](../../../symbols/d7.md#sym-d7f7bbdbdb90729210ad30b55fd0063b795ef59f)
- [L4656–4660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4656-L4660) `void DXUTSetCursorSettings( bool bShowCursorWhenFullScreen, bool bClipCursorWhenFullScreen )` → [`DXUTSetCursorSettings`](../../../symbols/b6.md#sym-b6aa81109ab60300f131c4f7af9b19ed7a6debe9)
- [L4661–4670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4661-L4670) `void DXUTSetConstantFrameTime( bool bEnabled, float fTimePerFrame )` → [`DXUTSetConstantFrameTime`](../../../symbols/56.md#sym-56eecfe6e9cecaf69b6aa4eeaadab9a824b00a7e)
- [L4676–4683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4676-L4683) `bool DXUTIsWindowed()` → [`DXUTIsWindowed`](../../../symbols/a2.md#sym-a2e9ec71cf3ccc3676373ba9f0416acdf4dde3ca)
- [L4690–4703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4690-L4703) `D3DPRESENT_PARAMETERS DXUTGetPresentParameters()` → [`DXUTGetPresentParameters`](../../../symbols/c7.md#sym-c71c7720600ebecb59327a7620f2836783629115)
- [L4710–4723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4710-L4723) `DXUTDeviceSettings DXUTGetDeviceSettings()` → [`DXUTGetDeviceSettings`](../../../symbols/e9.md#sym-e939739b3a5968ab520d3fa89f74c89f9e3aa8dd)
- [L4733–4769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4733-L4769) `void DXUTDisplayErrorMessage( HRESULT hr )` → [`DXUTDisplayErrorMessage`](../../../symbols/22.md#sym-22123f412326ca80a047f3939ff16a7dceac7e36)
- [L4775–4783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4775-L4783) `HRESULT WINAPI DXUTTrace( const CHAR* strFile, DWORD dwLine, HRESULT hr, const WCHAR* strMsg, bool bPopMsgBox )` → [`DXUTTrace`](../../../symbols/5c.md#sym-5c438946f6cc35081d1a2ef6b463e5a44758a4d5)
- [L4790–4852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4790-L4852) `void DXUTCheckForWindowChangingMonitors()` → [`DXUTCheckForWindowChangingMonitors`](../../../symbols/ce.md#sym-ce096390e5d739ef8c7bd76d370b912cde53f3b9)
- [L4858–4878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4858-L4878) `HRESULT DXUTGetAdapterOrdinalFromMonitor( HMONITOR hMonitor, UINT* pAdapterOrdinal )` → [`DXUTGetAdapterOrdinalFromMonitor`](../../../symbols/e3.md#sym-e356a046acc99de5ac5ba3fc427d5fc933c63a8a)
- [L4884–4899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4884-L4899) `int DXUTMapButtonToArrayIndex( BYTE vButton )` → [`DXUTMapButtonToArrayIndex`](../../../symbols/04.md#sym-04f1579214a0ece00db1f94a1ffa271c773354f2)
- [L4905–4923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4905-L4923) `void DXUTInitHWCursor()` → [`DXUTInitHWCursor`](../../../symbols/b2.md#sym-b2d3cd6070a97ecdea03b07b55abb3ee5d0f1891)
- [L4928–5085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L4928-L5085) `HRESULT DXUTSetDeviceCursor( IDirect3DDevice9* pd3dDevice, HCURSOR hCursor, bool bAddWatermark )` → [`DXUTSetDeviceCursor`](../../../symbols/78.md#sym-7880e5e2a3d181d47bc030fe416dbf5a44f82725)
- [L5091–5104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L5091-L5104) `void DXUTGetDesktopResolution( UINT AdapterOrdinal, DWORD* pdwWidth, DWORD* pdwHeight )` → [`DXUTGetDesktopResolution`](../../../symbols/5f.md#sym-5ff0b05db6e4c51e05e6534a569ea7ab67de60db)


### DXUTLock — [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L34)

`inline DXUTLock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L34) **call_expression** `EnterCriticalSection( &g_cs )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L34) **if_statement** `if( g_bThreadSafe )`


### ~DXUTLock — [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L35)

`inline ~DXUTLock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L35) **call_expression** `LeaveCriticalSection( &g_cs )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L35) **if_statement** `if( g_bThreadSafe )`


### DXUTState — [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L202)

`DXUTState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L202) **call_expression** `Create()`


### ~DXUTState — [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L203)

`~DXUTState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L203) **call_expression** `Destroy()`


### Create — [L205–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L205-L221)

`void Create()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L209) **call_expression** `DXUTGetGlobalResourceCache()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L211) **call_expression** `SecureZeroMemory( &m_state, sizeof(STATE) )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L211) **sizeof_expression** `sizeof(STATE)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L212) **assignment_expression** `g_bThreadSafe = true`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L213) **call_expression** `InitializeCriticalSection( &g_cs )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L214) **assignment_expression** `m_state.m_OverrideStartX = -1`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L215) **assignment_expression** `m_state.m_OverrideStartY = -1`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L216) **assignment_expression** `m_state.m_OverrideAdapterOrdinal = -1`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L217) **assignment_expression** `m_state.m_AutoChangeAdapter = true`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L218) **assignment_expression** `m_state.m_ShowMsgBoxOnError = true`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L219) **assignment_expression** `m_state.m_AllowShortcutKeysWhenWindowed = true`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L220) **assignment_expression** `m_state.m_Active = true`


### Destroy — [L223–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L223-L227)

`void Destroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L225) **call_expression** `DXUTShutdown()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L226) **call_expression** `DeleteCriticalSection( &g_cs )`


### GetDXUTState — [L355–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L355-L360)

`DXUTState& GetDXUTState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L359) **return_statement** `return state;`


### DXUTSetCallbackDeviceCreated — [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L406)

`void DXUTSetCallbackDeviceCreated( LPDXUTCALLBACKDEVICECREATED pCallbackDeviceCreated, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L406) **call_expression** `GetDXUTState()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L406) **call_expression** `GetDXUTState().SetDeviceCreatedFunc( pCallbackDeviceCreated )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L406) **call_expression** `GetDXUTState().SetDeviceCreatedFuncUserContext( pUserContext )`


### DXUTSetCallbackDeviceReset — [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L407)

`void DXUTSetCallbackDeviceReset( LPDXUTCALLBACKDEVICERESET pCallbackDeviceReset, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L407) **call_expression** `GetDXUTState()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L407) **call_expression** `GetDXUTState().SetDeviceResetFunc( pCallbackDeviceReset )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L407) **call_expression** `GetDXUTState().SetDeviceResetFuncUserContext( pUserContext )`


### DXUTSetCallbackDeviceLost — [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L408)

`void DXUTSetCallbackDeviceLost( LPDXUTCALLBACKDEVICELOST pCallbackDeviceLost, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L408) **call_expression** `GetDXUTState()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L408) **call_expression** `GetDXUTState().SetDeviceLostFunc( pCallbackDeviceLost )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L408) **call_expression** `GetDXUTState().SetDeviceLostFuncUserContext( pUserContext )`


### DXUTSetCallbackDeviceDestroyed — [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L409)

`void DXUTSetCallbackDeviceDestroyed( LPDXUTCALLBACKDEVICEDESTROYED pCallbackDeviceDestroyed, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L409) **call_expression** `GetDXUTState()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L409) **call_expression** `GetDXUTState().SetDeviceDestroyedFunc( pCallbackDeviceDestroyed )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L409) **call_expression** `GetDXUTState().SetDeviceDestroyedFuncUserContext( pUserContext )`


### DXUTSetCallbackDeviceChanging — [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L410)

`void DXUTSetCallbackDeviceChanging( LPDXUTCALLBACKMODIFYDEVICESETTINGS pCallbackModifyDeviceSettings, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L410) **call_expression** `GetDXUTState()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L410) **call_expression** `GetDXUTState().SetModifyDeviceSettingsFunc( pCallbackModifyDeviceSettings )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L410) **call_expression** `GetDXUTState().SetModifyDeviceSettingsFuncUserContext( pUserContext )`


### DXUTSetCallbackFrameMove — [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L411)

`void DXUTSetCallbackFrameMove( LPDXUTCALLBACKFRAMEMOVE pCallbackFrameMove, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L411) **call_expression** `GetDXUTState()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L411) **call_expression** `GetDXUTState().SetFrameMoveFunc( pCallbackFrameMove )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L411) **call_expression** `GetDXUTState().SetFrameMoveFuncUserContext( pUserContext )`


### DXUTSetCallbackFrameRender — [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L412)

`void DXUTSetCallbackFrameRender( LPDXUTCALLBACKFRAMERENDER pCallbackFrameRender, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L412) **call_expression** `GetDXUTState()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L412) **call_expression** `GetDXUTState().SetFrameRenderFunc( pCallbackFrameRender )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L412) **call_expression** `GetDXUTState().SetFrameRenderFuncUserContext( pUserContext )`


### DXUTSetCallbackKeyboard — [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L413)

`void DXUTSetCallbackKeyboard( LPDXUTCALLBACKKEYBOARD pCallbackKeyboard, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L413) **call_expression** `GetDXUTState()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L413) **call_expression** `GetDXUTState().SetKeyboardFunc( pCallbackKeyboard )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L413) **call_expression** `GetDXUTState().SetKeyboardFuncUserContext( pUserContext )`


### DXUTSetCallbackMouse — [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L414)

`void DXUTSetCallbackMouse( LPDXUTCALLBACKMOUSE pCallbackMouse, bool bIncludeMouseMove, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L414) **call_expression** `GetDXUTState()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L414) **call_expression** `GetDXUTState().SetMouseFunc( pCallbackMouse )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L414) **call_expression** `GetDXUTState().SetMouseFuncUserContext( pUserContext )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L414) **call_expression** `GetDXUTState().SetNotifyOnMouseMove( bIncludeMouseMove )`


### DXUTSetCallbackMsgProc — [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L415)

`void DXUTSetCallbackMsgProc( LPDXUTCALLBACKMSGPROC pCallbackMsgProc, void* pUserContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L415) **call_expression** `GetDXUTState()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L415) **call_expression** `GetDXUTState().SetWindowMsgFunc( pCallbackMsgProc )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L415) **call_expression** `GetDXUTState().SetWindowMsgFuncUserContext( pUserContext )`


### DXUTInit — [L448–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L448-L520)

`HRESULT DXUTInit( bool bParseCommandLine, bool bHandleDefaultHotkeys, bool bShowMsgBoxOnError )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L450) **call_expression** `GetDXUTState()`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L450) **call_expression** `GetDXUTState().SetDXUTInitCalled( true )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L453) **call_expression** `InitCommonControls()`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L456) **init_declarator** `sk = {sizeof(STICKYKEYS), 0}`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L456) **sizeof_expression** `sizeof(STICKYKEYS)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L457) **call_expression** `SystemParametersInfo(SPI_GETSTICKYKEYS, sizeof(STICKYKEYS), &sk, 0)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L457) **sizeof_expression** `sizeof(STICKYKEYS)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L458) **call_expression** `GetDXUTState()`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L458) **call_expression** `GetDXUTState().SetStartupStickyKeys( sk )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L460) **init_declarator** `tk = {sizeof(TOGGLEKEYS), 0}`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L460) **sizeof_expression** `sizeof(TOGGLEKEYS)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L461) **call_expression** `SystemParametersInfo(SPI_GETTOGGLEKEYS, sizeof(TOGGLEKEYS), &tk, 0)`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L461) **sizeof_expression** `sizeof(TOGGLEKEYS)`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L462) **call_expression** `GetDXUTState()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L462) **call_expression** `GetDXUTState().SetStartupToggleKeys( tk )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L464) **init_declarator** `fk = {sizeof(FILTERKEYS), 0}`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L464) **sizeof_expression** `sizeof(FILTERKEYS)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L465) **call_expression** `SystemParametersInfo(SPI_GETFILTERKEYS, sizeof(FILTERKEYS), &fk, 0)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L465) **sizeof_expression** `sizeof(FILTERKEYS)`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L466) **call_expression** `GetDXUTState()`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L466) **call_expression** `GetDXUTState().SetStartupFilterKeys( fk )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L469) **binary_expression** `MAX_PATH+1`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L470) **binary_expression** `MAX_PATH+1`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L470) **call_expression** `GetSystemDirectoryW( wszPath, MAX_PATH+1 )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L470) **if_statement** `if( GetSystemDirectoryW( wszPath, MAX_PATH+1 ) )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L472) **call_expression** `StringCchCatW( wszPath, MAX_PATH, L"<string>" )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L473) **call_expression** `LoadLibraryW( wszPath )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L473) **init_declarator** `hInstWinMM = LoadLibraryW( wszPath )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L474) **if_statement** `if( hInstWinMM )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L476) **call_expression** `GetProcAddress( hInstWinMM, "<string>" )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L476) **cast_expression** `(LPTIMEBEGINPERIOD)GetProcAddress( hInstWinMM, "<string>" )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L476) **init_declarator** `pTimeBeginPeriod = (LPTIMEBEGINPERIOD)GetProcAddress( hInstWinMM, "<string>" )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L477) **binary_expression** `NULL != pTimeBeginPeriod`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L477) **if_statement** `if( NULL != pTimeBeginPeriod )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L478) **call_expression** `pTimeBeginPeriod(1)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L480) **call_expression** `FreeLibrary(hInstWinMM)`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L484) **call_expression** `GetDXUTState()`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L484) **call_expression** `GetDXUTState().SetShowMsgBoxOnError( bShowMsgBoxOnError )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L485) **call_expression** `GetDXUTState()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L485) **call_expression** `GetDXUTState().SetHandleDefaultHotkeys( bHandleDefaultHotkeys )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L487) **if_statement** `if( bParseCommandLine )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L488) **call_expression** `DXUTParseCommandLine()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L491) **call_expression** `D3DXCheckVersion( D3D_SDK_VERSION, D3DX_SDK_VERSION )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L491) **if_statement** `if( !D3DXCheckVersion( D3D_SDK_VERSION, D3DX_SDK_VERSION ) )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L491) **unary_expression** `!D3DXCheckVersion( D3D_SDK_VERSION, D3DX_SDK_VERSION )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L493) **call_expression** `DXUTDisplayErrorMessage( DXUTERR_INCORRECTVERSION )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L494) **call_expression** `DXUT_ERR( L"<string>", DXUTERR_INCORRECTVERSION )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L494) **return_statement** `return DXUT_ERR( L"<string>", DXUTERR_INCORRECTVERSION );`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L498) **call_expression** `DXUTGetD3DObject()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L498) **init_declarator** `* pD3D = DXUTGetD3DObject()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L499) **binary_expression** `pD3D == NULL`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L499) **if_statement** `if( pD3D == NULL )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L503) **assignment_expression** `pD3D = DXUT_Dynamic_Direct3DCreate9( D3D_SDK_VERSION )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L503) **call_expression** `DXUT_Dynamic_Direct3DCreate9( D3D_SDK_VERSION )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L504) **call_expression** `GetDXUTState()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L504) **call_expression** `GetDXUTState().SetD3D( pD3D )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L507) **binary_expression** `pD3D == NULL`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L507) **if_statement** `if( pD3D == NULL )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L510) **call_expression** `DXUTDisplayErrorMessage( DXUTERR_NODIRECT3D )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L511) **call_expression** `DXUT_ERR( L"<string>", DXUTERR_NODIRECT3D )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L511) **return_statement** `return DXUT_ERR( L"<string>", DXUTERR_NODIRECT3D );`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L515) **call_expression** `DXUTGetGlobalTimer()`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L515) **call_expression** `DXUTGetGlobalTimer()->Reset()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L517) **call_expression** `GetDXUTState()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L517) **call_expression** `GetDXUTState().SetDXUTInited( true )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L519) **return_statement** `return S_OK;`


### DXUTParseCommandLine — [L526–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L526-L731)

`void DXUTParseCommandLine()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L528) **call_expression** `GetCommandLineW()`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L528) **init_declarator** `* strCmdLine = GetCommandLineW()`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L531) **binary_expression** `*strCmdLine == L"<string>"`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L531) **if_statement** `if (*strCmdLine == L"<string>") // Check for and handle quoted program name`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L533) **update_expression** `strCmdLine++`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L536) **binary_expression** `*strCmdLine != L"<string>"`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L536) **binary_expression** `*strCmdLine && (*strCmdLine != L"<string>")`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L536) **while_statement** `while (*strCmdLine && (*strCmdLine != L"<string>"))`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L537) **update_expression** `strCmdLine++`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L540) **binary_expression** `*strCmdLine == L"<string>"`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L540) **if_statement** `if (*strCmdLine == L"<string>")`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L541) **update_expression** `strCmdLine++`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L546) **binary_expression** `*strCmdLine > L"<string>"`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L546) **while_statement** `while (*strCmdLine > L"<string>")`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L547) **update_expression** `strCmdLine++`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L550) **for_statement** `for(;;)`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L553) **binary_expression** `*strCmdLine && (*strCmdLine <= L"<string>")`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L553) **binary_expression** `*strCmdLine <= L"<string>"`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L553) **while_statement** `while (*strCmdLine && (*strCmdLine <= L"<string>"))`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L554) **update_expression** `strCmdLine++`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L555) **binary_expression** `*strCmdLine == 0`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L555) **if_statement** `if( *strCmdLine == 0 )`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L556) **break_statement** `break;`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L559) **init_declarator** `nFlagLen = 0`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L562) **binary_expression** `*strCmdLine == L"<string>"`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L562) **if_statement** `if( *strCmdLine == L"<string>" \|\| *strCmdLine == L"<string>" )`
- [L562–563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L562-L563) **binary_expression** `*strCmdLine == L"<string>" \|\| *strCmdLine == L"<string>"`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L563) **binary_expression** `*strCmdLine == L"<string>"`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L564) **update_expression** `strCmdLine++`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L567) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L567) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L567) **call_expression** `wcslen(strFlag)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L567) **cast_expression** `(int) wcslen(strFlag)`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L568) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L568) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L568) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L570) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L570) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L572) **call_expression** `_wtoi(strFlag)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L572) **init_declarator** `nAdapter = _wtoi(strFlag)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L573) **call_expression** `GetDXUTState()`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L573) **call_expression** `GetDXUTState().SetOverrideAdapterOrdinal( nAdapter )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L575) **continue_statement** `continue;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L578) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L578) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L578) **call_expression** `wcslen(strFlag)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L578) **cast_expression** `(int) wcslen(strFlag)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L579) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L579) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L579) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L581) **call_expression** `GetDXUTState()`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L581) **call_expression** `GetDXUTState().SetOverrideWindowed( true )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L582) **assignment_expression** `strCmdLine += nFlagLen`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L583) **continue_statement** `continue;`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L586) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L586) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L586) **call_expression** `wcslen(strFlag)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L586) **cast_expression** `(int) wcslen(strFlag)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L587) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L587) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L587) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L589) **call_expression** `GetDXUTState()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L589) **call_expression** `GetDXUTState().SetOverrideFullScreen( true )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L590) **assignment_expression** `strCmdLine += nFlagLen`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L591) **continue_statement** `continue;`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L594) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L594) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L594) **call_expression** `wcslen(strFlag)`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L594) **cast_expression** `(int) wcslen(strFlag)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L595) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L595) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L595) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L597) **call_expression** `GetDXUTState()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L597) **call_expression** `GetDXUTState().SetOverrideForceHAL( true )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L598) **assignment_expression** `strCmdLine += nFlagLen`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L599) **continue_statement** `continue;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L602) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L602) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L602) **call_expression** `wcslen(strFlag)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L602) **cast_expression** `(int) wcslen(strFlag)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L603) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L603) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L603) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L605) **call_expression** `GetDXUTState()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L605) **call_expression** `GetDXUTState().SetOverrideForceREF( true )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L606) **assignment_expression** `strCmdLine += nFlagLen`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L607) **continue_statement** `continue;`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L610) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L610) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L610) **call_expression** `wcslen(strFlag)`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L610) **cast_expression** `(int) wcslen(strFlag)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L611) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L611) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L611) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L613) **call_expression** `GetDXUTState()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L613) **call_expression** `GetDXUTState().SetOverrideForcePureHWVP( true )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L614) **assignment_expression** `strCmdLine += nFlagLen`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L615) **continue_statement** `continue;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L618) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L618) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L618) **call_expression** `wcslen(strFlag)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L618) **cast_expression** `(int) wcslen(strFlag)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L619) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L619) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L619) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L621) **call_expression** `GetDXUTState()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L621) **call_expression** `GetDXUTState().SetOverrideForceHWVP( true )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L622) **assignment_expression** `strCmdLine += nFlagLen`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L623) **continue_statement** `continue;`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L626) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L626) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L626) **call_expression** `wcslen(strFlag)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L626) **cast_expression** `(int) wcslen(strFlag)`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L627) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L627) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L627) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L629) **call_expression** `GetDXUTState()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L629) **call_expression** `GetDXUTState().SetOverrideForceSWVP( true )`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L630) **assignment_expression** `strCmdLine += nFlagLen`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L631) **continue_statement** `continue;`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L634) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L634) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L634) **call_expression** `wcslen(strFlag)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L634) **cast_expression** `(int) wcslen(strFlag)`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L635) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L635) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L635) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L637) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L637) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L639) **call_expression** `_wtoi(strFlag)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L639) **init_declarator** `nWidth = _wtoi(strFlag)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L640) **call_expression** `GetDXUTState()`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L640) **call_expression** `GetDXUTState().SetOverrideWidth( nWidth )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L642) **continue_statement** `continue;`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L645) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L645) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L645) **call_expression** `wcslen(strFlag)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L645) **cast_expression** `(int) wcslen(strFlag)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L646) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L646) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L646) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L648) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L648) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L650) **call_expression** `_wtoi(strFlag)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L650) **init_declarator** `nHeight = _wtoi(strFlag)`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L651) **call_expression** `GetDXUTState()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L651) **call_expression** `GetDXUTState().SetOverrideHeight( nHeight )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L653) **continue_statement** `continue;`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L656) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L657) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L657) **call_expression** `wcslen(strFlag)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L657) **cast_expression** `(int) wcslen(strFlag)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L658) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L658) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L658) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L660) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L660) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L662) **call_expression** `_wtoi(strFlag)`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L662) **init_declarator** `nX = _wtoi(strFlag)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L663) **call_expression** `GetDXUTState()`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L663) **call_expression** `GetDXUTState().SetOverrideStartX( nX )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L665) **continue_statement** `continue;`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L668) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L669) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L669) **call_expression** `wcslen(strFlag)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L669) **cast_expression** `(int) wcslen(strFlag)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L670) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L670) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L670) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L672) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L672) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L674) **call_expression** `_wtoi(strFlag)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L674) **init_declarator** `nY = _wtoi(strFlag)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L675) **call_expression** `GetDXUTState()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L675) **call_expression** `GetDXUTState().SetOverrideStartY( nY )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L677) **continue_statement** `continue;`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L680) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L680) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L680) **call_expression** `wcslen(strFlag)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L680) **cast_expression** `(int) wcslen(strFlag)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L681) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L681) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L681) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L684) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L684) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L685) **assignment_expression** `fTimePerFrame = (float)wcstod( strFlag, NULL )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L685) **call_expression** `wcstod( strFlag, NULL )`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L685) **cast_expression** `(float)wcstod( strFlag, NULL )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L687) **assignment_expression** `fTimePerFrame = 0.0333f`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L688) **call_expression** `GetDXUTState()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L688) **call_expression** `GetDXUTState().SetOverrideConstantFrameTime( true )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L689) **call_expression** `GetDXUTState()`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L689) **call_expression** `GetDXUTState().SetOverrideConstantTimePerFrame( fTimePerFrame )`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L690) **call_expression** `DXUTSetConstantFrameTime( true, fTimePerFrame )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L691) **continue_statement** `continue;`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L694) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L694) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L694) **call_expression** `wcslen(strFlag)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L694) **cast_expression** `(int) wcslen(strFlag)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L695) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L695) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L695) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L697) **call_expression** `DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L697) **if_statement** `if( DXUTGetCmdParam( strCmdLine, strFlag, nFlagLen ) )`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L699) **call_expression** `_wtoi(strFlag)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L699) **init_declarator** `nFrame = _wtoi(strFlag)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L700) **call_expression** `GetDXUTState()`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L700) **call_expression** `GetDXUTState().SetOverrideQuitAfterFrame( nFrame )`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L702) **continue_statement** `continue;`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L705) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L705) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L705) **call_expression** `wcslen(strFlag)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L705) **cast_expression** `(int) wcslen(strFlag)`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L706) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L706) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L706) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L708) **call_expression** `GetDXUTState()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L708) **call_expression** `GetDXUTState().SetShowMsgBoxOnError( false )`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L709) **assignment_expression** `strCmdLine += nFlagLen`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L710) **continue_statement** `continue;`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L713) **assignment_expression** `nFlagLen = (int) wcslen(strFlag)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L713) **call_expression** `StringCchCopyW( strFlag, 256, L"<string>" )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L713) **call_expression** `wcslen(strFlag)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L713) **cast_expression** `(int) wcslen(strFlag)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L714) **binary_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L714) **call_expression** `_wcsnicmp( strCmdLine, strFlag, nFlagLen )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L714) **if_statement** `if( _wcsnicmp( strCmdLine, strFlag, nFlagLen ) == 0 )`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L716) **call_expression** `GetDXUTState()`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L716) **call_expression** `GetDXUTState().SetAutomation( true )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L717) **assignment_expression** `strCmdLine += nFlagLen`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L718) **continue_statement** `continue;`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L722) **call_expression** `StringCchCopyW( strFlag, 256, strCmdLine )`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L723) **init_declarator** `* strSpace = strFlag`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L724) **binary_expression** `*strSpace && (*strSpace > L"<string>")`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L724) **binary_expression** `*strSpace > L"<string>"`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L724) **while_statement** `while (*strSpace && (*strSpace > L"<string>"))`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L725) **update_expression** `strSpace++`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L726) **assignment_expression** `*strSpace = 0`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp#L728) **call_expression** `DXUTOutputDebugStringW( L"<string>", strFlag )`
