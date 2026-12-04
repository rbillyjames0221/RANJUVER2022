# RanSource/ServerLogin/ServerLogin.cpp

Source: [RanSource/ServerLogin/ServerLogin.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp)

- Encoding: `utf-8-sig`; lines: 434
- Parsed function definitions: 14; syntax errors: 2
- Project membership: [RanSource/ServerLogin/ServerLogin.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L1) `stdafx.h` — relative-exact: [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L2) `resource.h` — relative-casefold: [RanSource/ServerLogin/Resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/Resource.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L3) `s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L4) `CheckOrder.h` — relative-exact: [RanSource/ServerLogin/CheckOrder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/CheckOrder.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L5) `ServerLogin.h` — relative-exact: [RanSource/ServerLogin/ServerLogin.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L6) `ServerControllerMsgDefine.h` — basename-candidate: [RanSource/Lib_Network/ServerControllerMsgDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L7) `MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L8) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L9) `StringUtils.h` — basename-candidate: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L15-L16) **preproc_def** `#define MAX_LOADSTRING 100`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L17) **declaration** `HINSTANCE g_hInst = NULL;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L18) **declaration** `HWND g_hWnd = NULL;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L20) **declaration** `HWND g_hEditBox = NULL;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L21) **declaration** `HWND g_hWindow = NULL;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L22) **declaration** `bool g_bConnect = false;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L24) **declaration** `CLoginServer* g_pServer = NULL;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L26) **declaration** `CWinApp theApp;`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L13) `#endif`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L15) `#define MAX_LOADSTRING 100`

