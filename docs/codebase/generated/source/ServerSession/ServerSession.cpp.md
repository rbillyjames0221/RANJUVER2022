# RanSource/ServerSession/ServerSession.cpp

Source: [RanSource/ServerSession/ServerSession.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp)

- Encoding: `utf-8-sig`; lines: 357
- Parsed function definitions: 12; syntax errors: 2
- Project membership: [RanSource/ServerSession/ServerSession.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L1) `stdafx.h` — relative-exact: [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L4) `resource.h` — relative-casefold: [RanSource/ServerSession/Resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/Resource.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L5) `s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L6) `ServerSession.h` — relative-exact: [RanSource/ServerSession/ServerSession.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L7) `ServerControllerMsgDefine.h` — basename-candidate: [RanSource/Lib_Network/ServerControllerMsgDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L8) `MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L9) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L10) `StringUtils.h` — basename-candidate: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L13-L14) **preproc_def** `#define new DEBUG_NEW`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L16-L17) **preproc_def** `#define MAX_LOADSTRING 100`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L18) **declaration** `CWinApp theApp;`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L12) `#ifdef _DEBUG`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L13) `#define new DEBUG_NEW`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L14) `#endif`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L16) `#define MAX_LOADSTRING 100`

## Function list
- [L20–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L20-L72) `int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)` → [`WinMain`](../../symbols/9b.md#sym-9b7a0d85d2a40e12fc23ce908df2e6ffc8d7baaa)
- [L74–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L74-L115) `void cmdStartOrStop(HWND hDlg)` → [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411)
- [L117–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L117-L138) `void cmdPause(HWND hDlg)` → [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32)
- [L140–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L140-L148) `void cmdExit(HWND hDlg)` → [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2)
- [L150–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L150-L162) `void initDialog(HWND hDlg)` → [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98)
- [L164–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L164-L172) `void executeCommand(HWND hDlg)` → [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b)
- [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L174-L180) `void executeCmdParameter(HWND hDlg)` → [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b)
- [L182–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L182-L186) `void setFirstFocus(HWND hDlg)` → [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c)
- [L189–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L189-L199) `void cmdShowWindow(HWND hDlg)` → [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad)
- [L201–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L201-L215) `void cmdHideWindow(HWND hDlg)` → [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d)
- [L217–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L217-L232) `void cmdPopupMenu(HWND hDlg)` → [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8)
- [L234–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L234-L357) `BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)` → [`MainDlgProc`](../../symbols/6b.md#sym-6b5e1b8604c503255657cb0e5f3b31323e873a99)

### WinMain — [L20–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L20-L72)

`int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25) **call_expression** `::GetCommandLine()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25) **call_expression** `::GetModuleHandle(NULL)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25) **call_expression** `AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25) **if_statement** `if (!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0))`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25) **unary_expression** `!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L27) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L28) **return_statement** `return 1;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L31) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L31) **call_expression** `_T("<string>")`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L31) **call_expression** `std::string(_T("<string>"))`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L33) **assignment_expression** `g_hInst = hInstance`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L34) **assignment_expression** `g_pServer = NULL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L35) **call_expression** `SERVER_CONTROLLER::checkCmdParameter(lpCmdLine)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L37) **init_declarator** `StrCmdLine = lpCmdLine`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L39) **call_expression** `STRUTIL::ClearSeparator ()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L40) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L41) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L44) **call_expression** `STRUTIL::StringSeparate ( StrCmdLine, strCmdArray )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L46) **init_declarator** `bRCC = FALSE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L48) **binary_expression** `i<strCmdArray.GetCount()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L48) **call_expression** `strCmdArray.GetCount()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L48) **for_statement** `for ( int i=0; i<strCmdArray.GetCount(); i++ )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L48) **init_declarator** `i=0`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L48) **update_expression** `i++`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L50) **call_expression** `strCmdArray.GetAt(i)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L50) **init_declarator** `strTemp = strCmdArray.GetAt(i)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L52) **binary_expression** `strTemp == "<string>"`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L52) **binary_expression** `strTemp == "<string>" \|\| strTemp == "<string>"`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L52) **if_statement** `if ( strTemp == "<string>" \|\| strTemp == "<string>" )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L54) **assignment_expression** `bRCC = TRUE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L59) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L60) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = FALSE`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L61) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = FALSE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L63) **if_statement** `if ( bRCC )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L65) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L66) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = TRUE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L67) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = TRUE`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L70) **call_expression** `DialogBox(g_hInst, MAKEINTRESOURCE(IDD_MAIN_DIALOG), HWND_DESKTOP, MainDlgProc)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L70) **call_expression** `MAKEINTRESOURCE(IDD_MAIN_DIALOG)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L71) **return_statement** `return 0;`

### cmdStartOrStop — [L74–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L74-L115)

`void cmdStartOrStop(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L76) **init_declarator** `nRetCode = 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L78) **binary_expression** `g_pServer != NULL`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L78) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L78) **call_expression** `g_pServer->IsRunning()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L78) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L80) **assignment_expression** `nRetCode = g_pServer->Stop()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L80) **call_expression** `g_pServer->Stop()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L81) **binary_expression** `nRetCode == NET_OK`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L81) **if_statement** `if ( nRetCode == NET_OK )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L82) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L83) **delete_expression** `delete g_pServer`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L84) **assignment_expression** `g_pServer = NULL`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L85) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L85) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L86) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L91) **assignment_expression** `g_pServer = new CSessionServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L91) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L91) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L91) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L91) **new_expression** `new CSessionServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L92) **assignment_expression** `nRetCode = g_pServer->Start()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L92) **call_expression** `g_pServer->Start()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L93) **binary_expression** `nRetCode == NET_OK`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L93) **if_statement** `if ( nRetCode == NET_OK )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L95) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L96) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L96) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L97) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L99) **binary_expression** `nRetCode == NET_CFG_LOADERROR`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L99) **if_statement** `if( nRetCode == NET_CFG_LOADERROR )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L101) **delete_expression** `delete g_pServer`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L102) **assignment_expression** `g_pServer = NULL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L103) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L103) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L104) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L108) **call_expression** `g_pServer->Stop()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L109) **delete_expression** `delete g_pServer`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L110) **assignment_expression** `g_pServer = NULL`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L111) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L111) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L112) **call_expression** `EnableWindow(pWnd, FALSE)`

### cmdPause — [L117–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L117-L138)

`void cmdPause(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L119) **binary_expression** `g_pServer != NULL`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L119) **if_statement** `if (g_pServer != NULL)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L121) **binary_expression** `g_pServer->GetStatus() == S_SERVER_RUNING`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L121) **call_expression** `g_pServer->GetStatus()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L121) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_RUNING)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L123) **call_expression** `g_pServer->Pause()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L124) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L126) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L126) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L127) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L129) **binary_expression** `g_pServer->GetStatus() == S_SERVER_PAUSE`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L129) **call_expression** `g_pServer->GetStatus()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L129) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_PAUSE)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L131) **call_expression** `g_pServer->Resume()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L132) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L134) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L134) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L135) **call_expression** `EnableWindow(pWnd, TRUE)`

### cmdExit — [L140–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L140-L148)

`void cmdExit(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L142) **binary_expression** `g_pServer != NULL`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L142) **if_statement** `if (g_pServer != NULL)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L144) **call_expression** `g_pServer->Stop()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L145) **delete_expression** `delete g_pServer`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L146) **assignment_expression** `g_pServer = NULL`

