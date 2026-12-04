# RanSource/EditorSkinChar/EditorSkinChar.cpp

Source: [RanSource/EditorSkinChar/EditorSkinChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp)

- Encoding: `utf-8-sig`; lines: 230
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/EditorSkinChar/EditorSkinChar.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L6) `EditorSkinChar.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L7) `MainFrm.h` — relative-exact: [RanSource/EditorSkinChar/MainFrm.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/MainFrm.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L8) `EditorSkinCharDoc.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharDoc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharDoc.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L10) `EditorSkinCharView.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L11) `Utils/MinBugTrap.h` — basename-candidate: [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L14) `SUBPATH.h` — basename-candidate: [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L16) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L17) `GLCommentFile.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCommentFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCommentFile.h)

## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L44) **declaration** `CEditorSkinCharApp theApp;`
- [L157–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L157-L171) **class_specifier** `CAboutDlg`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L160) **declaration** `CAboutDlg();`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L163) **enumerator** `IDD = IDD_ABOUTBOX`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L166) **field_declaration** `virtual void DoDataExchange(CDataExchange* pDX);`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L170) **declaration** `DECLARE_MESSAGE_MAP()`

## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L21) `#endif`

## Function list
- [L34–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L34-L40) `CEditorSkinCharApp::CEditorSkinCharApp()` → [`CEditorSkinCharApp`](../../symbols/b6.md#sym-b606aee40406b85974d8e4e6cc9586f68491fc02)
- [L49–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L49-L142) `BOOL CEditorSkinCharApp::InitInstance()` → [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513)
- [L144–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L144-L150) `int CEditorSkinCharApp::ExitInstance()` → [`ExitInstance`](../../symbols/41.md#sym-41b52103e422621f9fca1aa2385f4d26665160fd)
- [L173–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L173-L175) `CAboutDlg::CAboutDlg() : CDialog(CAboutDlg::IDD)` → [`CAboutDlg`](../../symbols/cb.md#sym-cbe01604f308b539748e21b3e9483d702ac4fe2f)
- [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L177-L180) `void CAboutDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L186–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L186-L190) `void CEditorSkinCharApp::OnAppAbout()` → [`OnAppAbout`](../../symbols/f8.md#sym-f81c2988504cad784f1b470aaed214e01849a70d)
- [L194–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L194-L229) `int CEditorSkinCharApp::Run()` → [`Run`](../../symbols/b1.md#sym-b1b392607deaf29a7e81453e069b7c07a32a6b18)

### CEditorSkinCharApp::CEditorSkinCharApp — [L34–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L34-L40)

`CEditorSkinCharApp::CEditorSkinCharApp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L38) **call_expression** `BUG_TRAP::BugTrapInstall( std::string(_T("<string>")))`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L38) **call_expression** `_T("<string>")`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L38) **call_expression** `std::string(_T("<string>"))`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L39) **binary_expression** `sizeof(char) * (MAX_PATH)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L39) **call_expression** `memset( m_szAppPath, 0, sizeof(char) * (MAX_PATH) )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L39) **sizeof_expression** `sizeof(char)`

### CEditorSkinCharApp::InitInstance — [L49–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L49-L142)

