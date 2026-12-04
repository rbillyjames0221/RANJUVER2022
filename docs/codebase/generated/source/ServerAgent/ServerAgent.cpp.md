# RanSource/ServerAgent/ServerAgent.cpp

Source: [RanSource/ServerAgent/ServerAgent.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp)

- Encoding: `utf-8-sig`; lines: 379
- Parsed function definitions: 12; syntax errors: 2
- Project membership: [RanSource/ServerAgent/ServerAgent.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L1) `stdafx.h` — relative-exact: [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L3) `resource.h` — relative-casefold: [RanSource/ServerAgent/Resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/Resource.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L4) `ServerAgent.h` — relative-exact: [RanSource/ServerAgent/ServerAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L5) `s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L6) `gassert.h` — basename-candidate: [RanSource/Lib_Engine/Common/gassert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gassert.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L7) `GLogicData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLogicData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLogicData.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L8) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L9) `ServerControllerMsgDefine.h` — basename-candidate: [RanSource/Lib_Network/ServerControllerMsgDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L10) `MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L11) `StringUtils.h` — basename-candidate: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)

## Types, fields, declarations, enumerators and macros
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L14-L15) **preproc_def** `#define new DEBUG_NEW`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L17-L18) **preproc_def** `#define MAX_LOADSTRING 100`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L19) **declaration** `CWinApp theApp;`

## Conditional compilation and directives
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L13) `#ifdef _DEBUG`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L14) `#define new DEBUG_NEW`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L15) `#endif`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L17) `#define MAX_LOADSTRING 100`

## Function list
- [L21–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L21-L72) `int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)` → [`WinMain`](../../symbols/9b.md#sym-9b7a0d85d2a40e12fc23ce908df2e6ffc8d7baaa)
- [L74–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L74-L80) `void executeCmdParameter(HWND hDlg)` → [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b)
- [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L82-L86) `void setFirstFocus(HWND hDlg)` → [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c)
- [L88–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L88-L103) `void initDialog(HWND hDlg)` → [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98)
- [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L105-L113) `void executeCommand(HWND hDlg)` → [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b)
- [L115–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L115-L123) `void cmdExit(HWND hDlg)` → [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2)
- [L125–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L125-L146) `void cmdPause(HWND hDlg)` → [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32)
- [L148–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L148-L188) `void cmdStartOrStop(HWND hDlg)` → [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411)
- [L190–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L190-L201) `void cmdShowWindow(HWND hDlg)` → [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad)
- [L203–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L203-L220) `void cmdHideWindow(HWND hDlg)` → [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d)
- [L222–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L222-L238) `void cmdPopupMenu(HWND hDlg)` → [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8)
- [L241–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L241-L379) `BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)` → [`MainDlgProc`](../../symbols/6b.md#sym-6b5e1b8604c503255657cb0e5f3b31323e873a99)

### WinMain — [L21–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L21-L72)

`int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26) **call_expression** `::GetCommandLine()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26) **call_expression** `::GetModuleHandle(NULL)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26) **call_expression** `AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26) **if_statement** `if (!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0))`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26) **unary_expression** `!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L28) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L29) **return_statement** `return 1;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L32) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L32) **call_expression** `_T("<string>")`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L32) **call_expression** `std::string(_T("<string>"))`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L33) **assignment_expression** `g_hInst = hInstance`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L34) **assignment_expression** `g_pServer = NULL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L35) **call_expression** `SERVER_CONTROLLER::checkCmdParameter(lpCmdLine)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L37) **init_declarator** `StrCmdLine = lpCmdLine`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L39) **call_expression** `STRUTIL::ClearSeparator ()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L40) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L41) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L44) **call_expression** `STRUTIL::StringSeparate ( StrCmdLine, strCmdArray )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L46) **init_declarator** `bRCC = FALSE`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L48) **binary_expression** `i<strCmdArray.GetCount()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L48) **call_expression** `strCmdArray.GetCount()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L48) **for_statement** `for ( int i=0; i<strCmdArray.GetCount(); i++ )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L48) **init_declarator** `i=0`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L48) **update_expression** `i++`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L50) **call_expression** `strCmdArray.GetAt(i)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L50) **init_declarator** `strTemp = strCmdArray.GetAt(i)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L52) **binary_expression** `strTemp == "<string>"`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L52) **binary_expression** `strTemp == "<string>" \|\| strTemp == "<string>"`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L52) **if_statement** `if ( strTemp == "<string>" \|\| strTemp == "<string>" )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L54) **assignment_expression** `bRCC = TRUE`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L59) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L60) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = FALSE`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L61) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = FALSE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L63) **if_statement** `if ( bRCC )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L65) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L66) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = TRUE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L67) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = TRUE`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L70) **call_expression** `DialogBox(g_hInst, MAKEINTRESOURCE(IDD_MAIN_DIALOG), HWND_DESKTOP, MainDlgProc)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L70) **call_expression** `MAKEINTRESOURCE(IDD_MAIN_DIALOG)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L71) **return_statement** `return 0;`

### executeCmdParameter — [L74–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L74-L80)

`void executeCmdParameter(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L76) **if_statement** `if (SERVER_CONTROLLER::bStart)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L78) **call_expression** `cmdStartOrStop(hDlg)`

### setFirstFocus — [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L82-L86)

`void setFirstFocus(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L84) **call_expression** `GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L84) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L85) **call_expression** `SetFocus(pWnd)`

### initDialog — [L88–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L88-L103)

`void initDialog(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L90) **init_declarator** `pWnd = NULL`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L91) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L91) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L92) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L94) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L94) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L95) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L97) **call_expression** `setFirstFocus(hDlg)`
- [L99–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L99-L102) **call_expression** `::SetTimer(hDlg, SERVER_CONTROLLER_TIMER_ID, SERVER_CONTROLLER_TIMER_MILLISECOND, NULL)`

