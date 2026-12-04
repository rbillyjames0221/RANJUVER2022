# RanSource/GameClient/GameClient.cpp

Source: [RanSource/GameClient/GameClient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp)

- Encoding: `utf-8-sig`; lines: 221
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/GameClient/GameClient.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L10) `GameClient.h` — relative-exact: [RanSource/GameClient/GameClient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L12) `GameClientWnd.h` — relative-exact: [RanSource/GameClient/GameClientWnd.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClientWnd.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L13) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L15) `SUBPATH.h` — basename-candidate: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L16) `MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L17) `dxparamset.h` — basename-candidate: [RanSource/Lib_Client/DxParamSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxParamSet.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L18) `StringUtils.h` — basename-candidate: [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L19) `getdxver.h` — basename-candidate: [RanSource/Lib_Engine/DxCommon9/getdxver.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/getdxver.h), [RanSource/Lib_Helper/GetDxVer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/GetDxVer.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L20) `GameTextControl.h` — basename-candidate: [RanSource/Lib_ClientUI/Interface/GameTextControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/GameTextControl.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L21) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L8-L9) **preproc_def** `#define STRICT`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L24-L25) **preproc_def** `#define new DEBUG_NEW`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L27) **declaration** `DO_RTC_CATCH _rtc_catch;`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L51) **declaration** `CGameClientApp theApp;`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L7) `#ifndef STRICT`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L8) `#define STRICT`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L9) `#endif`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L23) `#ifdef _DEBUG`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L24) `#define new DEBUG_NEW`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L25) `#endif`

