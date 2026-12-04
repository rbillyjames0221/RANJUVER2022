# RanSource/ServerField/ServerField.cpp

Source: [RanSource/ServerField/ServerField.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp)

- Encoding: `utf-8-sig`; lines: 419
- Parsed function definitions: 13; syntax errors: 2
- Project membership: [RanSource/ServerField/ServerField.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L1) `stdafx.h` — relative-exact: [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L2) `resource.h` — relative-casefold: [RanSource/ServerField/Resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/Resource.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L3) `ServerField.h` — relative-exact: [RanSource/ServerField/ServerField.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L4) `s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L5) `gassert.h` — basename-candidate: [RanSource/Lib_Engine/Common/gassert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gassert.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L6) `GLogicData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L7) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L8) `ServerControllerMsgDefine.h` — basename-candidate: [RanSource/Lib_Network/ServerControllerMsgDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L9) `MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L10) `StringUtils.h` — basename-candidate: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L16-L17) **preproc_def** `#define MAX_LOADSTRING 100`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L18) **declaration** `CWinApp theApp;`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L14) `#endif`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L16) `#define MAX_LOADSTRING 100`

## Function list
- [L20–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L20-L72) `int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)` → [`WinMain`](../../symbols/9b.md#sym-9b7a0d85d2a40e12fc23ce908df2e6ffc8d7baaa)
- [L74–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L74-L80) `void executeCmdParameter(HWND hDlg)` → [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b)
- [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L82-L86) `void setFirstFocus(HWND hDlg)` → [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c)
- [L88–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L88-L103) `void initDialog(HWND hDlg)` → [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98)
- [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L105-L113) `void executeCommand(HWND hDlg)` → [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b)
- [L115–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L115-L171) `void cmdStartOrStop(HWND hDlg)` → [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411)
- [L173–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L173-L194) `void cmdPause(HWND hDlg)` → [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32)
- [L196–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L196-L209) `void cmdExit(HWND hDlg)` → [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2)
- [L211–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L211-L228) `void cmdFinalExit(HWND hDlg)` → [`cmdFinalExit`](../../symbols/0c.md#sym-0cff18acd782fead239be4d7d9f45016fe26708c)
- [L230–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L230-L242) `void cmdShowWindow(HWND hDlg)` → [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad)
- [L244–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L244-L262) `void cmdHideWindow(HWND hDlg)` → [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d)
- [L264–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L264-L280) `void cmdPopupMenu(HWND hDlg)` → [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8)
- [L282–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L282-L419) `BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)` → [`MainDlgProc`](../../symbols/6b.md#sym-6b5e1b8604c503255657cb0e5f3b31323e873a99)

### WinMain — [L20–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L20-L72)

`int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25) **call_expression** `::GetCommandLine()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25) **call_expression** `::GetModuleHandle(NULL)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25) **call_expression** `AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25) **if_statement** `if (!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0))`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25) **unary_expression** `!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L27) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L28) **return_statement** `return 1;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L31) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L31) **call_expression** `_T("<string>")`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L31) **call_expression** `std::string(_T("<string>"))`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L32) **assignment_expression** `g_hInst = hInstance`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L33) **assignment_expression** `g_pServer = NULL`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L34) **assignment_expression** `g_bStopReserve = false`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L35) **call_expression** `SERVER_CONTROLLER::checkCmdParameter(lpCmdLine)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L37) **init_declarator** `StrCmdLine = lpCmdLine`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L39) **call_expression** `STRUTIL::ClearSeparator ()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L40) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L41) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L44) **call_expression** `STRUTIL::StringSeparate ( StrCmdLine, strCmdArray )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L46) **init_declarator** `bRCC = FALSE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L48) **binary_expression** `i<strCmdArray.GetCount()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L48) **call_expression** `strCmdArray.GetCount()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L48) **for_statement** `for ( int i=0; i<strCmdArray.GetCount(); i++ )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L48) **init_declarator** `i=0`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L48) **update_expression** `i++`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L50) **call_expression** `strCmdArray.GetAt(i)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L50) **init_declarator** `strTemp = strCmdArray.GetAt(i)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L52) **binary_expression** `strTemp == "<string>"`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L52) **binary_expression** `strTemp == "<string>" \|\| strTemp == "<string>"`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L52) **if_statement** `if ( strTemp == "<string>" \|\| strTemp == "<string>" )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L54) **assignment_expression** `bRCC = TRUE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L59) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L60) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = FALSE`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L61) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = FALSE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L63) **if_statement** `if ( bRCC )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L65) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L66) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = TRUE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L67) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = TRUE`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L70) **call_expression** `DialogBox(g_hInst, MAKEINTRESOURCE(IDD_MAIN_DIALOG), HWND_DESKTOP, MainDlgProc)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L70) **call_expression** `MAKEINTRESOURCE(IDD_MAIN_DIALOG)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L71) **return_statement** `return 0;`

