# RanSource/EditorNpcAction/EditorNpcActionDlg.cpp

Source: [RanSource/EditorNpcAction/EditorNpcActionDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp)

- Encoding: `utf-8-sig`; lines: 268
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/EditorNpcAction/EditorNpcAction.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L6) `EditorNpcAction.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcAction.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L7) `EditorNpcActionDlg.h` — relative-exact: [RanSource/EditorNpcAction/EditorNpcActionDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L8) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L10) `SheetWithTab.h` — relative-exact: [RanSource/EditorNpcAction/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/SheetWithTab.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L11) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L12) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L13) `../Lib_Engine/Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)

## Types, fields, declarations, enumerators and macros
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L17-L18) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L16) `#ifdef _DEBUG`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L17) `#define new DEBUG_NEW`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L18) `#endif`

## Function list
- [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L26-L31) `CEditorNpcActionDlg::CEditorNpcActionDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorNpcActionDlg::IDD, pParent)` → [`CEditorNpcActionDlg`](../../symbols/5e.md#sym-5ee2a8c9ea7c5d3d91f8060348b2d7cb70d9e538)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L33-L36) `void CEditorNpcActionDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L54–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L54-L106) `BOOL CEditorNpcActionDlg::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L112–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L112-L135) `void CEditorNpcActionDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L139-L142) `HCURSOR CEditorNpcActionDlg::OnQueryDragIcon()` → [`OnQueryDragIcon`](../../symbols/d3.md#sym-d3ccdbec513bfee5526947c376d3199475ea5699)
- [L144–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L144-L149) `void CEditorNpcActionDlg::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L151–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L151-L177) `void CEditorNpcActionDlg::OnClose()` → [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606)
- [L179–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L179-L186) `void CEditorNpcActionDlg::EnableSaveLoad( BOOL bENABLE )` → [`EnableSaveLoad`](../../symbols/f1.md#sym-f16d25582e2cbe43e9422813925dc28d6e649737)
- [L188–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L188-L191) `void CEditorNpcActionDlg::OnBnClickedNtkNew()` → [`OnBnClickedNtkNew`](../../symbols/60.md#sym-60ff7488cba1b5829f076cbca350a9ef884a6da4)
- [L193–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L193-L196) `void CEditorNpcActionDlg::OnBnClickedNtkLoad()` → [`OnBnClickedNtkLoad`](../../symbols/e5.md#sym-e5c15508c08bf37909ce3c6b2a82c099d85c421e)
- [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L198-L201) `void CEditorNpcActionDlg::OnBnClickedNtkSave()` → [`OnBnClickedNtkSave`](../../symbols/da.md#sym-dac9eacfb3d3c774b47804e9437d1e91c6e8330e)
- [L203–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L203-L206) `void CEditorNpcActionDlg::OnBnClickedButtonNtkSaveall()` → [`OnBnClickedButtonNtkSaveall`](../../symbols/75.md#sym-75e54a9ceed80293090e2809f7a9502e7b411e0c)
- [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L208-L211) `void CEditorNpcActionDlg::OnBnClickedButtonNtkClasscnv()` → [`OnBnClickedButtonNtkClasscnv`](../../symbols/8c.md#sym-8cdadd56b66cd8c1e1e1575eccf08b092e839414)
- [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L213-L216) `void CEditorNpcActionDlg::OnBnClickedButtonNtkDecompileDat()` → [`OnBnClickedButtonNtkDecompileDat`](../../symbols/55.md#sym-55d07816196a42e0974549667aed06325d387684)
- [L218–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L218-L268) `void CEditorNpcActionDlg::DecompileDat()` → [`DecompileDat`](../../symbols/09.md#sym-09f366a9a439dbe57b0ef3f49d97118b12cbc078)

### CEditorNpcActionDlg::CEditorNpcActionDlg — [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L26-L31)

`CEditorNpcActionDlg::CEditorNpcActionDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorNpcActionDlg::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L29) **assignment_expression** `m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L29) **call_expression** `AfxGetApp()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L29) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L30) **assignment_expression** `m_strFileName = "<string>"`

### CEditorNpcActionDlg::DoDataExchange — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L33-L36)

