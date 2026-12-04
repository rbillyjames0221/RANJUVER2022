# RanSource/FileCrypt/FileCrypt.cpp

Source: [RanSource/FileCrypt/FileCrypt.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp)

- Encoding: `utf-8-sig`; lines: 84
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/FileCrypt/FileCrypt.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L1) `stdafx.h` — relative-exact: [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L6) `FileCrypt.h` — relative-exact: [RanSource/FileCrypt/FileCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L7) `FileCryptDlg.h` — relative-exact: [RanSource/FileCrypt/FileCryptDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCryptDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L8) `MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L9) `Utils/MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)

## Types, fields, declarations, enumerators and macros
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L12-L13) **preproc_def** `#define new DEBUG_NEW`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L35) **declaration** `CFileCryptApp theApp;`

## Conditional compilation and directives
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L11) `#ifdef _DEBUG`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L12) `#define new DEBUG_NEW`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L13) `#endif`

## Function list
- [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L25-L30) `CFileCryptApp::CFileCryptApp()` → [`CFileCryptApp`](../../symbols/43.md#sym-43bbb87da75ed51051035de4debfd18bc319ab18)
- [L40–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L40-L83) `BOOL CFileCryptApp::InitInstance()` → [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513)

### CFileCryptApp::CFileCryptApp — [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L25-L30)

`CFileCryptApp::CFileCryptApp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L29) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L29) **call_expression** `_T("<string>")`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L29) **call_expression** `std::string(_T("<string>"))`

### CFileCryptApp::InitInstance — [L40–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L40-L83)

`BOOL CFileCryptApp::InitInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L46) **assignment_expression** `InitCtrls.dwSize = sizeof(InitCtrls)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L46) **sizeof_expression** `sizeof(InitCtrls)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L49) **assignment_expression** `InitCtrls.dwICC = ICC_WIN95_CLASSES`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L50) **call_expression** `InitCommonControlsEx(&InitCtrls)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L52) **call_expression** `CWinApp::InitInstance()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L55) **call_expression** `AfxEnableControlContainer()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L64) **call_expression** `SetRegistryKey(_T("<string>"))`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L64) **call_expression** `_T("<string>")`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L67) **assignment_expression** `m_pMainWnd = &dlg`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L68) **call_expression** `dlg.DoModal()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L68) **init_declarator** `nResponse = dlg.DoModal()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L69) **binary_expression** `nResponse == IDOK`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L69) **if_statement** `if (nResponse == IDOK)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L74) **binary_expression** `nResponse == IDCANCEL`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L74) **if_statement** `if (nResponse == IDCANCEL)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L82) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L18) **call_expression** `BEGIN_MESSAGE_MAP(CFileCryptApp, CWinApp)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L19) **call_expression** `ON_COMMAND(ID_HELP, OnHelp)`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L20) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxEnableControlContainer`](../../symbols/fa.md#sym-faea6cd84133b11a4ca60164e984dc4bfc1b973d): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L55)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L18)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L29)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L68)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L20)
- [`InitCommonControlsEx`](../../symbols/3f.md#sym-3f7081e86d4f6f3bb1782fa8c5828fc6d04f940d): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L50)
- [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L52)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L19)
- [`SetRegistryKey`](../../symbols/a6.md#sym-a60c21d2b1c864b2e6b636b2f19516523e3d89a0): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L64)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L29), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L64)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/FileCrypt.cpp#L29)