### executeCmdParameter — [L74–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L74-L80)

`void executeCmdParameter(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L76) **if_statement** `if (SERVER_CONTROLLER::bStart)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L78) **call_expression** `cmdStartOrStop(hDlg)`

### setFirstFocus — [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L82-L86)

`void setFirstFocus(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L84) **call_expression** `GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L84) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L85) **call_expression** `SetFocus(pWnd)`

### initDialog — [L88–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L88-L103)

`void initDialog(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L90) **init_declarator** `pWnd = NULL`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L91) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L91) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L92) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L94) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L94) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L95) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L97) **call_expression** `setFirstFocus(hDlg)`
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L99-L102) **call_expression** `::SetTimer(hDlg, SERVER_CONTROLLER_TIMER_ID, SERVER_CONTROLLER_TIMER_MILLISECOND, NULL)`

### executeCommand — [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L105-L113)

`void executeCommand(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L107) **binary_expression** `g_pServer != NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L107) **if_statement** `if (g_pServer != NULL)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L109) **init_declarator** `cExecText[100] = {0}`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L110) **call_expression** `GetDlgItemText(hDlg, IDC_EDIT_EXEC, cExecText, 100)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L111) **call_expression** `g_pServer->ExecuteCommand(cExecText)`

### cmdStartOrStop — [L115–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L115-L171)

`void cmdStartOrStop(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L117) **init_declarator** `nRetCode = 0`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L119) **binary_expression** `g_bStopReserve == true`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L119) **if_statement** `if (g_bStopReserve == true)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L120) **return_statement** `return;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L124) **binary_expression** `g_pServer != NULL`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L124) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L124) **call_expression** `g_pServer->IsRunning()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L124) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L126) **assignment_expression** `g_bStopReserve = true`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L127) **call_expression** `g_pServer->Stop()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L128) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L129) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L129) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L130) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L132) **binary_expression** `g_pServer->GetReservationServerStop() == true`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L132) **call_expression** `g_pServer->GetReservationServerStop()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L132) **while_statement** `while (g_pServer->GetReservationServerStop() == true)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L134) **call_expression** `Sleep( 1 )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L136) **call_expression** `g_pServer->FinalStop()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L137) **call_expression** `SAFE_DELETE(g_pServer)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L139) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L144) **assignment_expression** `g_pServer = new CFieldServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L144) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L144) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L144) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L144) **new_expression** `new CFieldServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L145) **assignment_expression** `nRetCode = g_pServer->Start()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L145) **call_expression** `g_pServer->Start()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L146) **binary_expression** `nRetCode == NET_OK`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L146) **if_statement** `if ( nRetCode == NET_OK )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L148) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L149) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L149) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L150) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L152) **binary_expression** `nRetCode == NET_CFG_LOADERROR`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L152) **if_statement** `if( nRetCode == NET_CFG_LOADERROR )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L154) **call_expression** `SAFE_DELETE(g_pServer)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L155) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L155) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L156) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L160) **call_expression** `g_pServer->Stop()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L161) **binary_expression** `g_pServer->GetReservationServerStop() == true`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L161) **call_expression** `g_pServer->GetReservationServerStop()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L161) **while_statement** `while (g_pServer->GetReservationServerStop() == true)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L163) **call_expression** `Sleep( 1 )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L165) **call_expression** `g_pServer->FinalStop()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L166) **call_expression** `SAFE_DELETE(g_pServer)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L167) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L167) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L168) **call_expression** `EnableWindow(pWnd, FALSE)`