`void CEditorNpcActionDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L35) **call_expression** `CDialog::DoDataExchange(pDX)`

### CEditorNpcActionDlg::OnInitDialog — [L54–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L54-L106)

`BOOL CEditorNpcActionDlg::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L56) **call_expression** `CDialog::OnInitDialog()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L60) **call_expression** `SetIcon(m_hIcon, TRUE)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L61) **call_expression** `SetIcon(m_hIcon, FALSE)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L66) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L67) **call_expression** `::AfxGetInstanceHandle()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L67) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L68) **assignment_expression** `strAppPath = szPath`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L70) **call_expression** `strAppPath.IsEmpty()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L70) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L70) **unary_expression** `!strAppPath.IsEmpty()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L72) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L72) **init_declarator** `dwFind = strAppPath.ReverseFind ( "<string>" )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L73) **binary_expression** `dwFind != -1`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L73) **if_statement** `if ( dwFind != -1 )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L75) **assignment_expression** `m_strAppPath = strAppPath.Left ( dwFind )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L75) **call_expression** `strAppPath.Left ( dwFind )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L77) **call_expression** `m_strAppPath.IsEmpty()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L77) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L77) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L78) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L78) **call_expression** `m_strAppPath.GetAt(0)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L78) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L79) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L79) **binary_expression** `m_strAppPath.GetLength() - 1`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L79) **call_expression** `m_strAppPath.GetLength()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L79) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L81) **call_expression** `m_strAppPath.GetString()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L81) **call_expression** `strcpy ( m_szAppPath, m_strAppPath.GetString() )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L85) **call_expression** `RANPARAM::LOAD( m_szAppPath )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L86) **call_expression** `GMTOOL::Create(m_strAppPath.GetString())`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L86) **call_expression** `m_strAppPath.GetString()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L89) **init_declarator** `* pWnd = NULL`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L91) **assignment_expression** `pWnd = GetDlgItem ( IDC_STATIC_TOOL )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L91) **call_expression** `GetDlgItem ( IDC_STATIC_TOOL )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L92) **call_expression** `pWnd->GetWindowRect ( SheetRect )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L93) **call_expression** `ScreenToClient ( &SheetRect )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L95) **init_declarator** `logfont = {0}`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L97) **call_expression** `GetFont()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L97) **init_declarator** `* pFont = GetFont()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L98) **call_expression** `pFont->GetLogFont( &logfont )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L98) **if_statement** `if ( pFont )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L100) **assignment_expression** `m_pSheetTab = new CsheetWithTab ( SheetRect, logfont, this )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L100) **new_expression** `new CsheetWithTab ( SheetRect, logfont, this )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L101) **binary_expression** `WS_CHILD\|WS_VISIBLE`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L101) **binary_expression** `WS_CHILD\|WS_VISIBLE\|WS_TABSTOP`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L101) **call_expression** `m_pSheetTab->Create( this, WS_CHILD\|WS_VISIBLE\|WS_TABSTOP, 0 )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L102) **call_expression** `m_pSheetTab->ModifyStyleEx (0, WS_EX_CONTROLPARENT)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L103) **call_expression** `m_pSheetTab->SetActivePage ( PAGE_TABLE )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L105) **return_statement** `return TRUE;`

### CEditorNpcActionDlg::OnPaint — [L112–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L112-L135)

`void CEditorNpcActionDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L114) **call_expression** `IsIconic()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L114) **if_statement** `if (IsIconic())`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L116) **init_declarator** `dc(this)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L118) **call_expression** `SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L118) **call_expression** `dc.GetSafeHdc()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L118) **call_expression** `reinterpret_cast<WPARAM>(dc.GetSafeHdc())`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L121) **call_expression** `GetSystemMetrics(SM_CXICON)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L121) **init_declarator** `cxIcon = GetSystemMetrics(SM_CXICON)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L122) **call_expression** `GetSystemMetrics(SM_CYICON)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L122) **init_declarator** `cyIcon = GetSystemMetrics(SM_CYICON)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L124) **call_expression** `GetClientRect(&rect)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L125) **binary_expression** `(rect.Width() - cxIcon + 1) / 2`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L125) **binary_expression** `rect.Width() - cxIcon`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L125) **binary_expression** `rect.Width() - cxIcon + 1`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L125) **call_expression** `rect.Width()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L125) **init_declarator** `x = (rect.Width() - cxIcon + 1) / 2`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L126) **binary_expression** `(rect.Height() - cyIcon + 1) / 2`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L126) **binary_expression** `rect.Height() - cyIcon`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L126) **binary_expression** `rect.Height() - cyIcon + 1`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L126) **call_expression** `rect.Height()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L126) **init_declarator** `y = (rect.Height() - cyIcon + 1) / 2`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L129) **call_expression** `dc.DrawIcon(x, y, m_hIcon)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L133) **call_expression** `CDialog::OnPaint()`

### CEditorNpcActionDlg::OnQueryDragIcon — [L139–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L139-L142)

`HCURSOR CEditorNpcActionDlg::OnQueryDragIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L141) **call_expression** `static_cast<HCURSOR>(m_hIcon)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L141) **return_statement** `return static_cast<HCURSOR>(m_hIcon);`

### CEditorNpcActionDlg::PostNcDestroy — [L144–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L144-L149)

`void CEditorNpcActionDlg::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L146) **call_expression** `SAFE_DELETE ( m_pSheetTab )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L147) **call_expression** `GMTOOL::CleanUp()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L148) **call_expression** `CDialog::PostNcDestroy()`

