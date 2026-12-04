# RanSource/Lib_Network/ServerControllerMsgDefine.h

Source: [RanSource/Lib_Network/ServerControllerMsgDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h)

- Encoding: `utf-8-sig`; lines: 108
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L3-L4) **preproc_def** `#define RAN_MSG_START WM_USER + 500`
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L4-L5) **preproc_def** `#define RAN_MSG_STOP WM_USER + 501`
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L5-L6) **preproc_def** `#define RAN_MSG_EXIT WM_USER + 502`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L6-L7) **preproc_def** `#define RAN_MSG_RESTART WM_USER + 503`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L8-L9) **preproc_def** `#define SERVER_CONTROLLER_TIMER_ID 101`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L9-L10) **preproc_def** `#define SERVER_CONTROLLER_TIMER_MILLISECOND 2000`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L13) **declaration** `bool bStart = false;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L14) **declaration** `bool bStop = false;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L15) **declaration** `bool bExit = false;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L16) **declaration** `bool bRestart = false;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L17) **declaration** `bool bInit = false;`
- [L19–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L19-L23) **declaration** `TCHAR* szServerFileName[] = { {_T("<string>")}, {_T("<string>")}, {_T("<string>")}, {_T("<string>")}};`
- [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L25-L29) **declaration** `TCHAR* szServerTitle[] = { {_T("<string>")}, {_T("<string>")}, {_T("<string>")}, {_T("<string>")}};`
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L31-L35) **declaration** `TCHAR* szCommandOption[] = { {_T("<string>")}, {_T("<string>")}, {_T("<string>")}, {_T("<string>")}};`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L3) `#define RAN_MSG_START WM_USER + 500`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L4) `#define RAN_MSG_STOP WM_USER + 501`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L5) `#define RAN_MSG_EXIT WM_USER + 502`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L6) `#define RAN_MSG_RESTART WM_USER + 503`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L8) `#define SERVER_CONTROLLER_TIMER_ID 101`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L9) `#define SERVER_CONTROLLER_TIMER_MILLISECOND 2000`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L39) `#ifdef UNICODE`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L42) `#else`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L45) `#endif`

## Function list
- [L37–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L37-L71) `void checkCmdParameter(LPSTR lpCmdLine)` → [`checkCmdParameter`](../../symbols/0b.md#sym-0bdfd5d212a427448acae127e9cfdfca208a0711)
- [L73–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L73-L106) `CString getAppPath()` → [`getAppPath`](../../symbols/5f.md#sym-5f03bc7eca87e5d5949a0fee167d2b9956797a5d)

### checkCmdParameter — [L37–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L37-L71)

`void checkCmdParameter(LPSTR lpCmdLine)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L40) **init_declarator** `strTemp[1024] = {0}`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L41) **call_expression** `ansiToUnicode(lpCmdLine, strTemp, 1024)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L43) **init_declarator** `strTemp[1024] = {0}`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L44) **call_expression** `strcpy(strTemp, lpCmdLine)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L47) **call_expression** `_T("<string>")`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L47) **init_declarator** `seps[] = _T("<string>")`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L48) **init_declarator** `* token = NULL`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L49) **assignment_expression** `token = ::_tcstok(strTemp, seps)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L49) **call_expression** `::_tcstok(strTemp, seps)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L50) **binary_expression** `token != NULL`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L50) **while_statement** `while (token != NULL)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L51) **binary_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[0]) == 0`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L51) **call_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[0])`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L51) **if_statement** `if (_tcscmp(token, SERVER_CONTROLLER::szCommandOption[0]) == 0)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L52) **assignment_expression** `SERVER_CONTROLLER::bStart = true`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L53) **break_statement** `break;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L55) **binary_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[1]) == 0`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L55) **call_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[1])`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L55) **if_statement** `if (_tcscmp(token, SERVER_CONTROLLER::szCommandOption[1]) == 0)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L56) **assignment_expression** `SERVER_CONTROLLER::bStop = true`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L57) **break_statement** `break;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L59) **binary_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[2]) == 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L59) **call_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[2])`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L59) **if_statement** `if (_tcscmp(token, SERVER_CONTROLLER::szCommandOption[2]) == 0)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L60) **assignment_expression** `SERVER_CONTROLLER::bExit = true`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L61) **break_statement** `break;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L63) **binary_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[3]) == 0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L63) **call_expression** `_tcscmp(token, SERVER_CONTROLLER::szCommandOption[3])`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L63) **if_statement** `if (_tcscmp(token, SERVER_CONTROLLER::szCommandOption[3]) == 0)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L64) **assignment_expression** `SERVER_CONTROLLER::bRestart = true`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L65) **break_statement** `break;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L69) **assignment_expression** `token = ::_tcstok(NULL, seps)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L69) **call_expression** `::_tcstok(NULL, seps)`