### cmdPause — [L173–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L173-L194)

`void cmdPause(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L175) **binary_expression** `g_pServer != NULL`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L175) **if_statement** `if (g_pServer != NULL)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L177) **binary_expression** `g_pServer->GetStatus() == S_SERVER_RUNING`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L177) **call_expression** `g_pServer->GetStatus()`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L177) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_RUNING)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L179) **call_expression** `g_pServer->Pause()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L180) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L182) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L182) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L183) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L185) **binary_expression** `g_pServer->GetStatus() == S_SERVER_PAUSE`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L185) **call_expression** `g_pServer->GetStatus()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L185) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_PAUSE)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L187) **call_expression** `g_pServer->Resume()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L188) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L190) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L190) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L191) **call_expression** `EnableWindow(pWnd, TRUE)`

### cmdExit — [L196–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L196-L209)

`void cmdExit(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L198) **binary_expression** `g_pServer != NULL`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L198) **if_statement** `if (g_pServer != NULL)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L200) **call_expression** `g_pServer->Stop()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L201) **binary_expression** `g_pServer->GetReservationServerStop() == true`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L201) **call_expression** `g_pServer->GetReservationServerStop()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L201) **while_statement** `while (g_pServer->GetReservationServerStop() == true)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L203) **call_expression** `Sleep( 1 )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L205) **call_expression** `g_pServer->FinalStop()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L207) **call_expression** `EndDialog(hDlg,0)`

### cmdFinalExit — [L211–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L211-L228)

`void cmdFinalExit(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L213) **binary_expression** `g_pServer != NULL`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L213) **if_statement** `if (g_pServer != NULL)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L215) **call_expression** `g_pServer->FinalStop ()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L216) **call_expression** `SAFE_DELETE(g_pServer)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L218) **binary_expression** `g_bStopReserve == true`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L218) **if_statement** `if (g_bStopReserve == true)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L221) **assignment_expression** `g_bStopReserve = false`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L226) **call_expression** `EndDialog(hDlg,0)`

### cmdShowWindow — [L230–242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L230-L242)

`void cmdShowWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L233) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L233) **sizeof_expression** `sizeof(nid)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L234) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L234) **sizeof_expression** `sizeof(nid)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L235) **assignment_expression** `nid.uID = 0`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L236) **assignment_expression** `nid.hWnd = hDlg`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L237) **call_expression** `Shell_NotifyIcon(NIM_DELETE, &nid)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L238) **call_expression** `ShowWindow(hDlg, SW_SHOW)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L240) **return_statement** `return;`

### cmdHideWindow — [L244–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L244-L262)

`void cmdHideWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L248) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L248) **sizeof_expression** `sizeof(nid)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L249) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L249) **sizeof_expression** `sizeof(nid)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L250) **assignment_expression** `nid.uID = 0`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L251) **assignment_expression** `nid.hWnd = hDlg`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L253) **assignment_expression** `nid.uFlags = NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L253) **binary_expression** `NIF_ICON \| NIF_TIP`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L253) **binary_expression** `NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L254) **assignment_expression** `nid.hIcon = LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_FIELDSERVER))`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L254) **call_expression** `LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_FIELDSERVER))`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L254) **call_expression** `MAKEINTRESOURCE(IDI_FIELDSERVER)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L255) **call_expression** `lstrcpy(nid.szTip, "<string>")`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L256) **assignment_expression** `nid.uCallbackMessage = WM_TRAY_NOTIFICATION`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L257) **call_expression** `Shell_NotifyIcon(NIM_ADD, &nid)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L258) **call_expression** `ShowWindow(hDlg, SW_HIDE)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L260) **return_statement** `return;`

### cmdPopupMenu — [L264–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L264-L280)