### CEditorNpcActionDlg::OnClose — [L151–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L151-L177)

`void CEditorNpcActionDlg::OnClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L153) **call_expression** `m_pSheetTab->GetDialogueSet()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L153) **call_expression** `m_pSheetTab->GetDialogueSet()->IsModify()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L153) **if_statement** `if ( m_pSheetTab->GetDialogueSet()->IsModify() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L155) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNOCANCEL )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L155) **init_declarator** `nret = MessageBox ( "<string>", "<string>", MB_YESNOCANCEL )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L156) **switch_statement** `switch ( nret )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L158) **case_statement** `case IDYES`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L159) **call_expression** `DoSave ()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L159) **if_statement** `if ( !DoSave () )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L159) **return_statement** `return;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L159) **unary_expression** `!DoSave ()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L160) **break_statement** `break;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L162) **case_statement** `case IDNO`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L163) **break_statement** `break;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L165) **case_statement** `case IDCANCEL`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L166) **return_statement** `return;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L170) **binary_expression** `m_pSheetTab && m_pSheetTab->GetActiveIndex()!=PAGE_TABLE`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L170) **binary_expression** `m_pSheetTab->GetActiveIndex()!=PAGE_TABLE`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L170) **call_expression** `m_pSheetTab->GetActiveIndex()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L170) **if_statement** `if ( m_pSheetTab && m_pSheetTab->GetActiveIndex()!=PAGE_TABLE )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L172) **call_expression** `MessageBox ( "<string>", "<string>", MB_OK )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L173) **return_statement** `return;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L176) **call_expression** `CDialog::OnClose()`

### CEditorNpcActionDlg::EnableSaveLoad — [L179–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L179-L186)

`void CEditorNpcActionDlg::EnableSaveLoad( BOOL bENABLE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L181) **init_declarator** `dwBUTTON[] = { ID_NTK_NEW, ID_NTK_LOAD, ID_NTK_SAVE, IDC_BUTTON_NTK_SAVEALL, IDC_BUTTON_NTK_CLASSCNV }`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L182) **binary_expression** `sizeof(dwBUTTON)/sizeof(DWORD)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L182) **init_declarator** `dwBUTTONNUM = sizeof(dwBUTTON)/sizeof(DWORD)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L182) **sizeof_expression** `sizeof(DWORD)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L182) **sizeof_expression** `sizeof(dwBUTTON)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L184) **binary_expression** `i<dwBUTTONNUM`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L184) **for_statement** `for ( DWORD i=0; i<dwBUTTONNUM; ++i )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L184) **init_declarator** `i=0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L184) **update_expression** `++i`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L185) **call_expression** `SetWin_Enable( this, dwBUTTON[i], bENABLE )`

### CEditorNpcActionDlg::OnBnClickedNtkNew — [L188–191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L188-L191)

`void CEditorNpcActionDlg::OnBnClickedNtkNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L190) **call_expression** `DoNew()`

### CEditorNpcActionDlg::OnBnClickedNtkLoad — [L193–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L193-L196)

`void CEditorNpcActionDlg::OnBnClickedNtkLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L195) **call_expression** `DoLoad()`

### CEditorNpcActionDlg::OnBnClickedNtkSave — [L198–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L198-L201)

`void CEditorNpcActionDlg::OnBnClickedNtkSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L200) **call_expression** `DoSave()`

### CEditorNpcActionDlg::OnBnClickedButtonNtkSaveall — [L203–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L203-L206)

`void CEditorNpcActionDlg::OnBnClickedButtonNtkSaveall()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L205) **call_expression** `SaveAll()`