## Function list
- [L28–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L28-L80) `int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)` → [`WinMain`](../../symbols/9b.md#sym-9b7a0d85d2a40e12fc23ce908df2e6ffc8d7baaa)
- [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L82-L86) `void setFirstFocus(HWND hDlg)` → [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c)
- [L88–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L88-L94) `void executeCmdParameter(HWND hDlg)` → [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b)
- [L96–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L96-L144) `void cmdStartOrStop(HWND hDlg)` → [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411)
- [L146–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L146-L163) `void initDialog(HWND hDlg)` → [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98)
- [L165–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L165-L173) `void executeCommand(HWND hDlg)` → [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b)
- [L175–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L175-L196) `void cmdPause(HWND hDlg)` → [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32)
- [L198–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L198-L206) `void cmdExit(HWND hDlg)` → [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2)
- [L208–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L208-L223) `void cmdCheck(HWND hDlg)` → [`cmdCheck`](../../symbols/6f.md#sym-6f7a23a0a7b407b2476e9f177eb445d2aa9c4706)
- [L225–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L225-L236) `void cmdVersion(HWND hDlg)` → [`cmdVersion`](../../symbols/e7.md#sym-e70768c03ec1e5fcc5b3bf40c6ade1d0bb9b02e1)
- [L238–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L238-L247) `void cmdShowWindow(HWND hDlg)` → [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad)
- [L249–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L249-L262) `void cmdHideWindow(HWND hDlg)` → [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d)
- [L264–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L264-L278) `void cmdPopupMenu(HWND hDlg)` → [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8)
- [L280–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L280-L434) `BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)` → [`MainDlgProc`](../../symbols/6b.md#sym-6b5e1b8604c503255657cb0e5f3b31323e873a99)

### WinMain — [L28–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L28-L80)

`int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33) **call_expression** `::GetCommandLine()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33) **call_expression** `::GetModuleHandle(NULL)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33) **call_expression** `AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33) **if_statement** `if (!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0))`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33) **unary_expression** `!AfxWinInit(::GetModuleHandle(NULL), NULL, ::GetCommandLine(), 0)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L35) **call_expression** `MessageBox( NULL, "<string>", "<string>", MB_OK )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L36) **return_statement** `return 1;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L39) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L39) **call_expression** `_T("<string>")`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L39) **call_expression** `std::string(_T("<string>"))`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L41) **assignment_expression** `g_hInst=hInstance`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L42) **assignment_expression** `g_pServer = NULL`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L43) **call_expression** `SERVER_CONTROLLER::checkCmdParameter(lpCmdLine)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L45) **init_declarator** `StrCmdLine = lpCmdLine`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L47) **call_expression** `STRUTIL::ClearSeparator ()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L48) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L49) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L52) **call_expression** `STRUTIL::StringSeparate ( StrCmdLine, strCmdArray )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L54) **init_declarator** `bRCC = FALSE`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L56) **binary_expression** `i<strCmdArray.GetCount()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L56) **call_expression** `strCmdArray.GetCount()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L56) **for_statement** `for ( int i=0; i<strCmdArray.GetCount(); i++ )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L56) **init_declarator** `i=0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L56) **update_expression** `i++`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L58) **call_expression** `strCmdArray.GetAt(i)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L58) **init_declarator** `strTemp = strCmdArray.GetAt(i)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L60) **binary_expression** `strTemp == "<string>"`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L60) **binary_expression** `strTemp == "<string>" \|\| strTemp == "<string>"`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L60) **if_statement** `if ( strTemp == "<string>" \|\| strTemp == "<string>" )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L62) **assignment_expression** `bRCC = TRUE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L67) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L68) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = FALSE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L69) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = FALSE`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L71) **if_statement** `if ( bRCC )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L73) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L74) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = TRUE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L75) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = TRUE`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L78) **call_expression** `DialogBox(g_hInst, MAKEINTRESOURCE(IDD_MAIN_DIALOG), HWND_DESKTOP, MainDlgProc)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L78) **call_expression** `MAKEINTRESOURCE(IDD_MAIN_DIALOG)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L79) **return_statement** `return 0;`

### setFirstFocus — [L82–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L82-L86)

`void setFirstFocus(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L84) **call_expression** `GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L84) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_EXECUTE)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L85) **call_expression** `SetFocus(pWnd)`

### executeCmdParameter — [L88–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L88-L94)

`void executeCmdParameter(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L90) **if_statement** `if (SERVER_CONTROLLER::bStart)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L92) **call_expression** `cmdStartOrStop(hDlg)`

### cmdStartOrStop — [L96–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L96-L144)

`void cmdStartOrStop(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L98) **init_declarator** `nRetCode = 0`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L99) **binary_expression** `g_pServer != NULL`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L99) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L99) **call_expression** `g_pServer->IsRunning()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L99) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L101) **assignment_expression** `nRetCode = g_pServer->Stop()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L101) **call_expression** `g_pServer->Stop()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L102) **binary_expression** `nRetCode == NET_OK`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L102) **if_statement** `if ( nRetCode == NET_OK )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L103) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L104) **delete_expression** `delete g_pServer`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L105) **assignment_expression** `g_pServer = NULL`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L106) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L106) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L107) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L111) **assignment_expression** `g_pServer = new CLoginServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L111) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L111) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L111) **call_expression** `GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L111) **new_expression** `new CLoginServer(hDlg, GetDlgItem(hDlg, IDC_EDITCONSOLE), GetDlgItem(hDlg, IDC_EDITCONSOLE_INFO), GetDlgItem(hDlg, IDC_EDITCONSOLE_STATS))`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L112) **assignment_expression** `nRetCode = g_pServer->Start()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L112) **call_expression** `g_pServer->Start()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L114) **binary_expression** `nRetCode == NET_OK`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L114) **if_statement** `if ( nRetCode == NET_OK )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L116) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_STOP, "<string>")`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L117) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L117) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L118) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L122) **call_expression** `_T("<string>")`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L122) **call_expression** `g_pServer->GetGameVersion()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L122) **call_expression** `strTemp.Format(_T("<string>"), g_pServer->GetGameVersion())`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L123) **call_expression** `SetDlgItemText(hDlg, IDC_EDIT_GAMEVERSION, strTemp)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L125) **call_expression** `_T("<string>")`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L125) **call_expression** `g_pServer->GetLauncherVersion()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L125) **call_expression** `strTemp.Format(_T("<string>"), g_pServer->GetLauncherVersion())`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L126) **call_expression** `SetDlgItemText(hDlg, IDC_EDIT_PATCHVERSION, strTemp)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L128) **binary_expression** `nRetCode == NET_CFG_LOADERROR`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L128) **if_statement** `if( nRetCode == NET_CFG_LOADERROR )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L130) **delete_expression** `delete g_pServer`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L131) **assignment_expression** `g_pServer = NULL`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L132) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L132) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L133) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L137) **call_expression** `g_pServer->Stop()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L138) **delete_expression** `delete g_pServer`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L139) **assignment_expression** `g_pServer = NULL`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L140) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L140) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L141) **call_expression** `EnableWindow(pWnd, FALSE)`