## Function list
- [L38–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L38-L46) `CGameClientApp::CGameClientApp() : m_bIsActive(TRUE) , m_bRedrawScreen(FALSE) , m_bShutDown(FALSE)` → [`CGameClientApp`](../../symbols/84.md#sym-8461e4532417592bd4a3836adcb9455b2d3f4f49)
- [L56–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L56-L138) `BOOL CGameClientApp::InitInstance()` → [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513)
- [L140–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L140-L165) `void CGameClientApp::SetAppPath()` → [`SetAppPath`](../../symbols/d3.md#sym-d392b576cbf7010ff29d94986ba762dded26e4dc)
- [L167–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L167-L172) `int CGameClientApp::ExitInstance()` → [`ExitInstance`](../../symbols/41.md#sym-41b52103e422621f9fca1aa2385f4d26665160fd)
- [L174–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L174-L215) `int CGameClientApp::Run()` → [`Run`](../../symbols/b1.md#sym-b1b392607deaf29a7e81453e069b7c07a32a6b18)
- [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L217-L221) `void CGameClientApp::SetActive ( BOOL bActive )` → [`SetActive`](../../symbols/49.md#sym-494385b88c39f2c654dadb57eea92acf3e0978ba)

### CGameClientApp::CGameClientApp — [L38–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L38-L46)

`CGameClientApp::CGameClientApp() : m_bIsActive(TRUE) , m_bRedrawScreen(FALSE) , m_bShutDown(FALSE)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L43) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L43) **call_expression** `_T("<string>")`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L43) **call_expression** `std::string(_T("<string>"))`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L44) **assignment_expression** `RANPARAM::emSERVICE_TYPE = EMSERVICE_KOREA`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L45) **call_expression** `SecureZeroMemory( m_szAppPath, sizeof(m_szAppPath) )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L45) **sizeof_expression** `sizeof(m_szAppPath)`

### CGameClientApp::InitInstance — [L56–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L56-L138)

`BOOL CGameClientApp::InitInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L58) **call_expression** `AfxEnableControlContainer()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L60) **call_expression** `RANPARAM::LOAD ( m_szAppPath )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L61) **call_expression** `DXPARAMSET::INIT ()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L64) **call_expression** `RANPARAM::SETZOOMOUTVALUE( 200.0f )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L66) **init_declarator** `StrCmdLine = m_lpCmdLine`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L68) **call_expression** `STRUTIL::ClearSeparator ()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L69) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L70) **call_expression** `STRUTIL::RegisterSeparator ( "<string>" )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L73) **call_expression** `STRUTIL::StringSeparate ( StrCmdLine, strCmdArray )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L75) **init_declarator** `bAPM = FALSE`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L76) **binary_expression** `i<strCmdArray.GetCount()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L76) **call_expression** `strCmdArray.GetCount()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L76) **for_statement** `for ( int i=0; i<strCmdArray.GetCount(); i++ )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L76) **init_declarator** `i=0`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L76) **update_expression** `i++`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L78) **call_expression** `strCmdArray.GetAt(i)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L78) **init_declarator** `strTemp = strCmdArray.GetAt(i)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L80) **binary_expression** `strTemp == "<string>"`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L80) **if_statement** `if( strTemp == "<string>" )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L81) **assignment_expression** `bAPM = TRUE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L85) **if_statement** `if ( !bAPM )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L85) **unary_expression** `!bAPM`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L87) **return_statement** `return FALSE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L90) **init_declarator** `bRCC = FALSE`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L91) **binary_expression** `i<strCmdArray.GetCount()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L91) **call_expression** `strCmdArray.GetCount()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L91) **for_statement** `for ( int i=0; i<strCmdArray.GetCount(); i++ )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L91) **init_declarator** `i=0`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L91) **update_expression** `i++`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L93) **call_expression** `strCmdArray.GetAt(i)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L93) **init_declarator** `strTemp = strCmdArray.GetAt(i)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L95) **binary_expression** `strTemp == "<string>"`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L95) **binary_expression** `strTemp == "<string>" \|\| strTemp == "<string>"`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L95) **if_statement** `if ( strTemp == "<string>" \|\| strTemp == "<string>" )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L97) **assignment_expression** `bRCC = TRUE`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L102) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L103) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = FALSE`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L104) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = FALSE`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L106) **if_statement** `if ( bRCC )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L108) **assignment_expression** `GLOGIC::bGLOGIC_PACKFILE = FALSE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L109) **assignment_expression** `GLOGIC::bGLOGIC_ZIPFILE = TRUE`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L110) **assignment_expression** `GLOGIC::bENGLIB_ZIPFILE = TRUE`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L113) **init_declarator** `dwDirectXVersion = 0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L115) **call_expression** `getdxversion ( &dwDirectXVersion, strDirectXVersion, 10 )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L115) **init_declarator** `hr = getdxversion ( &dwDirectXVersion, strDirectXVersion, 10 )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L117) **binary_expression** `dwDirectXVersion<0x00090003`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L117) **binary_expression** `hr==S_OK`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L117) **binary_expression** `hr==S_OK && dwDirectXVersion<0x00090003`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L117) **if_statement** `if ( hr==S_OK && dwDirectXVersion<0x00090003 )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L119) **call_expression** `MessageBox ( NULL, "<string>", "<string>", MB_OK )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L120) **return_statement** `return FALSE;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L123) **init_declarator** `szFullPath[MAX_PATH] = {0}`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L124) **call_expression** `AfxGetApp()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L124) **call_expression** `StringCchCopy( szFullPath, MAX_PATH, ((CGameClientApp*)AfxGetApp())->m_szAppPath )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L124) **cast_expression** `(CGameClientApp*)AfxGetApp()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L125) **call_expression** `StringCchCat( szFullPath, MAX_PATH, SUBPATH::GUI_FILE_ROOT )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L127) **call_expression** `CGameTextMan::GetInstance()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L127) **call_expression** `CGameTextMan::GetInstance().SetPath(szFullPath)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L128) **call_expression** `CGameTextMan::GetInstance()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L128) **call_expression** `CGameTextMan::GetInstance().LoadText(RANPARAM::strGameWord.GetString(), CGameTextMan::EM_GAME_WORD, RANPARAM::bXML_USE )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L128) **call_expression** `RANPARAM::strGameWord.GetString()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L129) **call_expression** `CGameTextMan::GetInstance()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L129) **call_expression** `CGameTextMan::GetInstance().LoadText(RANPARAM::strGameInText.GetString(), CGameTextMan::EM_GAME_IN_TEXT, RANPARAM::bXML_USE )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L129) **call_expression** `RANPARAM::strGameInText.GetString()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L130) **call_expression** `CGameTextMan::GetInstance()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L130) **call_expression** `CGameTextMan::GetInstance().LoadText(RANPARAM::strGameExText.GetString(), CGameTextMan::EM_GAME_EX_TEXT, RANPARAM::bXML_USE )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L130) **call_expression** `RANPARAM::strGameExText.GetString()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L132) **init_declarator** `* pWnd = new CGameClientWnd()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L132) **new_expression** `new CGameClientWnd()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L133) **binary_expression** `pWnd->Create() == FALSE`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L133) **call_expression** `pWnd->Create()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L133) **if_statement** `if ( pWnd->Create() == FALSE )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L133) **return_statement** `return FALSE;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L135) **assignment_expression** `m_pWnd = pWnd`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L137) **return_statement** `return TRUE;`

### CGameClientApp::SetAppPath — [L140–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L140-L165)

`void CGameClientApp::SetAppPath()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L144) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L145) **call_expression** `::AfxGetInstanceHandle()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L145) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L146) **assignment_expression** `strAppPath = szPath`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L148) **call_expression** `strAppPath.IsEmpty()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L148) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L148) **unary_expression** `!strAppPath.IsEmpty()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L150) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L150) **init_declarator** `dwFind = strAppPath.ReverseFind ( "<string>" )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L151) **binary_expression** `dwFind != -1`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L151) **if_statement** `if ( dwFind != -1 )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L153) **assignment_expression** `m_strAppPath = strAppPath.Left ( dwFind )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L153) **call_expression** `strAppPath.Left ( dwFind )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L155) **call_expression** `m_strAppPath.IsEmpty()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L155) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L155) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L156) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L156) **call_expression** `m_strAppPath.GetAt(0)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L156) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L157) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength()-1 )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L157) **binary_expression** `m_strAppPath.GetLength()-1`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L157) **call_expression** `m_strAppPath.GetLength()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L157) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength()-1 )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L159) **call_expression** `StringCchCopy ( m_szAppPath, MAX_PATH, m_strAppPath.GetString() )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L159) **call_expression** `m_strAppPath.GetString()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L162) **call_expression** `MessageBox ( NULL, "<string>", "<string>", MB_OK )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L163) **return_statement** `return;`

### CGameClientApp::ExitInstance — [L167–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L167-L172)

`int CGameClientApp::ExitInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L169) **assignment_expression** `m_pWnd = NULL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L171) **call_expression** `CWinApp::ExitInstance()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L171) **return_statement** `return CWinApp::ExitInstance();`

