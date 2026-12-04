# RanSource/Lib_Engine/DxCommon/DxInputDevice.h

Source: [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)

- Encoding: `cp949`; lines: 255
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L11) `set` — external/unresolved
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L17) `dinput.h` — basename-candidate: [RanSource/Tik/DXInclude/dinput.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dinput.h)

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L6-L7) **preproc_def** `#define AFX_DXINPUTDEVICE_H__E63F7026_E592_455D_B845_BD74A224DE2E__INCLUDED_`
- [L27–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L27-L37) **enum_specifier** `EMDXKEYFLAGS`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L29) **enumerator** `DXKEY_IDLE = (0x0001)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L30) **enumerator** `DXKEY_DOWN = (0x0002)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L31) **enumerator** `DXKEY_PRESSED = (0x0004)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L32) **enumerator** `DXKEY_DRAG = (0x0008)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L33) **enumerator** `DXKEY_UP = (0x0010)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L34) **enumerator** `DXKEY_DUP = (0x0020)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L36) **enumerator** `DXKEY_DOWNED = (DXKEY_DOWN\|DXKEY_PRESSED\|DXKEY_DRAG)`
- [L39–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L39-L49) **enum_specifier** `DX_MOUSEKEYS`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L41) **enumerator** `DXMOUSE_LEFT = 0`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L42) **enumerator** `DXMOUSE_RIGHT = 1`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L43) **enumerator** `DXMOUSE_MIDDLE = 2`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L44) **enumerator** `DXMOUSE_3 = 3`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L45) **enumerator** `DXMOUSE_4 = 4`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L46) **enumerator** `DXMOUSE_5 = 5`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L47) **enumerator** `DXMOUSE_6 = 6`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L48) **enumerator** `DXMOUSE_7 = 7`
- [L92–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L92-L242) **class_specifier** `DxInputDevice`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L97) **enumerator** `KEY_BUFFER_SIZE = 64`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L98) **enumerator** `MOUSE_BUFFER_SIZE = 128`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L101) **type_definition** `typedef std::set<BYTE> PUTSET;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L102) **type_definition** `typedef PUTSET::iterator PUTSET_ITER;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L105) **field_declaration** `BOOL m_bActive;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L106) **field_declaration** `LPDIRECTINPUT8 m_pDInput;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L107) **field_declaration** `LPDIRECTINPUTDEVICE8 m_pDInputMouseDev;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L108) **field_declaration** `LPDIRECTINPUTDEVICE8 m_pDInputKeyboardDev;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L109) **field_declaration** `BOOL m_bDEVICEMOUSE;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L110) **field_declaration** `BOOL m_bCAPTUREMOUSE;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L112) **field_declaration** `HWND m_hWnd;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L113) **field_declaration** `DWORD m_dwMouseCoopFlags;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L114) **field_declaration** `DWORD m_dwKeyboardCoopFlags;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L116) **field_declaration** `POINT m_OldCursorPos;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L117) **field_declaration** `POINT m_CursorPos;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L118) **field_declaration** `POINT m_ptWindowSize;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L120) **field_declaration** `int m_OldMouseLocateX, m_OldMouseLocateY, m_OldMouseLocateZ;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L121) **field_declaration** `int m_MouseLocateX, m_MouseLocateY, m_MouseLocateZ;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L122) **field_declaration** `int m_MouseMoveDX, m_MouseMoveDY, m_MouseMoveDZ;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L124) **field_declaration** `DWORD m_dwAppWidth;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L125) **field_declaration** `DWORD m_dwAppHeight;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L128) **field_declaration** `DWORD m_dwKeyElements;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L129) **field_declaration** `DIDEVICEOBJECTDATA m_KeyDidodata[KEY_BUFFER_SIZE];`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L131) **field_declaration** `DWORD m_dwMouseElements;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L132) **field_declaration** `DIDEVICEOBJECTDATA m_MouseDidodata[MOUSE_BUFFER_SIZE];`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L135) **field_declaration** `BYTE m_KeyState[256];`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L136) **field_declaration** `BYTE m_KeyStateLast[256];`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L137) **field_declaration** `PUTSET m_mapKeyDown;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L140) **field_declaration** `BYTE m_MouseState[8];`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L141) **field_declaration** `BYTE m_MouseStateBack[8];`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L142) **field_declaration** `BYTE m_MouseStateLast[8];`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L143) **field_declaration** `PUTSET m_mapMouseKeyDown;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L144) **field_declaration** `DWORD m_dwLastTime[8];`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L145) **field_declaration** `BOOL m_bMouseMove;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L147) **field_declaration** `BOOL m_bUpdateInputState;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L149) **field_declaration** `BOOL m_bUpdateKeyState;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L150) **field_declaration** `BOOL m_bUpdateMouseState;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L152) **field_declaration** `DWORD m_dwLastKeyboardTime[256];`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L155) **field_declaration** `void InitKeyState ();`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L161) **field_declaration** `BOOL ProcessKeyState();`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L162) **field_declaration** `void UpdateKeyState();`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L163) **field_declaration** `void UpdateMouseState( BOOL bDefWin, BOOL bGame );`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L166) **field_declaration** `HRESULT OneTimeSceneInit(HWND hWnd);`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L167) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice, BOOL bDEVICEMOUSE=FALSE, BOOL bCAPTUREMOUSE=FALSE );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L170) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L173) **field_declaration** `void HoldCursor ();`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L176) **field_declaration** `HRESULT OnActivate ( BOOL bActive );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L177) **field_declaration** `HRESULT FrameMove( float fTime, float fElapsedTime, BOOL bDefWin, BOOL bGame );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L180) **declaration** `DxInputDevice();`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L183) **declaration** `virtual ~DxInputDevice();`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L193) **field_declaration** `BOOL GetKeyBufStateUp ( BYTE ScanCode );`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L194) **field_declaration** `BOOL GetKeyBufStateDown ( BYTE ScanCode );`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L224) **field_declaration** `void ScreenOverArray( BOOL bDefWin );`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L236) **field_declaration** `BOOL IsMouseInGameScreen( BOOL bDefWin );`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L241) **field_declaration** `static DxInputDevice& GetInstance();`

## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L5) `#if !defined(AFX_DXINPUTDEVICE_H__E63F7026_E592_455D_B845_BD74A224DE2E__INCLUDED_)`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L6) `#define AFX_DXINPUTDEVICE_H__E63F7026_E592_455D_B845_BD74A224DE2E__INCLUDED_`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L8) `#if _MSC_VER > 1000`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L10) `#endif`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L255) `#endif`