`void cmdPopupMenu(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L269) **assignment_expression** `hMenu = LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L269) **call_expression** `LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L269) **call_expression** `MAKEINTRESOURCE(IDR_POPMENU)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L270) **assignment_expression** `hPopupMenu = GetSubMenu(hMenu,0)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L270) **call_expression** `GetSubMenu(hMenu,0)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L271) **call_expression** `GetCursorPos(&pt)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L272) **call_expression** `SetForegroundWindow(hDlg)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L273) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L273) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON`
- [L273–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L273-L274) **call_expression** `TrackPopupMenu(hPopupMenu,TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON, pt.x, pt.y, 0, hDlg, NULL)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L275) **call_expression** `SetForegroundWindow(hDlg)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L276) **call_expression** `DestroyMenu(hPopupMenu)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L277) **call_expression** `DestroyMenu(hMenu)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L279) **return_statement** `return;`

### MainDlgProc — [L282–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L282-L419)

`BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L284) **assignment_expression** `g_hWindow = hDlg`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L285) **init_declarator** `pWnd = NULL`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L287) **switch_statement** `switch(iMessage)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L289) **case_statement** `case WM_INITDIALOG`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L290) **call_expression** `initDialog(hDlg)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L291) **break_statement** `break;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L293) **case_statement** `case RAN_MSG_START`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L294) **call_expression** `cmdStartOrStop(hDlg)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L295) **break_statement** `break;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L297) **case_statement** `case RAN_MSG_STOP`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L298) **call_expression** `cmdStartOrStop(hDlg)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L299) **break_statement** `break;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L301) **case_statement** `case RAN_MSG_EXIT`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L302) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_CLOSE)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L302) **call_expression** `GetDlgItem(hDlg, IDC_CLOSE)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L303) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L304) **call_expression** `cmdExit(hDlg)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L305) **break_statement** `break;`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L307) **case_statement** `case WM_FINALCLEANUPFINISH`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L308) **call_expression** `cmdFinalExit(hDlg)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L309) **return_statement** `return true;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L311) **case_statement** `case WM_TIMER`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L312) **binary_expression** `SERVER_CONTROLLER::bInit == false`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L312) **if_statement** `if (SERVER_CONTROLLER::bInit == false)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L314) **binary_expression** `wParam == SERVER_CONTROLLER_TIMER_ID`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L314) **if_statement** `if (wParam == SERVER_CONTROLLER_TIMER_ID)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L316) **call_expression** `::KillTimer(hDlg, SERVER_CONTROLLER_TIMER_ID)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L317) **call_expression** `executeCmdParameter(hDlg)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L319) **assignment_expression** `SERVER_CONTROLLER::bInit = true`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L321) **break_statement** `break;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L322) **case_statement** `case WM_INITMENUPOPUP`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L323) **binary_expression** `g_pServer != NULL`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L323) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L323) **call_expression** `g_pServer->IsRunning()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L323) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L324) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L324) **call_expression** `HMENU(wParam)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L324) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L325) **binary_expression** `MF_BYCOMMAND \| MF_ENABLED`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L325) **call_expression** `HMENU(wParam)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L325) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_ENABLED, IDC_BTN_PAUSE, "<string>")`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L327) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L327) **call_expression** `HMENU(wParam)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L327) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L328) **binary_expression** `MF_BYCOMMAND \| MF_GRAYED`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L328) **call_expression** `HMENU(wParam)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L328) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_GRAYED, IDC_BTN_PAUSE, "<string>")`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L330) **break_statement** `break;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L331) **case_statement** `case WM_SYSCOMMAND`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L332) **call_expression** `LOWORD(wParam)`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L332) **switch_statement** `switch(LOWORD(wParam))`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L334) **case_statement** `case SC_CLOSE`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L335) **call_expression** `cmdHideWindow(hDlg)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L336) **return_statement** `return TRUE;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L338) **break_statement** `break;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L339) **case_statement** `case WM_TRAY_NOTIFICATION`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L340) **switch_statement** `switch(lParam)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L342) **case_statement** `case WM_LBUTTONUP`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L343) **call_expression** `cmdShowWindow(hDlg)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L344) **return_statement** `return TRUE;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L345) **case_statement** `case WM_RBUTTONUP`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L346) **call_expression** `cmdPopupMenu(hDlg)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L347) **return_statement** `return TRUE;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L349) **return_statement** `return FALSE;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L350) **case_statement** `case WM_COMMAND`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L351) **call_expression** `LOWORD(wParam)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L351) **switch_statement** `switch (LOWORD(wParam))`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L353) **case_statement** `case IDC_BTN_EXECUTE`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L354) **call_expression** `executeCommand(hDlg)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L355) **return_statement** `return TRUE;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L357) **case_statement** `case IDC_BTN_STOP`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L358) **call_expression** `cmdStartOrStop(hDlg)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L359) **call_expression** `setFirstFocus(hDlg)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L360) **return_statement** `return TRUE;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L362) **case_statement** `case IDC_BTN_PAUSE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L363) **call_expression** `cmdPause(hDlg)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L364) **call_expression** `setFirstFocus(hDlg)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L365) **return_statement** `return TRUE;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L367) **case_statement** `case IDC_CLOSE`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L368) **binary_expression** `MB_YESNO \| MB_ICONWARNING`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L368) **binary_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L368) **call_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L368) **if_statement** `if( MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L369) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_CLOSE)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L369) **call_expression** `GetDlgItem(hDlg, IDC_CLOSE)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L370) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L371) **call_expression** `cmdExit(hDlg)`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L373) **return_statement** `return TRUE;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L375) **case_statement** `case IDC_OPEN`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L376) **call_expression** `cmdShowWindow(hDlg)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L377) **return_statement** `return TRUE;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L379) **case_statement** `case IDC_BTN_CONNECT_SESSION`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L380) **binary_expression** `g_pServer != NULL`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L380) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L380) **call_expression** `g_pServer->IsRunning()`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L380) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L382) **call_expression** `g_pServer->SessionConnectSndSvrInfo()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L384) **return_statement** `return TRUE;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L386) **case_statement** `case IDC_EDITCONSOLE`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L387) **call_expression** `HIWORD(wParam)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L387) **switch_statement** `switch (HIWORD(wParam))`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L389) **case_statement** `case EN_MAXTEXT`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L390) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L390) **cast_expression** `(HWND)lParam`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L391) **break_statement** `break;`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L393) **return_statement** `return TRUE;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L394) **break_statement** `break;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L396) **case_statement** `case IDC_EDITCONSOLE_INFO`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L397) **call_expression** `HIWORD(wParam)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L397) **switch_statement** `switch (HIWORD(wParam))`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L399) **case_statement** `case EN_MAXTEXT`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L400) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L400) **cast_expression** `(HWND)lParam`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L401) **break_statement** `break;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L403) **return_statement** `return TRUE;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L404) **break_statement** `break;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L406) **case_statement** `case IDC_EDITCONSOLE_STATS`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L407) **call_expression** `HIWORD(wParam)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L407) **switch_statement** `switch (HIWORD(wParam))`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L409) **case_statement** `case EN_MAXTEXT`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L410) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L410) **cast_expression** `(HWND)lParam`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L411) **break_statement** `break;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L413) **return_statement** `return TRUE;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L414) **break_statement** `break;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L416) **return_statement** `return FALSE;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L418) **return_statement** `return FALSE;`