### executeCommand — [L105–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L105-L113)

`void executeCommand(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L107) **binary_expression** `g_pServer != NULL`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L107) **if_statement** `if (g_pServer != NULL)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L109) **init_declarator** `cExecText[100] = {0}`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L110) **call_expression** `GetDlgItemText(hDlg, IDC_EDIT_EXEC, cExecText, 100)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L111) **call_expression** `g_pServer->ExecuteCommand(cExecText)`

### cmdExit — [L115–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L115-L123)

`void cmdExit(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L117) **binary_expression** `g_pServer != NULL`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L117) **if_statement** `if (g_pServer != NULL)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L119) **call_expression** `g_pServer->Stop()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L120) **delete_expression** `delete g_pServer`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L121) **assignment_expression** `g_pServer = NULL`

### cmdPause — [L125–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L125-L146)

`void cmdPause(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L127) **binary_expression** `g_pServer != NULL`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L127) **if_statement** `if (g_pServer != NULL)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L129) **binary_expression** `g_pServer->GetStatus() == S_SERVER_RUNING`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L129) **call_expression** `g_pServer->GetStatus()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L129) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_RUNING)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L131) **call_expression** `g_pServer->Pause()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L132) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L134) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L134) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L135) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L137) **binary_expression** `g_pServer->GetStatus() == S_SERVER_PAUSE`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L137) **call_expression** `g_pServer->GetStatus()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L137) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_PAUSE)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L139) **call_expression** `g_pServer->Resume()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L140) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L142) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L142) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L143) **call_expression** `EnableWindow(pWnd, TRUE)`

### cmdStartOrStop — [L148–188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L148-L188)