### CGameClientApp::Run — [L174–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L174-L215)

`int CGameClientApp::Run()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L179) **call_expression** `PeekMessage( &msg, NULL, 0, 0, PM_NOREMOVE )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L181) **binary_expression** `WM_QUIT != msg.message`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L181) **while_statement** `while( WM_QUIT != msg.message )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L183) **binary_expression** `m_bShutDown == TRUE`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L183) **binary_expression** `m_bShutDown == TRUE \|\| m_pWnd == NULL`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L183) **binary_expression** `m_pWnd == NULL`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L183) **if_statement** `if ( m_bShutDown == TRUE \|\| m_pWnd == NULL )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L185) **call_expression** `ExitInstance ()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L186) **return_statement** `return 0;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L189) **if_statement** `if( m_bIsActive )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L190) **assignment_expression** `bGotMsg = PeekMessage( &msg, NULL, 0, 0, PM_REMOVE )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L190) **call_expression** `PeekMessage( &msg, NULL, 0, 0, PM_REMOVE )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L192) **assignment_expression** `bGotMsg = GetMessage( &msg, NULL, 0, 0 )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L192) **call_expression** `GetMessage( &msg, NULL, 0, 0 )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L194) **if_statement** `if( bGotMsg )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L196) **call_expression** `TranslateMessage (&msg)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L197) **call_expression** `DispatchMessage (&msg)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L199) **binary_expression** `!m_bIsActive && !m_bShutDown`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L199) **if_statement** `if ( !m_bIsActive && !m_bShutDown )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L199) **unary_expression** `!m_bIsActive`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L199) **unary_expression** `!m_bShutDown`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L201) **call_expression** `FAILED ( m_pWnd->FrameMove3DEnvironment() )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L201) **call_expression** `m_pWnd->FrameMove3DEnvironment()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L201) **if_statement** `if ( FAILED ( m_pWnd->FrameMove3DEnvironment() ) )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L202) **call_expression** `m_pWnd->PostMessage ( WM_CLOSE, 0, 0 )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L205) **if_statement** `if ( m_bIsActive )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L207) **call_expression** `FAILED ( m_pWnd->Render3DEnvironment() )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L207) **call_expression** `m_pWnd->Render3DEnvironment()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L207) **if_statement** `if ( FAILED ( m_pWnd->Render3DEnvironment() ) )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L208) **call_expression** `m_pWnd->PostMessage ( WM_CLOSE, 0, 0 )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L213) **call_expression** `ExitInstance ()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L214) **call_expression** `static_cast<int>(msg.wParam)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L214) **return_statement** `return static_cast<int>(msg.wParam);`