## Function list
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L156) `BOOL IsUpdatInputState()` → [`IsUpdatInputState`](../../../symbols/1f.md#sym-1f913b86cc30ecdaac935fa3937a5cc6fd5263bf)
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L157) `BOOL IsUpdatKeyState()` → [`IsUpdatKeyState`](../../../symbols/0c.md#sym-0c952da34b2874c8be3c00bd3bc18fa1f6838900)
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L158) `BOOL IsUpdatMouseState()` → [`IsUpdatMouseState`](../../../symbols/49.md#sym-4927b6ad8dbc3520579856ff7fd687f59913b135)
- [L188–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L188-L191) `DWORD GetKeyState ( BYTE ScanCode )` → [`GetKeyState`](../../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c)
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L196) `void SetKeyState( BYTE ScanCode, EMDXKEYFLAGS dwFlag )` → [`SetKeyState`](../../../symbols/93.md#sym-93d1efde61887c0f57de1ef7fce714cf90f70150)
- [L200–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L200-L205) `void GetMouseMove ( int &_ndx, int &_ndy, int &_ndz )` → [`GetMouseMove`](../../../symbols/15.md#sym-15401b59c5022d9cfced8dc32a47f23da0b6467d)
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L207) `int GetMouseMoveX ()` → [`GetMouseMoveX`](../../../symbols/71.md#sym-71a706e338fbdb49accdd2ccc560a2b1ade7eed3)
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L208) `int GetMouseMoveY ()` → [`GetMouseMoveY`](../../../symbols/73.md#sym-73ba8b6154ccec293190a47df23a7908fd982fdd)
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L209) `int GetMouseMoveZ ()` → [`GetMouseMoveZ`](../../../symbols/65.md#sym-65245517d8c0538726f02516927dc37f645f5489)
- [L213–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L213-L218) `void GetMouseLocate ( int &_nx, int &_ny, int &_nz )` → [`GetMouseLocate`](../../../symbols/be.md#sym-be755564524652d8a5aa68074651f1015f5dd99c)
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L220) `int GetMouseLocateX ()` → [`GetMouseLocateX`](../../../symbols/9e.md#sym-9ed2d75b3fdf4af14ce626fabeccc1492b03b94a)
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L221) `int GetMouseLocateY ()` → [`GetMouseLocateY`](../../../symbols/4b.md#sym-4bb7b7cde896c26e02a1d0a8e0225574d6f0b114)
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L222) `int GetMouseLocateZ ()` → [`GetMouseLocateZ`](../../../symbols/8b.md#sym-8be6c287794cda7537df70f469264013a4ceeaec)
- [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L228-L234) `DWORD GetMouseState ( DX_MOUSEKEYS MKey )` → [`GetMouseState`](../../../symbols/22.md#sym-22f767a9156fb5b5a8a41fc10f6146e166508719)
- [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L244-L247) `inline BOOL DxInputDevice::GetKeyBufStateUp ( BYTE ScanCode )` → [`GetKeyBufStateUp`](../../../symbols/b8.md#sym-b83fe25a006648490db2b5fd6d346dd0d507126e)
- [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L249-L252) `inline BOOL DxInputDevice::GetKeyBufStateDown ( BYTE ScanCode )` → [`GetKeyBufStateDown`](../../../symbols/d6.md#sym-d64331a131507256392733fb79600795654566ac)

### IsUpdatInputState — [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L156)

`BOOL IsUpdatInputState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L156) **return_statement** `return m_bUpdateInputState;`

### IsUpdatKeyState — [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L157)

`BOOL IsUpdatKeyState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L157) **return_statement** `return m_bUpdateKeyState;`

### IsUpdatMouseState — [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L158)

`BOOL IsUpdatMouseState()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L158) **return_statement** `return m_bUpdateMouseState;`

### GetKeyState — [L188–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L188-L191)

`DWORD GetKeyState ( BYTE ScanCode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L190) **return_statement** `return m_KeyState[ScanCode];`

### SetKeyState — [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L196)

`void SetKeyState( BYTE ScanCode, EMDXKEYFLAGS dwFlag )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L196) **assignment_expression** `m_KeyState[ScanCode] \|= dwFlag`

### GetMouseMove — [L200–205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L200-L205)

`void GetMouseMove ( int &_ndx, int &_ndy, int &_ndz )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L202) **assignment_expression** `_ndx = m_MouseMoveDX`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L203) **assignment_expression** `_ndy = m_MouseMoveDY`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L204) **assignment_expression** `_ndz = m_MouseMoveDZ`

### GetMouseMoveX — [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L207)

`int GetMouseMoveX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L207) **return_statement** `return m_MouseMoveDX;`

### GetMouseMoveY — [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L208)

`int GetMouseMoveY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L208) **return_statement** `return m_MouseMoveDY;`

### GetMouseMoveZ — [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L209)

`int GetMouseMoveZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L209) **return_statement** `return m_MouseMoveDZ;`

### GetMouseLocate — [L213–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L213-L218)

`void GetMouseLocate ( int &_nx, int &_ny, int &_nz )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L215) **assignment_expression** `_nx = m_MouseLocateX`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L216) **assignment_expression** `_ny = m_MouseLocateY`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L217) **assignment_expression** `_nz = m_MouseLocateZ`