`void cmdStartOrStop(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L150) **init_declarator** `nRetCode = 0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L152) **binary_expression** `g_pServer != NULL`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L152) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L152) **call_expression** `g_pServer->IsRunning()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L152) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L154) **assignment_expression** `nRetCode = g_pServer->Stop()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L154) **call_expression** `g_pServer->Stop()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L155) **binary_expression** `nRetCode == NET_OK`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L155) **if_statement** `if ( nRetCode == NET_OK )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L156) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L157) **delete_expression** `delete g_pServer`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L158) **assignment_expression** `g_pServer = NULL`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L159) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L159) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L160) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L164) **assignment_expression** `g_pServer = new CAgentServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L164) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L164) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L164) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L164) **new_expression** `new CAgentServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L165) **assignment_expression** `nRetCode = g_pServer->Start()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L165) **call_expression** `g_pServer->Start()`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L166) **binary_expression** `nRetCode == NET_OK`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L166) **if_statement** `if ( nRetCode == NET_OK )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L168) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L169) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L169) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L170) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L172) **binary_expression** `nRetCode == NET_CFG_LOADERROR`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L172) **if_statement** `if( nRetCode == NET_CFG_LOADERROR )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L174) **delete_expression** `delete g_pServer`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L175) **assignment_expression** `g_pServer = NULL`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L176) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L176) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L177) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L181) **call_expression** `g_pServer->Stop()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L182) **delete_expression** `delete g_pServer`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L183) **assignment_expression** `g_pServer = NULL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L184) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L184) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L185) **call_expression** `EnableWindow(pWnd, FALSE)`

### cmdShowWindow — [L190–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L190-L201)

`void cmdShowWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L193) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L193) **sizeof_expression** `sizeof(nid)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L194) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L194) **sizeof_expression** `sizeof(nid)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L195) **assignment_expression** `nid.uID = 0`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L196) **assignment_expression** `nid.hWnd = hDlg`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L197) **call_expression** `Shell_NotifyIcon(NIM_DELETE, &nid)`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L198) **call_expression** `ShowWindow(hDlg, SW_SHOW)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L200) **return_statement** `return;`

### cmdHideWindow — [L203–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L203-L220)

`void cmdHideWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L207) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L207) **sizeof_expression** `sizeof(nid)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L208) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L208) **sizeof_expression** `sizeof(nid)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L209) **assignment_expression** `nid.uID = 0`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L210) **assignment_expression** `nid.hWnd = hDlg`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L212) **assignment_expression** `nid.uFlags = NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L212) **binary_expression** `NIF_ICON \| NIF_TIP`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L212) **binary_expression** `NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L213) **assignment_expression** `nid.hIcon = LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_AGENTSERVER))`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L213) **call_expression** `LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_AGENTSERVER))`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L213) **call_expression** `MAKEINTRESOURCE(IDI_AGENTSERVER)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L214) **call_expression** `lstrcpy(nid.szTip, "<string>")`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L215) **assignment_expression** `nid.uCallbackMessage = WM_TRAY_NOTIFICATION`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L216) **call_expression** `Shell_NotifyIcon(NIM_ADD, &nid)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L217) **call_expression** `ShowWindow(hDlg, SW_HIDE)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L219) **return_statement** `return;`

### cmdPopupMenu — [L222–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L222-L238)

`void cmdPopupMenu(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L227) **assignment_expression** `hMenu = LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L227) **call_expression** `LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L227) **call_expression** `MAKEINTRESOURCE(IDR_POPMENU)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L228) **assignment_expression** `hPopupMenu = GetSubMenu(hMenu,0)`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L228) **call_expression** `GetSubMenu(hMenu,0)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L229) **call_expression** `GetCursorPos(&pt)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L230) **call_expression** `SetForegroundWindow(hDlg)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L231) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L231) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON`
- [L231–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L231-L232) **call_expression** `TrackPopupMenu(hPopupMenu,TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON, pt.x, pt.y, 0, hDlg, NULL)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L233) **call_expression** `SetForegroundWindow(hDlg)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L234) **call_expression** `DestroyMenu(hPopupMenu)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L235) **call_expression** `DestroyMenu(hMenu)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L237) **return_statement** `return;`

### MainDlgProc — [L241–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L241-L379)

`BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L243) **init_declarator** `nRetCode = 0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L244) **assignment_expression** `g_hWindow = hDlg`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L247) **switch_statement** `switch (iMessage)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L249) **case_statement** `case WM_INITDIALOG`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L250) **call_expression** `initDialog(hDlg)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L251) **break_statement** `break;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L253) **case_statement** `case RAN_MSG_START`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L254) **call_expression** `cmdStartOrStop(hDlg)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L255) **break_statement** `break;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L257) **case_statement** `case RAN_MSG_STOP`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L258) **call_expression** `cmdStartOrStop(hDlg)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L259) **break_statement** `break;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L261) **case_statement** `case RAN_MSG_EXIT`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L262) **call_expression** `cmdExit(hDlg)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L263) **call_expression** `EndDialog(hDlg, 0)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L264) **break_statement** `break;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L266) **case_statement** `case WM_TIMER`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L267) **binary_expression** `SERVER_CONTROLLER::bInit == false`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L267) **if_statement** `if (SERVER_CONTROLLER::bInit == false)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L269) **binary_expression** `wParam == SERVER_CONTROLLER_TIMER_ID`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L269) **if_statement** `if (wParam == SERVER_CONTROLLER_TIMER_ID)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L271) **call_expression** `::KillTimer(hDlg, SERVER_CONTROLLER_TIMER_ID)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L272) **call_expression** `executeCmdParameter(hDlg)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L274) **assignment_expression** `SERVER_CONTROLLER::bInit = true`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L276) **break_statement** `break;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L277) **case_statement** `case WM_INITMENUPOPUP`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L278) **binary_expression** `g_pServer != NULL`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L278) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L278) **call_expression** `g_pServer->IsRunning()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L278) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L279) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L279) **call_expression** `HMENU(wParam)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L279) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L280) **binary_expression** `MF_BYCOMMAND \| MF_ENABLED`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L280) **call_expression** `HMENU(wParam)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L280) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_ENABLED, IDC_BTN_PAUSE, "<string>")`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L282) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L282) **call_expression** `HMENU(wParam)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L282) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L283) **binary_expression** `MF_BYCOMMAND \| MF_GRAYED`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L283) **call_expression** `HMENU(wParam)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L283) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_GRAYED, IDC_BTN_PAUSE, "<string>")`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L285) **break_statement** `break;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L286) **case_statement** `case WM_SYSCOMMAND`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L287) **call_expression** `LOWORD(wParam)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L287) **switch_statement** `switch(LOWORD(wParam))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L289) **case_statement** `case SC_CLOSE`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L290) **call_expression** `cmdHideWindow(hDlg)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L291) **return_statement** `return TRUE;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L293) **break_statement** `break;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L294) **case_statement** `case WM_TRAY_NOTIFICATION`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L295) **switch_statement** `switch(lParam)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L297) **case_statement** `case WM_LBUTTONUP`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L298) **call_expression** `cmdShowWindow(hDlg)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L299) **return_statement** `return TRUE;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L300) **case_statement** `case WM_RBUTTONUP`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L301) **call_expression** `cmdPopupMenu(hDlg)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L302) **return_statement** `return TRUE;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L304) **return_statement** `return FALSE;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L305) **case_statement** `case WM_COMMAND`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L306) **call_expression** `LOWORD(wParam)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L306) **switch_statement** `switch (LOWORD(wParam))`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L308) **case_statement** `case IDC_BTN_EXECUTE`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L309) **call_expression** `executeCommand(hDlg)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L310) **return_statement** `return TRUE;`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L312) **case_statement** `case IDC_BTN_STOP`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L313) **call_expression** `cmdStartOrStop(hDlg)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L314) **call_expression** `setFirstFocus(hDlg)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L315) **return_statement** `return TRUE;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L317) **case_statement** `case IDC_BTN_PAUSE`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L318) **call_expression** `cmdPause(hDlg)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L319) **call_expression** `setFirstFocus(hDlg)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L320) **return_statement** `return TRUE;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L322) **case_statement** `case IDC_CLOSE`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L323) **binary_expression** `MB_YESNO \| MB_ICONWARNING`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L323) **binary_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L323) **call_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L323) **if_statement** `if( MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L324) **call_expression** `cmdExit(hDlg)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L325) **call_expression** `EndDialog(hDlg,0)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L327) **return_statement** `return TRUE;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L329) **case_statement** `case IDC_OPEN`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L330) **call_expression** `cmdShowWindow(hDlg)`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L331) **return_statement** `return TRUE;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L333) **case_statement** `case IDC_BTN_CONNECT_SESSION`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L334) **binary_expression** `g_pServer != NULL`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L334) **if_statement** `if ( (g_pServer != NULL) && (g_pServer->IsRunning()) )`
- [L334–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L334-L335) **binary_expression** `(g_pServer != NULL) && (g_pServer->IsRunning())`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L335) **call_expression** `g_pServer->IsRunning()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L337) **call_expression** `g_pServer->SessionConnectSndSvrInfo()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L339) **return_statement** `return TRUE;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L341) **case_statement** `case IDC_BTN_CONNECT_FIELD`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L342) **binary_expression** `g_pServer != NULL`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L342) **if_statement** `if ( (g_pServer != NULL) && (g_pServer->IsRunning()) )`
- [L342–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L342-L343) **binary_expression** `(g_pServer != NULL) && (g_pServer->IsRunning())`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L343) **call_expression** `g_pServer->IsRunning()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L345) **call_expression** `g_pServer->FieldConnectAll()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L347) **return_statement** `return TRUE;`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L349) **case_statement** `case IDC_EDITCONSOLE`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L350) **call_expression** `HIWORD(wParam)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L350) **switch_statement** `switch (HIWORD(wParam))`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L352) **case_statement** `case EN_MAXTEXT`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L353) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L353) **cast_expression** `(HWND)lParam`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L354) **break_statement** `break;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L356) **return_statement** `return TRUE;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L358) **case_statement** `case IDC_EDITCONSOLE_INFO`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L359) **call_expression** `HIWORD(wParam)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L359) **switch_statement** `switch (HIWORD(wParam))`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L361) **case_statement** `case EN_MAXTEXT`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L362) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L362) **cast_expression** `(HWND)lParam`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L363) **break_statement** `break;`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L365) **return_statement** `return TRUE;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L367) **case_statement** `case IDC_EDITCONSOLE_STATS`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L368) **call_expression** `HIWORD(wParam)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L368) **switch_statement** `switch (HIWORD(wParam))`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L370) **case_statement** `case EN_MAXTEXT`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L371) **call_expression** `SetWindowText((HWND)lParam, "<string>")`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L371) **cast_expression** `(HWND)lParam`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L372) **break_statement** `break;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L374) **return_statement** `return TRUE;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L376) **return_statement** `return FALSE;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L378) **return_statement** `return FALSE;`