### CEditorNpcActionDlg::OnBnClickedButtonNtkClasscnv — [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L208-L211)

`void CEditorNpcActionDlg::OnBnClickedButtonNtkClasscnv()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L210) **call_expression** `ClassConvert()`

### CEditorNpcActionDlg::OnBnClickedButtonNtkDecompileDat — [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L213-L216)

`void CEditorNpcActionDlg::OnBnClickedButtonNtkDecompileDat()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L215) **call_expression** `DecompileDat()`

### CEditorNpcActionDlg::DecompileDat — [L218–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L218-L268)

`void CEditorNpcActionDlg::DecompileDat()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L220) **init_declarator** `szFilter = "<string>"`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L221) **binary_expression** `OFN_HIDEREADONLY \| OFN_OVERWRITEPROMPT`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L221) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY \| OFN_OVERWRITEPROMPT, szFilter, this )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L223) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = CNpcDialogueSet::GetPath ()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L223) **call_expression** `CNpcDialogueSet::GetPath ()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L224) **binary_expression** `dlg.DoModal() == IDOK`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L224) **call_expression** `dlg.DoModal()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L224) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L227) **call_expression** `CNpcDialogueSet::GetPath()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L227) **call_expression** `dlg.GetFileName()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L227) **call_expression** `strFilePath.Format ( "<string>", CNpcDialogueSet::GetPath(), dlg.GetFileName() )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L231) **call_expression** `SFile.OpenFile ( FOT_READ, strFilePath.GetString() )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L231) **call_expression** `strFilePath.GetString()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L231) **if_statement** `if ( !SFile.OpenFile ( FOT_READ, strFilePath.GetString() ) )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L231) **unary_expression** `!SFile.OpenFile ( FOT_READ, strFilePath.GetString() )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L232) **return_statement** `return;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L234) **init_declarator** `_wVer(0)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L235) **init_declarator** `_wNum(0)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L237) **binary_expression** `SFile >> _wVer`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L238) **binary_expression** `SFile >> _wNum`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L240) **init_declarator** `nCnt = 0`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L242) **binary_expression** `i<_wNum`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L242) **for_statement** `for( WORD i=0; i<_wNum; ++i )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L242) **init_declarator** `i=0`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L242) **update_expression** `++i`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L245) **call_expression** `mTalk.ResetModified ()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L246) **call_expression** `mTalk.RemoveAllDialogue ()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L248) **init_declarator** `_wInnerVer(0)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L249) **binary_expression** `SFile >> _wInnerVer`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L250) **switch_statement** `switch( _wInnerVer )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L252) **case_statement** `case 0x16`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L254) **call_expression** `mTalk.LOAD_0016( SFile )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L254) **init_declarator** `bOK = mTalk.LOAD_0016( SFile )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L255) **if_statement** `if ( bOK )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L258) **call_expression** `CNpcDialogueSet::GetPath()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L258) **call_expression** `mTalk.m_strFileName.GetString()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L258) **call_expression** `strSavePath.Format ( "<string>", CNpcDialogueSet::GetPath(), mTalk.m_strFileName.GetString() )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L259) **call_expression** `mTalk.Save( strSavePath.GetString() )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L259) **call_expression** `strSavePath.GetString()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L259) **init_declarator** `bSAVE = mTalk.Save( strSavePath.GetString() )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L260) **if_statement** `if ( bSAVE )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L260) **update_expression** `nCnt++`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L262) **break_statement** `break;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L266) **call_expression** `CDebugSet::MsgBox( "<string>", _wNum, nCnt )`

## Global, member initializer and inline expression evidence
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L38) **call_expression** `BEGIN_MESSAGE_MAP(CEditorNpcActionDlg, CDialog)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L39) **call_expression** `ON_WM_PAINT()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L40) **call_expression** `ON_WM_QUERYDRAGICON()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L41) **call_expression** `ON_WM_CLOSE()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L43) **call_expression** `ON_BN_CLICKED(ID_NTK_NEW, OnBnClickedNtkNew)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L44) **call_expression** `ON_BN_CLICKED(ID_NTK_LOAD, OnBnClickedNtkLoad)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L45) **call_expression** `ON_BN_CLICKED(ID_NTK_SAVE, OnBnClickedNtkSave)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NTK_SAVEALL, OnBnClickedButtonNtkSaveall)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NTK_CLASSCNV, OnBnClickedButtonNtkClasscnv)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NTK_DECOMPILE_DAT, OnBnClickedButtonNtkDecompileDat)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L49) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L29)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L67)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L38)
- [`ClassConvert`](../../symbols/76.md#sym-761da54c88faa5f8abbc4f49a2909c936314dd42): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L210)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L147)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L86), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L101)
- [`DecompileDat`](../../symbols/09.md#sym-09f366a9a439dbe57b0ef3f49d97118b12cbc078): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L215)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L35)
- [`DoLoad`](../../symbols/fa.md#sym-fa3948838370396dd7ca77ff1d59edc184963aa8): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L195)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L224)
- [`DoNew`](../../symbols/0e.md#sym-0ef92721ad24fc0050d01637b65592902a2cf2b5): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L190)
- [`DoSave`](../../symbols/93.md#sym-93d3cf09691a4c28cc1e026347667aa840dbc05c): [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L159), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L200)
- [`DrawIcon`](../../symbols/39.md#sym-39de99edaaf5fe8429dcfdd60f83f283827193ab): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L129)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L49)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L227), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L258)
- [`GetActiveIndex`](../../symbols/bf.md#sym-bffca15f8e5105d4465fe3579a92b3f4feb23fef): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L170)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L78)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L124)
- [`GetDialogueSet`](../../symbols/a7.md#sym-a7806c95d51a33a7d3a353c0cfd7c03d67086edc): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L153)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L91)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L227)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L97)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L79)
- [`GetLogFont`](../../symbols/b8.md#sym-b8d821b4370e0a0d75b0b5b934144b9f1e0e0276): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L98)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L67)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L223), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L227), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L258)
- [`GetSafeHdc`](../../symbols/a5.md#sym-a584867380ca81f184e33ccf851b835816fedbd2): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L118)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L81), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L86), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L231), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L258), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L259)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L122)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L92)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L126)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L70), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L77)
- [`IsIconic`](../../symbols/be.md#sym-beb1e0a143b8c79f476c5f7c97b58f84a7ffb2e3): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L114)
- [`IsModify`](../../symbols/e1.md#sym-e11f0ecbbdc56c1647142d0725126271974de224): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L153)
- [`LOAD`](../../symbols/97.md#sym-97eb8c80f7fd9d9f6120c3bffd79e5e23e575196): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L85)
- [`LOAD_0016`](../../symbols/22.md#sym-2219b4674423694b2953d8b14c3716d404578fff): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L254)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L75)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L29)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L155), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L172)
- [`ModifyStyleEx`](../../symbols/44.md#sym-44b5a1a7af274817f059f26ea3ea6ba29d94a5b8): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L102)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L266)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L48)
- [`ON_WM_CLOSE`](../../symbols/2f.md#sym-2fa458daf15162f136c8b2e23a56db2b3cedef08): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L41)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L39)
- [`ON_WM_QUERYDRAGICON`](../../symbols/91.md#sym-919bfc6934f48732cf559e36f2a9c62e171cf2de): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L40)
- [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L176)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L56)
- [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L133)
- [`OpenFile`](../../symbols/f8.md#sym-f89511e6449f4d72c17e5b2730171b3d593b5ed7): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L231)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L148)
- [`RemoveAllDialogue`](../../symbols/7b.md#sym-7b8f320691a009d52180678116200cb73a8b3364): [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L246)
- [`ResetModified`](../../symbols/e0.md#sym-e0e751f2b26460da623a0497510c551e3d70edf6): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L245)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L72)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L79)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L146)
- [`Save`](../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L259)
- [`SaveAll`](../../symbols/5c.md#sym-5c56479594119aae5ff2972bc9f3b27bcbc3817f): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L205)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L93)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L118)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L103)
- [`SetIcon`](../../symbols/7f.md#sym-7facb23b66c919a81669ec3218cc17763f695d73): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L61)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L185)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L125)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L118)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L141)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L81)

## Lexical fallback (review macro or parser coverage)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L26) `CEditorNpcActionDlg::CEditorNpcActionDlg(CWnd* pParent )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L33) `void CEditorNpcActionDlg::DoDataExchange(CDataExchange* pDX)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/EditorNpcActionDlg.cpp#L131) `else`