## Call-name cross-reference candidates
- [`AfxWinInit`](../../symbols/f6.md#sym-f68bbd065177ad6dc7713ca54895a305a392477d): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L31)
- [`ClearSeparator`](../../symbols/a5.md#sym-a5694eaa5fa314a654b9215724a4a9f083638e59): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L39)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L276), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L277)
- [`DialogBox`](../../symbols/62.md#sym-62f49108255cda60558e159ac9738e1d6d6c9c8a): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L70)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L92), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L95), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L130), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L150), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L156), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L168), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L183), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L191), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L303), [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L370)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L207), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L226)
- [`ExecuteCommand`](../../symbols/d9.md#sym-d9a61d93e9f98eca41a3e6d70ef9cf343313a761): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L111)
- [`FinalStop`](../../symbols/4c.md#sym-4c3b4db5b7aeb68b9fe647b480fb201f6ddf89a2): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L136), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L165), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L205), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L215)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L50)
- [`GetCommandLine`](../../symbols/27.md#sym-27f3321f28e21eae88dda588cac4f39f5ff42e5b): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L48)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L271)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L84), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L91), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L94), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L129), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L144), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L149), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L155), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L167), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L182), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L190), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L302), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L369)
- [`GetDlgItemText`](../../symbols/51.md#sym-515e049373e40e38b5c0d43f6c068a144ea28bea): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L110)
- [`GetModuleHandle`](../../symbols/47.md#sym-479792408c3521d13fffa6dce099ef67d37644a4): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L25)
- [`GetReservationServerStop`](../../symbols/41.md#sym-4103c9b00b0d83df9f3de19fa72c9f70cc3760e4): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L132), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L161), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L201)
- [`GetStatus`](../../symbols/55.md#sym-5575be3876a35616f2ed778ac0b73ebe184bae5b): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L177), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L185)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L270)
- [`HIWORD`](../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L387), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L397), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L407)
- [`HMENU`](../../symbols/61.md#sym-614c70a345334ab0101217774ef8d888d834035b): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L324), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L325), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L327), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L328)
- [`IsRunning`](../../symbols/5c.md#sym-5c7c00d73e62f551a11c989c8ca9606dd71d77e9): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L124), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L323), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L380)
- [`KillTimer`](../../symbols/1c.md#sym-1cc274147508fd1f0d0b7335ba5408931bba7c5f): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L316)
- [`LOWORD`](../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L332), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L351)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L254)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L269)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L70), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L254), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L269)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L27), [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L368)
- [`ModifyMenu`](../../symbols/7b.md#sym-7b2bae51a755b4244081bd19679d481f2045256d): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L324), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L325), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L327), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L328)
- [`Pause`](../../symbols/78.md#sym-781961bc81c25697841ecce5d4d9dad9f6b261c6): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L179)
- [`RegisterSeparator`](../../symbols/4c.md#sym-4c09598415b1e47b07f44527a18d382d7024e957): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L41)
- [`Resume`](../../symbols/b3.md#sym-b3bd0b5a70497bec4a02b7eb1cb0d4f37eb71a2a): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L187)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L137), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L154), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L166), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L216)
- [`SessionConnectSndSvrInfo`](../../symbols/ff.md#sym-ff2247a62ec0efaf0fcf0701d333384ca90050a4): [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L382)
- [`SetDlgItemText`](../../symbols/5e.md#sym-5e5b51d21ed52a25d56448c48e6724ebd2ccaf10): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L128), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L139), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L148), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L180), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L188)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L85)
- [`SetForegroundWindow`](../../symbols/fd.md#sym-fd69cd835cb196d4c9db779b200349ed5c27eae0): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L272), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L275)
- [`SetTimer`](../../symbols/80.md#sym-80438845b1fe34690333b032c11e762cc883bba8): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L99)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L390), [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L400), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L410)
- [`Shell_NotifyIcon`](../../symbols/12.md#sym-121c15c0eb5229ce4ce75e9264084bd99b378a1b): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L237), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L257)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L238), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L258)
- [`Sleep`](../../symbols/3c.md#sym-3cac34e674464c2b62286054cd9a2d2c81149efc): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L134), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L163), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L203)
- [`Start`](../../symbols/95.md#sym-952f375412e89ff213a8aca383d18e5691354347): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L145)
- [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L127), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L160), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L200)
- [`StringSeparate`](../../symbols/46.md#sym-468af8bdbf531a43ff214acc4d36bc7cc4b8ef69): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L44)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L273)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L233), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L248)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L31)
- [`checkCmdParameter`](../../symbols/0b.md#sym-0bdfd5d212a427448acae127e9cfdfca208a0711): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L35)
- [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2): [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L304), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L371)
- [`cmdFinalExit`](../../symbols/0c.md#sym-0cff18acd782fead239be4d7d9f45016fe26708c): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L308)
- [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L335)
- [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32): [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L363)
- [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8): [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L346)
- [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad): [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L343), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L376)
- [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L78), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L294), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L298), [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L358)
- [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b): [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L317)
- [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b): [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L354)
- [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L290)
- [`lstrcpy`](../../symbols/b8.md#sym-b8afaa105ed95b44ed379dccfdf5f0a886f76749): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L255)
- [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L97), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L359), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L364)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L31)

## Lexical fallback (review macro or parser coverage)
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L142) `else`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L158) `else`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L206) `}else{`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L223) `else`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L326) `}else{`

## Parser issue locations
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L20) ERROR
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/ServerField.cpp#L282) ERROR