`BOOL CEditorSkinCharApp::InitInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L53) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L54) **call_expression** `::AfxGetInstanceHandle()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L54) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L55) **assignment_expression** `strAppPath = szPath`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L57) **call_expression** `strAppPath.IsEmpty()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L57) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L57) **unary_expression** `!strAppPath.IsEmpty()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L59) **assignment_expression** `m_strAppPath = strAppPath.Left ( strAppPath.ReverseFind ( "<string>" ) )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L59) **call_expression** `strAppPath.Left ( strAppPath.ReverseFind ( "<string>" ) )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L59) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L61) **call_expression** `m_strAppPath.IsEmpty()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L61) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L61) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L62) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L62) **call_expression** `m_strAppPath.GetAt(0)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L62) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L63) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L63) **binary_expression** `m_strAppPath.GetLength() - 1`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L63) **call_expression** `m_strAppPath.GetLength()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L63) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L66) **call_expression** `m_strAppPath.GetString()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L66) **call_expression** `strcpy ( m_szAppPath, m_strAppPath.GetString() )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L72) **assignment_expression** `InitCtrls.dwSize = sizeof(InitCtrls)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L72) **sizeof_expression** `sizeof(InitCtrls)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L75) **assignment_expression** `InitCtrls.dwICC = ICC_WIN95_CLASSES`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L76) **call_expression** `InitCommonControlsEx(&InitCtrls)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L78) **call_expression** `CWinApp::InitInstance()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L82) **call_expression** `AfxOleInit()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L82) **if_statement** `if (!AfxOleInit())`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L82) **unary_expression** `!AfxOleInit()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L84) **call_expression** `AfxMessageBox(IDP_OLE_INIT_FAILED)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L85) **return_statement** `return FALSE;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L88) **call_expression** `AfxEnableControlContainer()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L100) **call_expression** `SetRegistryKey(_T("<string>"))`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L100) **call_expression** `_T("<string>")`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L101) **call_expression** `LoadStdProfileSettings(0)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L104) **init_declarator** `szFullPath[MAX_PATH] = {0}`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L105) **call_expression** `strcpy ( szFullPath, m_szAppPath )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L106) **call_expression** `strcat ( szFullPath, SUBPATH::GLOGIC_FILE )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L107) **call_expression** `GLOGIC::SetPath ( szFullPath )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L110) **call_expression** `glcomment.LOADFILE( "<string>" )`
- [L115–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L115-L119) **assignment_expression** `pDocTemplate = new CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CEditorSkinCharDoc), RUNTIME_CLASS(CMainFrame), // main SDI frame window RUNTIME_CLASS(CEditorSkinCharView))`
- [L115–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L115-L119) **new_expression** `new CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CEditorSkinCharDoc), RUNTIME_CLASS(CMainFrame), // main SDI frame window RUNTIME_CLASS(CEditorSkinCharView))`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L117) **call_expression** `RUNTIME_CLASS(CEditorSkinCharDoc)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L118) **call_expression** `RUNTIME_CLASS(CMainFrame)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L119) **call_expression** `RUNTIME_CLASS(CEditorSkinCharView)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L120) **if_statement** `if (!pDocTemplate)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L120) **unary_expression** `!pDocTemplate`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L121) **return_statement** `return FALSE;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L122) **call_expression** `AddDocTemplate(pDocTemplate)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L127) **call_expression** `ParseCommandLine(cmdInfo)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L133) **call_expression** `ProcessShellCommand(cmdInfo)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L133) **if_statement** `if (!ProcessShellCommand(cmdInfo))`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L133) **unary_expression** `!ProcessShellCommand(cmdInfo)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L134) **return_statement** `return FALSE;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L137) **call_expression** `m_pMainWnd->ShowWindow(SW_SHOW)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L138) **call_expression** `m_pMainWnd->UpdateWindow()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L141) **return_statement** `return TRUE;`

### CEditorSkinCharApp::ExitInstance — [L144–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L144-L150)

`int CEditorSkinCharApp::ExitInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L147) **call_expression** `AfxOleTerm(FALSE)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L149) **call_expression** `CWinApp::ExitInstance()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L149) **return_statement** `return CWinApp::ExitInstance();`

### CAboutDlg::CAboutDlg — [L173–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L173-L175)

`CAboutDlg::CAboutDlg() : CDialog(CAboutDlg::IDD)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CAboutDlg::DoDataExchange — [L177–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L177-L180)

`void CAboutDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L179) **call_expression** `CDialog::DoDataExchange(pDX)`

### CEditorSkinCharApp::OnAppAbout — [L186–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L186-L190)

`void CEditorSkinCharApp::OnAppAbout()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L189) **call_expression** `aboutDlg.DoModal()`

### CEditorSkinCharApp::Run — [L194–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L194-L229)

`int CEditorSkinCharApp::Run()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L198) **while_statement** `while (1)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L200) **call_expression** `PeekMessage(&msg, NULL, 0, 0, PM_NOREMOVE)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L200) **if_statement** `if ( PeekMessage(&msg, NULL, 0, 0, PM_NOREMOVE) )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L202) **binary_expression** `GetMessage(&msg, NULL, 0, 0) == FALSE`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L202) **call_expression** `GetMessage(&msg, NULL, 0, 0)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L202) **if_statement** `if ( GetMessage(&msg, NULL, 0, 0) == FALSE )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L204) **call_expression** `ExitInstance()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L205) **cast_expression** `(int)msg.wParam`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L205) **return_statement** `return (int)msg.wParam;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L208) **call_expression** `TranslateMessage(&msg)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L209) **call_expression** `DispatchMessage(&msg)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L213) **binary_expression** `m_bIsActive == TRUE`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L213) **if_statement** `if ( m_bIsActive == TRUE )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L215) **call_expression** `AfxGetApp()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L215) **cast_expression** `(CMainFrame *) AfxGetApp()->m_pMainWnd`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L215) **init_declarator** `*pFrame = (CMainFrame *) AfxGetApp()->m_pMainWnd`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L216) **call_expression** `pFrame->GetActiveView()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L216) **cast_expression** `(CEditorSkinCharView*) pFrame->GetActiveView()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L216) **init_declarator** `*pView = (CEditorSkinCharView*) pFrame->GetActiveView()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L218) **call_expression** `FAILED ( pView->Render3DEnvironment() )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L218) **call_expression** `pView->Render3DEnvironment()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L218) **if_statement** `if ( FAILED ( pView->Render3DEnvironment() ) )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L220) **call_expression** `AfxGetMainWnd()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L220) **call_expression** `AfxGetMainWnd()->PostMessage ( WM_CLOSE, 0, 0 )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L225) **call_expression** `WaitMessage()`

## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L26) **call_expression** `BEGIN_MESSAGE_MAP(CEditorSkinCharApp, CWinApp)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L27) **call_expression** `ON_COMMAND(ID_APP_ABOUT, OnAppAbout)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L29) **call_expression** `END_MESSAGE_MAP()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L182) **call_expression** `BEGIN_MESSAGE_MAP(CAboutDlg, CDialog)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L183) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddDocTemplate`](../../symbols/0a.md#sym-0af52c5b1c2959a6cee0faf946e0ddac8eb433d4): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L122)
- [`AfxEnableControlContainer`](../../symbols/fa.md#sym-faea6cd84133b11a4ca60164e984dc4bfc1b973d): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L88)
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L215)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L54)
- [`AfxGetMainWnd`](../../symbols/de.md#sym-de92ae3f8963c6b559672b5fbe39a3c327bdf2b8): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L220)
- [`AfxMessageBox`](../../symbols/d9.md#sym-d972b91c14e79e141ce8490c09cf38511864650b): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L84)
- [`AfxOleInit`](../../symbols/8e.md#sym-8e090aaad7f73035cc2d42d454594fcafc974e28): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L82)
- [`AfxOleTerm`](../../symbols/06.md#sym-06a97717c7fa677a721376c5e3e02c2f7a170df2): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L147)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L26), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L182)
- [`BugTrapInstall`](../../symbols/66.md#sym-66d1dc9974e9db3d8730f58d10587822a3724635): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L38)
- [`DispatchMessage`](../../symbols/d9.md#sym-d9d8e2727b773797a0b5c68113bdb9d7dbb9f4e6): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L209)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L179)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L189)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L29), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L183)
- [`ExitInstance`](../../symbols/41.md#sym-41b52103e422621f9fca1aa2385f4d26665160fd): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L149), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L204)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L218)
- [`GetActiveView`](../../symbols/13.md#sym-136317b6b054535e63917ddf1091c674033c8347): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L216)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L62)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L63)
- [`GetMessage`](../../symbols/62.md#sym-620359d989974d81c5e3e2a854a5fb4831814dfc): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L202)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L54)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L66)
- [`InitCommonControlsEx`](../../symbols/3f.md#sym-3f7081e86d4f6f3bb1782fa8c5828fc6d04f940d): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L76)
- [`InitInstance`](../../symbols/44.md#sym-4495e6e4e4365898bc06d96b6077c3b9b8fa0513): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L78)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L57), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L61)
- [`LOADFILE`](../../symbols/9d.md#sym-9dc9a1b45ef46a69b316413d6cbaf56a004296dd): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L110)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L59)
- [`LoadStdProfileSettings`](../../symbols/92.md#sym-92e0d68c403ac8c29eb482b33cc848c38916891b): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L101)
- [`ON_COMMAND`](../../symbols/8a.md#sym-8aab9dd3125e41b0b7e5e4b04b4b5130ce59eb4f): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L27)
- [`ParseCommandLine`](../../symbols/a2.md#sym-a20f0393958a6eb0332862250c18d900370d3eda): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L127)
- [`PeekMessage`](../../symbols/38.md#sym-3856a628a0f6ddad07e935aa91c75b8146aad564): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L200)
- [`PostMessage`](../../symbols/97.md#sym-97a5da78c32cce53487e67066f0527558231a139): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L220)
- [`ProcessShellCommand`](../../symbols/31.md#sym-31ab54d5801f9befc8a074728572b5a4ed963d42): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L133)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L117), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L118), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L119)
- [`Render3DEnvironment`](../../symbols/e8.md#sym-e8fb894b2095e3420ec191512dedb7938d640087): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L218)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L59)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L63)
- [`SetPath`](../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L107)
- [`SetRegistryKey`](../../symbols/a6.md#sym-a60c21d2b1c864b2e6b636b2f19516523e3d89a0): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L100)
- [`ShowWindow`](../../symbols/d5.md#sym-d56b1a05627f363e9a4631de31e5edeed95f8f7f): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L137)
- [`TranslateMessage`](../../symbols/f1.md#sym-f1813b80fbcdf059e59a05e06931a914d98e2903): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L208)
- [`UpdateWindow`](../../symbols/fc.md#sym-fc3a718c839e0d06108118f55ce3a92f5f9881dd): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L138)
- [`WaitMessage`](../../symbols/b9.md#sym-b9b8910080bfb57d646b986e2646d304de9e0ed8): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L225)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L38), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L100)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L39)
- [`strcat`](../../symbols/4a.md#sym-4ad96f473a804e5077780e51723c447b2926c7e1): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L106)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L66), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L105)
- [`string`](../../symbols/ec.md#sym-ecb252044b5ea0f679ee78ec1a12904739e2904d): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L38)

## Lexical fallback (review macro or parser coverage)
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L114) `CSingleDocTemplate* pDocTemplate;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L163) `enum { IDD = IDD_ABOUTBOX };`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L166) `virtual void DoDataExchange(CDataExchange* pDX);`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L177) `void CAboutDlg::DoDataExchange(CDataExchange* pDX)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L211) `else`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.cpp#L223) `else`