### initDialog — [L146–163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L146-L163)

`void initDialog(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L148) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L148) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L149) **call_expression** `EnableWindow(pWnd, TRUE)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L151) **assignment_expression** `pWnd = GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L151) **call_expression** `GetDlgItem(hDlg, IDC_BTN_PAUSE)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L152) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L154) **call_expression** `setFirstFocus(hDlg)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L157) **call_expression** `order_ctrl::init(hDlg)`
- [L159–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L159-L162) **call_expression** `::SetTimer(hDlg, SERVER_CONTROLLER_TIMER_ID, SERVER_CONTROLLER_TIMER_MILLISECOND, NULL)`

### executeCommand — [L165–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L165-L173)

`void executeCommand(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L167) **binary_expression** `g_pServer != NULL`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L167) **if_statement** `if (g_pServer != NULL)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L169) **init_declarator** `cExecText[100] = {0}`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L170) **call_expression** `GetDlgItemText(hDlg, IDC_EDIT_EXEC, cExecText, 100)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L171) **call_expression** `g_pServer->ExecuteCommand(cExecText)`

### cmdPause — [L175–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L175-L196)

`void cmdPause(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L177) **binary_expression** `g_pServer != NULL`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L177) **if_statement** `if (g_pServer != NULL)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L179) **binary_expression** `g_pServer->GetStatus() == S_SERVER_RUNING`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L179) **call_expression** `g_pServer->GetStatus()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L179) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_RUNING)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L181) **call_expression** `g_pServer->Pause()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L182) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L184) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L184) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L185) **call_expression** `EnableWindow(pWnd, FALSE)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L187) **binary_expression** `g_pServer->GetStatus() == S_SERVER_PAUSE`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L187) **call_expression** `g_pServer->GetStatus()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L187) **if_statement** `if (g_pServer->GetStatus() == S_SERVER_PAUSE)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L189) **call_expression** `g_pServer->Resume()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L190) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_PAUSE, "<string>")`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L192) **call_expression** `GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L192) **init_declarator** `pWnd = GetDlgItem(hDlg, IDC_BTN_STOP)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L193) **call_expression** `EnableWindow(pWnd, TRUE)`

### cmdExit — [L198–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L198-L206)

`void cmdExit(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L200) **binary_expression** `g_pServer != NULL`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L200) **if_statement** `if (g_pServer != NULL)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L202) **call_expression** `g_pServer->Stop()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L203) **delete_expression** `delete g_pServer`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L204) **assignment_expression** `g_pServer = NULL`

### cmdCheck — [L208–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L208-L223)