### CGameClientApp::SetActive — [L217–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L217-L221)

`void CGameClientApp::SetActive ( BOOL bActive )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L219) **assignment_expression** `m_bIsActive = bActive`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L220) **assignment_expression** `m_bRedrawScreen = bActive`

## Global, member initializer and inline expression evidence
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L31) **call_expression** `BEGIN_MESSAGE_MAP(CGameClientApp, CWinApp)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L32) **call_expression** `ON_COMMAND(ID_HELP, OnHelp)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L33) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxEnableControlContainer`](../../symbols/fa.md#sym-faea6cd84133b11a4ca60164e984dc4bfc1b973d): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L58)
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L124)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L145)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L31)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L43)
- [`ClearSeparator`](../../symbols/a5.md#sym-a5694eaa5fa314a654b9215724a4a9f083638e59): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L68)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L133)
- [`DispatchMessage`](../../symbols/d9.md#sym-d9d8e2727b773797a0b5c68113bdb9d7dbb9f4e6): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L197)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L33)
- [`ExitInstance`](../../symbols/41.md#sym-41b52103e422621f9fca1aa2385f4d26665160fd): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L171), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L185), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L213)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L201), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L207)
- [`FrameMove3DEnvironment`](../../symbols/d3.md#sym-d3f85d0d293233ec9ec68fa0663866ff1d0b2421): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L201)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L78), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L93), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L156)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L76), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L91)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L127), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L128), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L129), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L130)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L157)
- [`GetMessage`](../../symbols/62.md#sym-620359d989974d81c5e3e2a854a5fb4831814dfc): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L192)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L145)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L128), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L129), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L130), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L159)
- [`INIT`](../../symbols/bc.md#sym-bc46a4e0420d357db7bfbcb7b5fcbc613dc48c1b): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L61)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L148), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L155)
- [`LOAD`](../../symbols/97.md#sym-97eb8c80f7fd9d9f6120c3bffd79e5e23e575196): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L60)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L153)
- [`LoadText`](../../symbols/0a.md#sym-0ae4164fa8d22e64dd4ad4c095346352eb470177): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L128), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L129), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L130)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L119), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L162)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L32)
- [`PeekMessage`](../../symbols/38.md#sym-3856a628a0f6ddad07e935aa91c75b8146aad564): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L179), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L190)
- [`PostMessage`](../../symbols/97.md#sym-97a5da78c32cce53487e67066f0527558231a139): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L202), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L208)
- [`RegisterSeparator`](../../symbols/4c.md#sym-4c09598415b1e47b07f44527a18d382d7024e957): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L70)
- [`Render3DEnvironment`](../../symbols/e8.md#sym-e8fb894b2095e3420ec191512dedb7938d640087): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L207)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L150)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L157)
- [`SETZOOMOUTVALUE`](../../symbols/81.md#sym-81e1658776c7e201167fb1c96a2de1c33c9c960e): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L64)
- [`SecureZeroMemory`](../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L45)
- [`SetPath`](../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L127)
- [`StringCchCat`](../../symbols/c0.md#sym-c0169d3e9036cb48ca8c934864ada28cc91a99f7): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L125)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L124), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L159)
- [`StringSeparate`](../../symbols/46.md#sym-468af8bdbf531a43ff214acc4d36bc7cc4b8ef69): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L73)
- [`TranslateMessage`](../../symbols/f1.md#sym-f1813b80fbcdf059e59a05e06931a914d98e2903): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L196)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L43)
- [`getdxversion`](../../symbols/62.md#sym-62e01362608a1dd7486a86154ee95d353f63fd3c): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L115)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L214)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L43)

## Lexical fallback (review macro or parser coverage)
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L161) `}else {`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L191) `else`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.cpp#L204) `}else{`