### GetMouseLocateX — [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L220)

`int GetMouseLocateX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L220) **return_statement** `return m_MouseLocateX;`

### GetMouseLocateY — [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L221)

`int GetMouseLocateY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L221) **return_statement** `return m_MouseLocateY;`

### GetMouseLocateZ — [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L222)

`int GetMouseLocateZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L222) **return_statement** `return m_MouseLocateZ;`

### GetMouseState — [L228–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L228-L234)

`DWORD GetMouseState ( DX_MOUSEKEYS MKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L230) **binary_expression** `MKey > DXMOUSE_7`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L230) **if_statement** `if ( MKey > DXMOUSE_7 )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L230) **return_statement** `return DXKEY_IDLE;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L231) **return_statement** `return m_MouseState[MKey];`

### DxInputDevice::GetKeyBufStateUp — [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L244-L247)

`inline BOOL DxInputDevice::GetKeyBufStateUp ( BYTE ScanCode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L246) **binary_expression** `GetKeyState ( ScanCode ) & DXKEY_UP`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L246) **call_expression** `GetKeyState ( ScanCode )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L246) **return_statement** `return GetKeyState ( ScanCode ) & DXKEY_UP;`

### DxInputDevice::GetKeyBufStateDown — [L249–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L249-L252)

`inline BOOL DxInputDevice::GetKeyBufStateDown ( BYTE ScanCode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L251) **binary_expression** `GetKeyState ( ScanCode ) & DXKEY_DOWN`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L251) **call_expression** `GetKeyState ( ScanCode )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L251) **return_statement** `return GetKeyState ( ScanCode ) & DXKEY_DOWN;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L5) **unary_expression** `!defined(AFX_DXINPUTDEVICE_H__E63F7026_E592_455D_B845_BD74A224DE2E__INCLUDED_)`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L8) **binary_expression** `_MSC_VER > 1000`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L36) **binary_expression** `DXKEY_DOWN\|DXKEY_PRESSED`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L36) **binary_expression** `DXKEY_DOWN\|DXKEY_PRESSED\|DXKEY_DRAG`

## Call-name cross-reference candidates
- [`GetKeyState`](../../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L246), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L251)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L29) `DXKEY_IDLE = (0x0001),`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L30) `DXKEY_DOWN = (0x0002),`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L31) `DXKEY_PRESSED = (0x0004),`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L32) `DXKEY_DRAG = (0x0008),`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L33) `DXKEY_UP = (0x0010),`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L34) `DXKEY_DUP = (0x0020),`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L41) `DXMOUSE_LEFT = 0,`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L42) `DXMOUSE_RIGHT = 1,`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L43) `DXMOUSE_MIDDLE = 2,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L44) `DXMOUSE_3 = 3,`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L45) `DXMOUSE_4 = 4,`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L46) `DXMOUSE_5 = 5,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L47) `DXMOUSE_6 = 6,`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L48) `DXMOUSE_7 = 7,`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L97) `KEY_BUFFER_SIZE = 64,`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h#L98) `MOUSE_BUFFER_SIZE = 128`