`void cmdCheck(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L210) **binary_expression** `g_pServer != NULL`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L210) **if_statement** `if (g_pServer != NULL)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L212) **call_expression** `g_pServer->GetInspection()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L212) **if_statement** `if (g_pServer->GetInspection())`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L214) **call_expression** `g_pServer->SetInspecting(FALSE)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L215) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_CHECK, _CHECK_TEXT )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L219) **call_expression** `g_pServer->SetInspecting(TRUE)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L220) **call_expression** `SetDlgItemText(hDlg, IDC_BTN_CHECK, _CHECK_END_TEXT )`

### cmdVersion — [L225–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L225-L236)

`void cmdVersion(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L227) **init_declarator** `szGameVersion[10] = {0}`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L228) **init_declarator** `szPatchVersion[10] = {0}`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L230) **binary_expression** `g_pServer != NULL`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L230) **if_statement** `if (g_pServer != NULL)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L232) **call_expression** `GetDlgItemText(hDlg, IDC_EDIT_GAMEVERSION, szGameVersion, 10)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L233) **call_expression** `GetDlgItemText(hDlg, IDC_EDIT_PATCHVERSION, szPatchVersion, 10)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L234) **call_expression** `atoi(szGameVersion)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L234) **call_expression** `atoi(szPatchVersion)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L234) **call_expression** `g_pServer->SetVersion(atoi(szGameVersion), atoi(szPatchVersion))`

### cmdShowWindow — [L238–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L238-L247)

`void cmdShowWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L241) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L241) **sizeof_expression** `sizeof(nid)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L242) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L242) **sizeof_expression** `sizeof(nid)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L243) **assignment_expression** `nid.uID = 0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L244) **assignment_expression** `nid.hWnd = hDlg`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L245) **call_expression** `Shell_NotifyIcon(NIM_DELETE, &nid)`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L246) **call_expression** `ShowWindow(hDlg, SW_SHOW)`

### cmdHideWindow — [L249–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L249-L262)

`void cmdHideWindow(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L252) **call_expression** `ZeroMemory(&nid, sizeof(nid))`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L252) **sizeof_expression** `sizeof(nid)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L253) **assignment_expression** `nid.cbSize = sizeof(nid)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L253) **sizeof_expression** `sizeof(nid)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L254) **assignment_expression** `nid.uID = 0`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L255) **assignment_expression** `nid.hWnd = hDlg`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L256) **assignment_expression** `nid.uFlags = NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L256) **binary_expression** `NIF_ICON \| NIF_TIP`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L256) **binary_expression** `NIF_ICON \| NIF_TIP \| NIF_MESSAGE`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L257) **assignment_expression** `nid.hIcon = LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_NET_LOGINSERVER))`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L257) **call_expression** `LoadIcon(g_hInst, MAKEINTRESOURCE(IDI_NET_LOGINSERVER))`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L257) **call_expression** `MAKEINTRESOURCE(IDI_NET_LOGINSERVER)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L258) **call_expression** `lstrcpy(nid.szTip, "<string>")`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L259) **assignment_expression** `nid.uCallbackMessage = WM_TRAY_NOTIFICATION`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L260) **call_expression** `Shell_NotifyIcon(NIM_ADD, &nid)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L261) **call_expression** `ShowWindow(hDlg, SW_HIDE)`

### cmdPopupMenu — [L264–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L264-L278)

