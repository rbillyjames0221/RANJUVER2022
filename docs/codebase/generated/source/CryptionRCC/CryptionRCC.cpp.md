# RanSource/CryptionRCC/CryptionRCC.cpp

Source: [RanSource/CryptionRCC/CryptionRCC.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp)

- Encoding: `utf-8-sig`; lines: 75
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/CryptionRCC/CryptionRCC.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L1) `stdafx.h` — relative-exact: [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L5) `CryptionRCC.h` — relative-exact: [RanSource/CryptionRCC/CryptionRCC.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L6) `CryptionRCCDlg.h` — relative-exact: [RanSource/CryptionRCC/CryptionRCCDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCCDlg.h)

## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L10-L11) **preproc_def** `#define new DEBUG_NEW`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L33) **declaration** `CCryptionRCCApp theApp;`

## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L9) `#ifdef _DEBUG`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L10) `#define new DEBUG_NEW`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L11) `#endif`

## Function list
- [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L23-L28) `CCryptionRCCApp::CCryptionRCCApp()` → [`CCryptionRCCApp`](../../symbols/e8.md#sym-e8b8033b82c18f9b06ae6d908cbd9d2abafbcdae)
- [L38–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L38-L75) `BOOL CCryptionRCCApp::InitInstance()` → [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513)

### CCryptionRCCApp::CCryptionRCCApp — [L23–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L23-L28)

`CCryptionRCCApp::CCryptionRCCApp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CCryptionRCCApp::InitInstance — [L38–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L38-L75)

`BOOL CCryptionRCCApp::InitInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L43) **call_expression** `InitCommonControls()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L45) **call_expression** `CWinApp::InitInstance()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L47) **call_expression** `AfxEnableControlContainer()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L56) **call_expression** `SetRegistryKey(_T("<string>"))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L56) **call_expression** `_T("<string>")`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L59) **assignment_expression** `m_pMainWnd = &dlg`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L60) **call_expression** `dlg.DoModal()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L60) **init_declarator** `nResponse = dlg.DoModal()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L61) **binary_expression** `nResponse == IDOK`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L61) **if_statement** `if (nResponse == IDOK)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L66) **binary_expression** `nResponse == IDCANCEL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L66) **if_statement** `if (nResponse == IDCANCEL)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L74) **return_statement** `return FALSE;`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L16) **call_expression** `BEGIN_MESSAGE_MAP(CCryptionRCCApp, CWinApp)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L17) **call_expression** `ON_COMMAND(ID_HELP, CWinApp::OnHelp)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L18) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxEnableControlContainer`](../../symbols/fa.md#sym-faea6cd84133b11a4ca60164e984dc4bfc1b973d): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L47)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L16)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L60)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L18)
- [`InitCommonControls`](../../symbols/4e.md#sym-4e647858be4355e19f95b421ccaf35073a93cf36): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L43)
- [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L45)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L17)
- [`SetRegistryKey`](../../symbols/a6.md#sym-a60c21d2b1c864b2e6b636b2f19516523e3d89a0): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L56)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/CryptionRCC.cpp#L56)