## Call-name cross-reference candidates
- [`AfxWinInit`](../../symbols/f6.md#sym-f68bbd065177ad6dc7713ca54895a305a392477d): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L32)
- [`ClearSeparator`](../../symbols/a5.md#sym-a5694eaa5fa314a654b9215724a4a9f083638e59): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L39)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L234), [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L235)
- [`DialogBox`](../../symbols/62.md#sym-62f49108255cda60558e159ac9738e1d6d6c9c8a): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L70)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L92), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L95), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L135), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L143), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L160), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L170), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L177), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L185)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L263), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L325)
- [`ExecuteCommand`](../../symbols/d9.md#sym-d9a61d93e9f98eca41a3e6d70ef9cf343313a761): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L111)
- [`FieldConnectAll`](../../symbols/41.md#sym-41633b18f4e0229804582e048c6b39df1f3da1f9): [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L345)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L50)
- [`GetCommandLine`](../../symbols/27.md#sym-27f3321f28e21eae88dda588cac4f39f5ff42e5b): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L48)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L229)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L84), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L91), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L94), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L134), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L142), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L159), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L164), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L169), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L176), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L184)
- [`GetDlgItemText`](../../symbols/51.md#sym-515e049373e40e38b5c0d43f6c068a144ea28bea): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L110)
- [`GetModuleHandle`](../../symbols/47.md#sym-479792408c3521d13fffa6dce099ef67d37644a4): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L26)
- [`GetStatus`](../../symbols/55.md#sym-5575be3876a35616f2ed778ac0b73ebe184bae5b): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L129), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L137)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L228)
- [`HIWORD`](../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L350), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L359), [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L368)
- [`HMENU`](../../symbols/61.md#sym-614c70a345334ab0101217774ef8d888d834035b): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L279), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L280), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L282), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L283)
- [`IsRunning`](../../symbols/5c.md#sym-5c7c00d73e62f551a11c989c8ca9606dd71d77e9): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L152), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L278), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L335), [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L343)
- [`KillTimer`](../../symbols/1c.md#sym-1cc274147508fd1f0d0b7335ba5408931bba7c5f): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L271)
- [`LOWORD`](../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L287), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L306)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L213)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L227)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L70), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L213), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L227)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L28), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L323)
- [`ModifyMenu`](../../symbols/7b.md#sym-7b2bae51a755b4244081bd19679d481f2045256d): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L279), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L280), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L282), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L283)
- [`Pause`](../../symbols/78.md#sym-781961bc81c25697841ecce5d4d9dad9f6b261c6): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L131)
- [`RegisterSeparator`](../../symbols/4c.md#sym-4c09598415b1e47b07f44527a18d382d7024e957): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L41)
- [`Resume`](../../symbols/b3.md#sym-b3bd0b5a70497bec4a02b7eb1cb0d4f37eb71a2a): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L139)
- [`SessionConnectSndSvrInfo`](../../symbols/ff.md#sym-ff2247a62ec0efaf0fcf0701d333384ca90050a4): [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L337)
- [`SetDlgItemText`](../../symbols/5e.md#sym-5e5b51d21ed52a25d56448c48e6724ebd2ccaf10): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L132), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L140), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L156), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L168)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L85)
- [`SetForegroundWindow`](../../symbols/fd.md#sym-fd69cd835cb196d4c9db779b200349ed5c27eae0): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L230), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L233)
- [`SetTimer`](../../symbols/80.md#sym-80438845b1fe34690333b032c11e762cc883bba8): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L99)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L353), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L362), [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L371)
- [`Shell_NotifyIcon`](../../symbols/12.md#sym-121c15c0eb5229ce4ce75e9264084bd99b378a1b): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L197), [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L216)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L198), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L217)
- [`Start`](../../symbols/95.md#sym-952f375412e89ff213a8aca383d18e5691354347): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L165)
- [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L119), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L154), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L181)
- [`StringSeparate`](../../symbols/46.md#sym-468af8bdbf531a43ff214acc4d36bc7cc4b8ef69): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L44)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L231)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L193), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L207)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L32)
- [`checkCmdParameter`](../../symbols/0b.md#sym-0bdfd5d212a427448acae127e9cfdfca208a0711): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L35)
- [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L262), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L324)
- [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L290)
- [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32): [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L318)
- [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8): [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L301)
- [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad): [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L298), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L330)
- [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L78), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L254), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L258), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L313)
- [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L272)
- [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L309)
- [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98): [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L250)
- [`lstrcpy`](../../symbols/b8.md#sym-b8afaa105ed95b44ed379dccfdf5f0a886f76749): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L214)
- [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L97), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L314), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L319)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L32)

## Lexical fallback (review macro or parser coverage)
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L162) `else`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L179) `else`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L281) `}else{`

## Parser issue locations
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L21) ERROR
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/ServerAgent.cpp#L241) ERROR