### initDialog — [L150–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L150-L162)

`void initDialog(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L152) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L152) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L153) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L154) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L154) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L155) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L156) **call_expression** `setFirstFocus(hDlg)`
- [L158–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L158-L161) **call_expression** `::SetTimer(hDlg, SERVER_CONTROLLER_TIMER_ID, SERVER_CONTROLLER_TIMER_MILLISECOND, NULL)`

### executeCommand — [L164–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L164-L172)

`void executeCommand(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L166) **binary_expression** `g_pServer != NULL`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L166) **if_statement** `if (g_pServer != NULL)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L168) **init_declarator** `cExecText[100] = {0}`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L169) **call_expression** `GetDlgItemText(hDlg, IDC_EDIT_EXEC, cExecText, 100)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L170) **call_expression** `g_pServer->ExecuteCommand(cExecText)`

### executeCmdParameter — [L174–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L174-L180)

`void executeCmdParameter(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L176) **if_statement** `if (SERVER_CONTROLLER::bStart)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L178) **call_expression** `cmdStartOrStop(hDlg)`

### setFirstFocus — [L182–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L182-L186)

`void setFirstFocus(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L184) **call_expression** `GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L184) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L185) **call_expression** `SetFocus(pWnd)`

### cmdShowWindow — [L189–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L189-L199)