`void cmdPopupMenu(HWND hDlg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L269) **assignment_expression** `hMenu = LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L269) **call_expression** `LoadMenu(g_hInst,MAKEINTRESOURCE(IDR_POPMENU))`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L269) **call_expression** `MAKEINTRESOURCE(IDR_POPMENU)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L270) **assignment_expression** `hPopupMenu = GetSubMenu(hMenu,0)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L270) **call_expression** `GetSubMenu(hMenu,0)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L271) **call_expression** `GetCursorPos(&pt)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L272) **call_expression** `SetForegroundWindow(hDlg)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L273) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L273) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON`
- [L273–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L273-L274) **call_expression** `TrackPopupMenu(hPopupMenu,TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_RIGHTBUTTON, pt.x, pt.y, 0, hDlg, NULL)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L275) **call_expression** `SetForegroundWindow(hDlg)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L276) **call_expression** `DestroyMenu(hPopupMenu)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L277) **call_expression** `DestroyMenu(hMenu)`

### MainDlgProc — [L280–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L280-L434)

`BOOL CALLBACK MainDlgProc(HWND hDlg,UINT iMessage,WPARAM wParam,LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L282) **assignment_expression** `g_hWindow = hDlg`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L284) **switch_statement** `switch (iMessage)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L286) **case_statement** `case WM_INITDIALOG`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L287) **call_expression** `initDialog(hDlg)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L288) **break_statement** `break;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L290) **case_statement** `case RAN_MSG_START`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L291) **call_expression** `cmdStartOrStop(hDlg)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L292) **break_statement** `break;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L294) **case_statement** `case RAN_MSG_STOP`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L295) **call_expression** `cmdStartOrStop(hDlg)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L296) **break_statement** `break;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L298) **case_statement** `case RAN_MSG_EXIT`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L299) **call_expression** `cmdExit(hDlg)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L300) **call_expression** `EndDialog(hDlg, 0)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L301) **break_statement** `break;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L303) **case_statement** `case WM_TIMER`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L305) **switch_statement** `switch ( wParam )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L307) **case_statement** `case order_ctrl::CO_TIMER`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L309) **call_expression** `order_ctrl::timer(hDlg)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L310) **break_statement** `break;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L313) **binary_expression** `SERVER_CONTROLLER::bInit == false`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L313) **if_statement** `if (SERVER_CONTROLLER::bInit == false)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L315) **binary_expression** `wParam == SERVER_CONTROLLER_TIMER_ID`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L315) **if_statement** `if (wParam == SERVER_CONTROLLER_TIMER_ID)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L317) **call_expression** `::KillTimer(hDlg, SERVER_CONTROLLER_TIMER_ID)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L318) **call_expression** `executeCmdParameter(hDlg)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L320) **assignment_expression** `SERVER_CONTROLLER::bInit = true`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L323) **break_statement** `break;`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L324) **case_statement** `case WM_INITMENUPOPUP`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L325) **binary_expression** `g_pServer != NULL`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L325) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L325) **call_expression** `g_pServer->IsRunning()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L325) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L326) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L326) **call_expression** `HMENU(wParam)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L326) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L327) **binary_expression** `MF_BYCOMMAND \| MF_ENABLED`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L327) **call_expression** `HMENU(wParam)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L327) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_ENABLED, IDC_BTN_PAUSE, "<string>")`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L329) **binary_expression** `MF_BYCOMMAND \| MF_STRING`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L329) **call_expression** `HMENU(wParam)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L329) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_STOP,MF_BYCOMMAND \| MF_STRING, IDC_BTN_STOP, "<string>")`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L330) **binary_expression** `MF_BYCOMMAND \| MF_GRAYED`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L330) **call_expression** `HMENU(wParam)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L330) **call_expression** `ModifyMenu(HMENU(wParam),IDC_BTN_PAUSE,MF_BYCOMMAND \| MF_GRAYED, IDC_BTN_PAUSE, "<string>")`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L332) **break_statement** `break;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L333) **case_statement** `case WM_SYSCOMMAND`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L334) **call_expression** `LOWORD(wParam)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L334) **switch_statement** `switch(LOWORD(wParam))`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L336) **case_statement** `case SC_CLOSE`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L337) **call_expression** `cmdHideWindow(hDlg)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L338) **return_statement** `return TRUE;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L340) **break_statement** `break;`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L341) **case_statement** `case WM_TRAY_NOTIFICATION`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L342) **switch_statement** `switch(lParam)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L344) **case_statement** `case WM_LBUTTONUP`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L345) **call_expression** `cmdShowWindow(hDlg)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L346) **return_statement** `return TRUE;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L347) **case_statement** `case WM_RBUTTONUP`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L348) **call_expression** `cmdPopupMenu(hDlg)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L349) **return_statement** `return TRUE;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L351) **return_statement** `return FALSE;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L352) **case_statement** `case WM_COMMAND`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L353) **call_expression** `LOWORD(wParam)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L353) **switch_statement** `switch (LOWORD(wParam))`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L355) **case_statement** `case IDC_BTN_EXECUTE`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L356) **call_expression** `executeCommand(hDlg)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L357) **return_statement** `return TRUE;`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L359) **case_statement** `case IDC_BTN_STOP`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L360) **call_expression** `cmdStartOrStop(hDlg)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L361) **call_expression** `setFirstFocus(hDlg)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L362) **return_statement** `return TRUE;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L364) **case_statement** `case IDC_BTN_PAUSE`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L365) **call_expression** `cmdPause(hDlg)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L366) **call_expression** `setFirstFocus(hDlg)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L367) **return_statement** `return TRUE;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L369) **case_statement** `case IDC_BTN_CHECK`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L370) **call_expression** `cmdCheck(hDlg)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L371) **return_statement** `return TRUE;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L373) **case_statement** `case IDC_BTN_SETVERSION`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L374) **call_expression** `cmdVersion(hDlg)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L375) **return_statement** `return TRUE;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L377) **case_statement** `case IDC_CLOSE`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L378) **binary_expression** `MB_YESNO \| MB_ICONWARNING`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L378) **binary_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L378) **call_expression** `MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L378) **if_statement** `if( MessageBox(hDlg,"<string>", "<string>", MB_YESNO \| MB_ICONWARNING ) == IDYES)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L379) **call_expression** `cmdExit(hDlg)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L380) **call_expression** `EndDialog(hDlg,0)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L382) **return_statement** `return TRUE;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L384) **case_statement** `case IDC_OPEN`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L385) **call_expression** `cmdShowWindow(hDlg)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L386) **return_statement** `return TRUE;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L388) **case_statement** `case IDC_BTN_CONNECT_SESSION`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L389) **binary_expression** `g_pServer != NULL`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L389) **binary_expression** `g_pServer != NULL && g_pServer->IsRunning()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L389) **call_expression** `g_pServer->IsRunning()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L389) **if_statement** `if (g_pServer != NULL && g_pServer->IsRunning())`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L391) **call_expression** `g_pServer->SessionConnectSndSvrInfo()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L393) **return_statement** `return TRUE;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L395) **case_statement** `case IDC_EDITCONSOLE`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L396) **call_expression** `HIWORD(wParam)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L396) **switch_statement** `switch (HIWORD(wParam))`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L398) **case_statement** `case EN_MAXTEXT`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L399) **call_expression** `SetWindowText((HWND) lParam, _T("<string>"))`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L399) **call_expression** `_T("<string>")`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L399) **cast_expression** `(HWND) lParam`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L400) **break_statement** `break;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L402) **return_statement** `return TRUE;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L403) **break_statement** `break;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L405) **case_statement** `case IDC_EDITCONSOLE_INFO`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L406) **call_expression** `HIWORD(wParam)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L406) **switch_statement** `switch (HIWORD(wParam))`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L408) **case_statement** `case EN_MAXTEXT`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L409) **call_expression** `SetWindowText((HWND) lParam, _T("<string>"))`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L409) **call_expression** `_T("<string>")`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L409) **cast_expression** `(HWND) lParam`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L410) **break_statement** `break;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L412) **return_statement** `return TRUE;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L413) **break_statement** `break;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L415) **case_statement** `case IDC_EDITCONSOLE_STATS`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L416) **call_expression** `HIWORD(wParam)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L416) **switch_statement** `switch (HIWORD(wParam))`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L418) **case_statement** `case EN_MAXTEXT`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L419) **call_expression** `SetWindowText((HWND) lParam, _T("<string>"))`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L419) **call_expression** `_T("<string>")`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L419) **cast_expression** `(HWND) lParam`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L420) **break_statement** `break;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L422) **return_statement** `return TRUE;`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L423) **break_statement** `break;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L425) **case_statement** `case IDC_CHECK_CHECKORDER`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L427) **call_expression** `order_ctrl::command(hDlg)`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L429) **break_statement** `break;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L431) **return_statement** `return FALSE;`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L433) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L17) **init_declarator** `g_hInst = NULL`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L18) **init_declarator** `g_hWnd = NULL`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L20) **init_declarator** `g_hEditBox = NULL`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L21) **init_declarator** `g_hWindow = NULL`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L22) **init_declarator** `g_bConnect = false`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L24) **init_declarator** `* g_pServer = NULL`

## Call-name cross-reference candidates
- [`AfxWinInit`](../../symbols/f6.md#sym-f68bbd065177ad6dc7713ca54895a305a392477d): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L39)
- [`ClearSeparator`](../../symbols/a5.md#sym-a5694eaa5fa314a654b9215724a4a9f083638e59): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L47)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L276), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L277)
- [`DialogBox`](../../symbols/62.md#sym-62f49108255cda60558e159ac9738e1d6d6c9c8a): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L78)
- [`EnableWindow`](../../symbols/55.md#sym-550c96802aa821d7166db79f525ffe6435e6ce7a): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L107), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L118), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L133), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L141), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L149), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L152), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L185), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L193)
- [`EndDialog`](../../symbols/0a.md#sym-0adb058d311b2a6924980f625ef6d8b2ade635be): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L300), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L380)
- [`ExecuteCommand`](../../symbols/d9.md#sym-d9a61d93e9f98eca41a3e6d70ef9cf343313a761): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L171)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L122), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L125)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L58)
- [`GetCommandLine`](../../symbols/27.md#sym-27f3321f28e21eae88dda588cac4f39f5ff42e5b): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L56)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L271)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L84), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L106), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L111), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L117), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L132), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L140), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L148), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L151), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L184), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L192)
- [`GetDlgItemText`](../../symbols/51.md#sym-515e049373e40e38b5c0d43f6c068a144ea28bea): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L170), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L232), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L233)
- [`GetGameVersion`](../../symbols/35.md#sym-35778305ed4a7998bb5286c7e8eb7282d975379d): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L122)
- [`GetInspection`](../../symbols/90.md#sym-905e35d2ebb004318ada81bff5a5fe915665e9df): [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L212)
- [`GetLauncherVersion`](../../symbols/35.md#sym-3577181746abf9f560f3538ac9d82b980a5f3ca9): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L125)
- [`GetModuleHandle`](../../symbols/47.md#sym-479792408c3521d13fffa6dce099ef67d37644a4): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L33)
- [`GetStatus`](../../symbols/55.md#sym-5575be3876a35616f2ed778ac0b73ebe184bae5b): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L179), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L187)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L270)
- [`HIWORD`](../../symbols/9c.md#sym-9c58cf92622b194b459de86fc4a3bd735a09ca45): [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L396), [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L406), [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L416)
- [`HMENU`](../../symbols/61.md#sym-614c70a345334ab0101217774ef8d888d834035b): [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L326), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L327), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L329), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L330)
- [`IsRunning`](../../symbols/5c.md#sym-5c7c00d73e62f551a11c989c8ca9606dd71d77e9): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L99), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L325), [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L389)
- [`KillTimer`](../../symbols/1c.md#sym-1cc274147508fd1f0d0b7335ba5408931bba7c5f): [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L317)
- [`LOWORD`](../../symbols/b8.md#sym-b81f7d14b0cbc51adf9b004966244f9c24d44d57): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L334), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L353)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L257)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L269)
- [`MAKEINTRESOURCE`](../../symbols/cf.md#sym-cf79747fcd49307426393ba78c42e7570e3991e3): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L78), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L257), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L269)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L35), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L378)
- [`ModifyMenu`](../../symbols/7b.md#sym-7b2bae51a755b4244081bd19679d481f2045256d): [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L326), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L327), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L329), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L330)
- [`Pause`](../../symbols/78.md#sym-781961bc81c25697841ecce5d4d9dad9f6b261c6): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L181)
- [`RegisterSeparator`](../../symbols/4c.md#sym-4c09598415b1e47b07f44527a18d382d7024e957): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L49)
- [`Resume`](../../symbols/b3.md#sym-b3bd0b5a70497bec4a02b7eb1cb0d4f37eb71a2a): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L189)
- [`SessionConnectSndSvrInfo`](../../symbols/ff.md#sym-ff2247a62ec0efaf0fcf0701d333384ca90050a4): [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L391)
- [`SetDlgItemText`](../../symbols/5e.md#sym-5e5b51d21ed52a25d56448c48e6724ebd2ccaf10): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L103), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L116), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L123), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L126), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L182), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L190), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L215), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L220)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L85)
- [`SetForegroundWindow`](../../symbols/fd.md#sym-fd69cd835cb196d4c9db779b200349ed5c27eae0): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L272), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L275)
- [`SetInspecting`](../../symbols/ff.md#sym-ff3256acc26fca6e2fa1a414aca2702397197b44): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L214), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L219)
- [`SetTimer`](../../symbols/80.md#sym-80438845b1fe34690333b032c11e762cc883bba8): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L159)
- [`SetVersion`](../../symbols/2b.md#sym-2b329a7bac98caa6c96165284b1d596c13734f58): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L234)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L399), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L409), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L419)
- [`Shell_NotifyIcon`](../../symbols/12.md#sym-121c15c0eb5229ce4ce75e9264084bd99b378a1b): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L245), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L260)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L246), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L261)
- [`Start`](../../symbols/95.md#sym-952f375412e89ff213a8aca383d18e5691354347): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L112)
- [`Stop`](../../symbols/9e.md#sym-9e253470c876ee6d5c720eb777aeb82d4c26e28f): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L101), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L137), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L202)
- [`StringSeparate`](../../symbols/46.md#sym-468af8bdbf531a43ff214acc4d36bc7cc4b8ef69): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L52)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L273)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L241), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L252)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L39), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L122), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L125), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L399), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L409), [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L419)
- [`atoi`](../../symbols/00.md#sym-0053a5b8229aa8aa86017f0e8b3e05ac9bca0235): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L234)
- [`checkCmdParameter`](../../symbols/0b.md#sym-0bdfd5d212a427448acae127e9cfdfca208a0711): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L43)
- [`cmdCheck`](../../symbols/6f.md#sym-6f7a23a0a7b407b2476e9f177eb445d2aa9c4706): [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L370)
- [`cmdExit`](../../symbols/ad.md#sym-adc66c6cc445dc7a5f9a156aef7b41b5a61f89e2): [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L299), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L379)
- [`cmdHideWindow`](../../symbols/bb.md#sym-bbbeb698599b55f79642e63c5ed379650fa0a20d): [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L337)
- [`cmdPause`](../../symbols/a7.md#sym-a7bdb2e8ce67deb40db82a1d25d717ae65614c32): [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L365)
- [`cmdPopupMenu`](../../symbols/69.md#sym-693ee5606964f469a089bd33b38404ffa791a2f8): [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L348)
- [`cmdShowWindow`](../../symbols/80.md#sym-8002a20994b810dbbea0faea13aa01c831103fad): [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L345), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L385)
- [`cmdStartOrStop`](../../symbols/6e.md#sym-6ef3086a47bff25d0a7e4ec9221044611df64411): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L92), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L291), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L295), [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L360)
- [`cmdVersion`](../../symbols/e7.md#sym-e70768c03ec1e5fcc5b3bf40c6ade1d0bb9b02e1): [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L374)
- [`command`](../../symbols/19.md#sym-1925f793093581c47a5c6b2e414506b1cbae280d): [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L427)
- [`executeCmdParameter`](../../symbols/91.md#sym-917e22c62e83123cc35771e8ea499cc458e4da9b): [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L318)
- [`executeCommand`](../../symbols/73.md#sym-73ee97e2833ef58cc6c2e486dbd938e5e8a3246b): [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L356)
- [`init`](../../symbols/fd.md#sym-fd62812fbd9ec4c7f99aa4f6253fead2388eb238): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L157)
- [`initDialog`](../../symbols/cd.md#sym-cd0c542a09e8656a7ce00053f8cb8738343e6a98): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L287)
- [`lstrcpy`](../../symbols/b8.md#sym-b8afaa105ed95b44ed379dccfdf5f0a886f76749): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L258)
- [`setFirstFocus`](../../symbols/09.md#sym-090573b95232ce4c3a51276a1f4a62ccb0e0da2c): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L154), [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L361), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L366)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L39)
- [`timer`](../../symbols/35.md#sym-35c66bc16aacc03688179726efac86812a2de618): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L309)

## Lexical fallback (review macro or parser coverage)
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L109) `else`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L135) `else`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L217) `else`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L328) `}else{`

## Parser issue locations
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L28) ERROR
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/ServerLogin.cpp#L280) ERROR