### getAppPath — [L73–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L73-L106)

`CString getAppPath()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L78) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L79) **call_expression** `::AfxGetInstanceHandle()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L79) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L80) **assignment_expression** `strCommandLine = szPath`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L82) **call_expression** `strCommandLine.IsEmpty()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L82) **if_statement** `if (!strCommandLine.IsEmpty())`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L82) **unary_expression** `!strCommandLine.IsEmpty()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L84) **call_expression** `strCommandLine.ReverseFind("<string>")`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L84) **init_declarator** `dwFind = strCommandLine.ReverseFind("<string>")`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L85) **binary_expression** `dwFind != -1`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L85) **if_statement** `if (dwFind != -1)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L87) **assignment_expression** `strFullPath = strCommandLine.Left(dwFind)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L87) **call_expression** `strCommandLine.Left(dwFind)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L89) **call_expression** `strFullPath.IsEmpty()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L89) **if_statement** `if (!strFullPath.IsEmpty())`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L89) **unary_expression** `!strFullPath.IsEmpty()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L90) **binary_expression** `strFullPath.GetAt(0) == "<string>"`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L90) **call_expression** `strFullPath.GetAt(0)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L90) **if_statement** `if (strFullPath.GetAt(0) == "<string>")`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L91) **assignment_expression** `strFullPath = strFullPath.Right(strFullPath.GetLength() - 1)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L91) **binary_expression** `strFullPath.GetLength() - 1`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L91) **call_expression** `strFullPath.GetLength()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L91) **call_expression** `strFullPath.Right(strFullPath.GetLength() - 1)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L95) **binary_expression** `strFullPath.GetLength() < 4`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L95) **call_expression** `strFullPath.GetLength()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L95) **if_statement** `if (strFullPath.GetLength() < 4)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L97) **init_declarator** `szTest[MAX_PATH] = {0}`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L98) **call_expression** `::GetCurrentDirectory(MAX_PATH, szTest)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L100) **return_statement** `return strTest;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L104) **return_statement** `return strFullPath;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L13) **init_declarator** `bStart = false`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L14) **init_declarator** `bStop = false`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L15) **init_declarator** `bExit = false`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L16) **init_declarator** `bRestart = false`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L17) **init_declarator** `bInit = false`
- [L19–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L19-L23) **init_declarator** `* szServerFileName[] = { {_T("<string>")}, {_T("<string>")}, {_T("<string>")}, {_T("<string>")}}`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L20) **call_expression** `_T("<string>")`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L21) **call_expression** `_T("<string>")`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L22) **call_expression** `_T("<string>")`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L23) **call_expression** `_T("<string>")`
- [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L25-L29) **init_declarator** `* szServerTitle[] = { {_T("<string>")}, {_T("<string>")}, {_T("<string>")}, {_T("<string>")}}`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L26) **call_expression** `_T("<string>")`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L27) **call_expression** `_T("<string>")`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L28) **call_expression** `_T("<string>")`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L29) **call_expression** `_T("<string>")`
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L31-L35) **init_declarator** `* szCommandOption[] = { {_T("<string>")}, {_T("<string>")}, {_T("<string>")}, {_T("<string>")}}`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L32) **call_expression** `_T("<string>")`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L33) **call_expression** `_T("<string>")`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L34) **call_expression** `_T("<string>")`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L35) **call_expression** `_T("<string>")`

## Call-name cross-reference candidates
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L79)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L90)
- [`GetCurrentDirectory`](../../symbols/af.md#sym-af6bbe3b9efab796e0238091ad8e54ae3f221be3): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L98)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L91), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L95)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L79)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L82), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L89)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L87)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L84)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L91)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L20), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L21), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L22), [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L23), [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L26), [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L27), [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L28), [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L29), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L32), [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L33), [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L34), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L35), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L47)
- [`_tcscmp`](../../symbols/c9.md#sym-c968051fc139e045cdcd14a3bf2692aa763bf6d7): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L51), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L55), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L59), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L63)
- [`_tcstok`](../../symbols/7d.md#sym-7dc9f92b0bff5d1362aae5675f64e6814a423b1f): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L49), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L69)
- [`ansiToUnicode`](../../symbols/48.md#sym-488de9ac80a8bed5c6b9522c85823576ca9280f6): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L41)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L44)

## Lexical fallback (review macro or parser coverage)
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L67) `else {`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/ServerControllerMsgDefine.h#L102) `else`