`void cmdShowWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L192) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L192) **sizeof_expression** `sizeof(nid)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L193) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L193) **sizeof_expression** `sizeof(nid)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L194) **assignment_expression** `nid.uID = 0`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L195) **assignment_expression** `nid.hWnd = hDlg`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L196) **call_expression** `Shell_NotifyIcon(NIM_DELETE, &nid)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L197) **call_expression** `ShowWindow(hDlg, SW_SHOW)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L198) **return_statement** `return;`

### cmdHideWindow — [L201–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L201-L215)

`void cmdHideWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L204) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L204) **sizeof_expression** `sizeof(nid)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L205) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L205) **sizeof_expression** `sizeof(nid)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L206) **assignment_expression** `nid.uID = 0`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L207) **assignment_expression** `nid.hWnd = hDlg`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L208) **assignment_expression** `nid.uFlags = NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L208) **binary_expression** `NIF_ICON \| NIF_TIP`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L208) **binary_expression** `NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L209) **assignment_expression** `nid.hIcon = LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_SESSIONSERVER))`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L209) **call_expression** `LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_SESSIONSERVER))`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L209) **call_expression** `MAKEINTRESOURCE(IDI_SESSIONSERVER)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L210) **call_expression** `lstrcpy(nid.szTip, "<string>")`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L211) **assignment_expression** `nid.uCallbackMessage = WM_TRAY_NOTIFICATION`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L212) **call_expression** `Shell_NotifyIcon(NIM_ADD, &nid)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L213) **call_expression** `ShowWindow(hDlg, SW_HIDE)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L214) **return_statement** `return;`

### cmdPopupMenu — [L217–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L217-L232)

`void cmdPopupMenu(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L222) **assignment_expression** `hMenu = LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L222) **call_expression** `LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L222) **call_expression** `MAKEINTRESOURCE(IDR_POPMENU)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L223) **assignment_expression** `hPopupMenu = GetSubMenu(hMenu,0)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L223) **call_expression** `GetSubMenu(hMenu,0)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L224) **call_expression** `GetCursorPos(&pt)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L225) **call_expression** `SetForegroundWindow(hDlg)`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L226) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L226) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON`
- [L226–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L226-L227) **call_expression** `TrackPopupMenu(hPopupMenu,TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON, pt.x, pt.y, 0, hDlg, NULL)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L228) **call_expression** `SetForegroundWindow(hDlg)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L229) **call_expression** `DestroyMenu(hPopupMenu)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L230) **call_expression** `DestroyMenu(hMenu)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L231) **return_statement** `return;`

### MainDlgProc — [L234–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L234-L357)

`BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L236) **assignment_expression** `g_hWindow = hDlg`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L238) **switch_statement** `switch(iMessage)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L240) **case_statement** `case WM_INITDIALOG`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L241) **call_expression** `initDialog(hDlg)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L242) **break_statement** `break;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L244) **case_statement** `case RAN_MSG_START`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L245) **call_expression** `cmdStartOrStop(hDlg)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L246) **break_statement** `break;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L248) **case_statement** `case RAN_MSG_STOP`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L249) **call_expression** `cmdStartOrStop(hDlg)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L250) **break_statement** `break;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L252) **case_statement** `case RAN_MSG_EXIT`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L253) **call_expression** `cmdExit(hDlg)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L254) **call_expression** `EndDialog(hDlg, 0)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L255) **break_statement** `break;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L257) **case_statement** `case WM_TIMER`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L258) **binary_expression** `SERVER_CONTROLLER::bInit == false`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L258) **if_statement** `if (SERVER_CONTROLLER::bInit == false)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L260) **binary_expression** `wParam == SERVER_CONTROLLER_TIMER_ID`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L260) **if_statement** `if (wParam == SERVER_CONTROLLER_TIMER_ID)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L262) **call_expression** `::KillTimer(hDlg, SERVER_CONTROLLER_TIMER_ID)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L263) **call_expression** `executeCmdParameter(hDlg)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L265) **assignment_expression** `SERVER_CONTROLLER::bInit = true`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L267) **break_statement** `break;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L268) **case_statement** `case WM_INITMENUPOPUP`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L269) **binary_expression** `g_pServer != NULL`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L269) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L269) **call_expression** `g_pServer->IsRunning()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L269) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L270) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L270) **call_expression** `HMENU(wParam)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L270) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L271) **binary_expression** `MF_BYCOMMAND \| MF_ENABLED`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L271) **call_expression** `HMENU(wParam)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L271) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_ENABLED, IDC_BTN_PAUSE, "<string>")`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L273) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L273) **call_expression** `HMENU(wParam)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L273) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L274) **binary_expression** `MF_BYCOMMAND \| MF_GRAYED`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L274) **call_expression** `HMENU(wParam)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L274) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_GRAYED, IDC_BTN_PAUSE, "<string>")`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L276) **break_statement** `break;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L277) **case_statement** `case WM_SYSCOMMAND`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L278) **call_expression** `LOWORD(wParam)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L278) **switch_statement** `switch(LOWORD(wParam))`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L280) **case_statement** `case SC_CLOSE`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L281) **call_expression** `cmdHideWindow(hDlg)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L282) **return_statement** `return TRUE;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L284) **break_statement** `break;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L285) **case_statement** `case WM_TRAY_NOTIFICATION`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L286) **switch_statement** `switch(lParam)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L288) **case_statement** `case WM_LBUTTONUP`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L289) **call_expression** `cmdShowWindow(hDlg)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L290) **return_statement** `return TRUE;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L291) **case_statement** `case WM_RBUTTONUP`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L292) **call_expression** `cmdPopupMenu(hDlg)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L293) **return_statement** `return TRUE;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L295) **return_statement** `return FALSE;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L296) **case_statement** `case WM_COMMAND`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L297) **call_expression** `LOWORD(wParam)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L297) **switch_statement** `switch (LOWORD(wParam))`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L299) **case_statement** `case IDC_BTN_EXECUTE`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L300) **call_expression** `executeCommand(hDlg)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L301) **return_statement** `return TRUE;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L303) **case_statement** `case IDC_BTN_STOP`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L304) **call_expression** `cmdStartOrStop(hDlg)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L305) **call_expression** `setFirstFocus(hDlg)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L306) **return_statement** `return TRUE;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L308) **case_statement** `case IDC_BTN_PAUSE`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L309) **call_expression** `cmdPause(hDlg)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L310) **call_expression** `setFirstFocus(hDlg)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L311) **return_statement** `return TRUE;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L313) **case_statement** `case IDC_CLOSE`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L314) **binary_expression** `MB_YESNO \| MB_ICONWARNING`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L314) **binary_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L314) **call_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L314) **if_statement** `if( MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L315) **call_expression** `cmdExit(hDlg)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L316) **call_expression** `EndDialog(hDlg,0)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L318) **return_statement** `return TRUE;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L320) **case_statement** `case IDC_OPEN`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L321) **call_expression** `cmdShowWindow(hDlg)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L322) **return_statement** `return TRUE;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L324) **case_statement** `case IDC_EDITCONSOLE`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L325) **call_expression** `HIWORD(wParam)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L325) **switch_statement** `switch (HIWORD(wParam))`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L327) **case_statement** `case EN_MAXTEXT`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L328) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L328) **cast_expression** `(HWND)lParam`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L329) **break_statement** `break;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L331) **return_statement** `return TRUE;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L332) **break_statement** `break;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L334) **case_statement** `case IDC_EDITCONSOLE_INFO`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L335) **call_expression** `HIWORD(wParam)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L335) **switch_statement** `switch (HIWORD(wParam))`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L337) **case_statement** `case EN_MAXTEXT`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L338) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L338) **cast_expression** `(HWND)lParam`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L339) **break_statement** `break;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L341) **return_statement** `return TRUE;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L342) **break_statement** `break;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L344) **case_statement** `case IDC_EDITCONSOLE_STATS`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L345) **call_expression** `HIWORD(wParam)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L345) **switch_statement** `switch (HIWORD(wParam))`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L347) **case_statement** `case EN_MAXTEXT`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L348) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L348) **cast_expression** `(HWND)lParam`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L349) **break_statement** `break;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L351) **return_statement** `return TRUE;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L352) **break_statement** `break;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L354) **return_statement** `return FALSE;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L356) **return_statement** `return FALSE;`

## Call-name cross-reference candidates
- [`AfxWinInit`](../../symbols/f6.md#sym-f68bbd065177ad6dc7713ca54895a305a392477d): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L31)
- [`ClearSeparator`](../../symbols/a5.md#sym-a5694eaa5fa314a654b9215724a4a9f083638e59): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L39)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L229), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L230)
- [`DialogBox`](../../symbols/62.md#sym-62f49108255cda60558e159ac9738e1d6d6c9c8a): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L70)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L86), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L97), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L104), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L112), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L127), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L135), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L153), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L155)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L254), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L316)
- [`ExecuteCommand`](../../symbols/d9.md#sym-d9a61d93e9f98eca41a3e6d70ef9cf343313a761): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L170)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L50)
- [`GetCommandLine`](../../symbols/27.md#sym-27f3321f28e21eae88dda588cac4f39f5ff42e5b): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L48)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L224)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L85), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L91), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L96), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L103), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L111), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L126), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L134), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L152), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L154), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L184)
- [`GetDlgItemText`](../../symbols/51.md#sym-515e049373e40e38b5c0d43f6c068a144ea28bea): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L169)
- [`GetModuleHandle`](../../symbols/47.md#sym-479792408c3521d13fffa6dce099ef67d37644a4): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L25)
- [`GetStatus`](../../symbols/55.md#sym-5575be3876a35616f2ed778ac0b73ebe184bae5b): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L121), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L129)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L223)
- [`HIWORD`](../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L325), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L335), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L345)
- [`HMENU`](../../symbols/61.md#sym-614c70a345334ab0101217774ef8d888d834035b): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L270), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L271), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L273), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L274)
- [`IsRunning`](../../symbols/5c.md#sym-5c7c00d73e62f551a11c989c8ca9606dd71d77e9): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L78), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L269)
- [`KillTimer`](../../symbols/1c.md#sym-1cc274147508fd1f0d0b7335ba5408931bba7c5f): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L262)
- [`LOWORD`](../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L278), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L297)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L209)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L222)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L70), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L209), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L222)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L27), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L314)
- [`ModifyMenu`](../../symbols/7b.md#sym-7b2bae51a755b4244081bd19679d481f2045256d): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L270), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L271), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L273), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L274)
- [`Pause`](../../symbols/78.md#sym-781961bc81c25697841ecce5d4d9dad9f6b261c6): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L123)
- [`RegisterSeparator`](../../symbols/4c.md#sym-4c09598415b1e47b07f44527a18d382d7024e957): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L41)
- [`Resume`](../../symbols/b3.md#sym-b3bd0b5a70497bec4a02b7eb1cb0d4f37eb71a2a): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L131)
- [`SetDlgItemText`](../../symbols/5e.md#sym-5e5b51d21ed52a25d56448c48e6724ebd2ccaf10): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L82), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L95), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L124), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L132)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L185)
- [`SetForegroundWindow`](../../symbols/fd.md#sym-fd69cd835cb196d4c9db779b200349ed5c27eae0): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L225), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L228)
- [`SetTimer`](../../symbols/80.md#sym-80438845b1fe34690333b032c11e762cc883bba8): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L158)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L328), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L338), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L348)
- [`Shell_NotifyIcon`](../../symbols/12.md#sym-121c15c0eb5229ce4ce75e9264084bd99b378a1b): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L196), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L212)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L197), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L213)
- [`Start`](../../symbols/95.md#sym-952f375412e89ff213a8aca383d18e5691354347): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L92)
- [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L80), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L108), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L144)
- [`StringSeparate`](../../symbols/46.md#sym-468af8bdbf531a43ff214acc4d36bc7cc4b8ef69): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L44)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L226)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L192), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L204)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L31)
- [`checkCmdParameter`](../../symbols/0b.md#sym-0bdfd5d212a427448acae127e9cfdfca208a0711): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L35)
- [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L253), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L315)
- [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d): [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L281)
- [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L309)
- [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8): [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L292)
- [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad): [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L289), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L321)
- [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L178), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L245), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L249), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L304)
- [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L263)
- [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L300)
- [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L241)
- [`lstrcpy`](../../symbols/b8.md#sym-b8afaa105ed95b44ed379dccfdf5f0a886f76749): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L210)
- [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L156), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L305), [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L310)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L31)

## Lexical fallback (review macro or parser coverage)
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L89) `else`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L106) `else`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L272) `}else{`

## Parser issue locations
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L20) ERROR
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/ServerSession.cpp#L234) ERROR
