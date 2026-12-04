# RanSource/GMTool/GMToolDlg.cpp

Source: [RanSource/GMTool/GMToolDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp)

- Encoding: `utf-8-sig`; lines: 231
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L6) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L7) `GMToolDlg.h` — relative-exact: [RanSource/GMTool/GMToolDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L8) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L11) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L12) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L13) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L14) `Logic/GMToolConfig.h` — relative-exact: [RanSource/GMTool/Logic/GMToolConfig.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolConfig.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L16) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L17) `logic/GMToolPresetItem.h` — relative-casefold: [RanSource/GMTool/Logic/GMToolPresetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetItem.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L18) `logic/GMToolPresetSkill.h` — relative-casefold: [RanSource/GMTool/Logic/GMToolPresetSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetSkill.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L19) `Logic/GMToolLogs.h` — relative-exact: [RanSource/GMTool/Logic/GMToolLogs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolLogs.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L20) `Logic/GMToolOdbcBase.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L21) `DlgConfig.h` — relative-exact: [RanSource/GMTool/DlgConfig.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgConfig.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L23) `DlgPresetItem.h` — relative-exact: [RanSource/GMTool/DlgPresetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetItem.h)
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L24) `DlgPresetSkill.h` — relative-exact: [RanSource/GMTool/DlgPresetSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.h)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L25) `SheetWithTab.h` — relative-exact: [RanSource/GMTool/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SheetWithTab.h)
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L26) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Types, fields, declarations, enumerators and macros
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L30-L31) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L29) `#ifdef _DEBUG`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L30) `#define new DEBUG_NEW`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L31) `#endif`

## Function list
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L36-L40) `CGMToolDlg::CGMToolDlg(CWnd* pParent /*=NULL*/) : CDialog(CGMToolDlg::IDD, pParent)` → [`CGMToolDlg`](../../symbols/21.md#sym-216ff1756058607ee89cb45ec0114dd8366dbeb8)
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L42-L45) `void CGMToolDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L57–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L57-L126) `BOOL CGMToolDlg::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L128–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L128-L137) `void CGMToolDlg::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L143–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L143-L166) `void CGMToolDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L170-L173) `HCURSOR CGMToolDlg::OnQueryDragIcon()` → [`OnQueryDragIcon`](../../symbols/d3.md#sym-d3ccdbec513bfee5526947c376d3199475ea5699)
- [L177–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L177-L215) `void CGMToolDlg::OnBnClickedMainpageButtonSetting()` → [`OnBnClickedMainpageButtonSetting`](../../symbols/ae.md#sym-ae61a5d2832df7e199352993b703434f0348a6c2)
- [L217–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L217-L231) `void CGMToolDlg::OnClose()` → [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606)

### CGMToolDlg::CGMToolDlg — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L36-L40)

`CGMToolDlg::CGMToolDlg(CWnd* pParent /*=NULL*/) : CDialog(CGMToolDlg::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L39) **assignment_expression** `m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L39) **call_expression** `AfxGetApp()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L39) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`

### CGMToolDlg::DoDataExchange — [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L42-L45)

`void CGMToolDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L44) **call_expression** `CDialog::DoDataExchange(pDX)`

### CGMToolDlg::OnInitDialog — [L57–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L57-L126)

`BOOL CGMToolDlg::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L59) **call_expression** `CDialog::OnInitDialog()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L63) **call_expression** `SetIcon(m_hIcon, TRUE)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L64) **call_expression** `SetIcon(m_hIcon, FALSE)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L69) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L70) **call_expression** `::AfxGetInstanceHandle()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L70) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L71) **assignment_expression** `strAppPath = szPath`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L73) **call_expression** `strAppPath.IsEmpty()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L73) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L73) **unary_expression** `!strAppPath.IsEmpty()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L74) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L74) **init_declarator** `dwFind = strAppPath.ReverseFind ( "<string>" )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L75) **binary_expression** `dwFind != -1`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L75) **if_statement** `if ( dwFind != -1 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L76) **assignment_expression** `m_strAppPath = strAppPath.Left ( dwFind )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L76) **call_expression** `strAppPath.Left ( dwFind )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L78) **call_expression** `m_strAppPath.IsEmpty()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L78) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L78) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L79) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L79) **call_expression** `m_strAppPath.GetAt(0)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L79) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L80) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L80) **binary_expression** `m_strAppPath.GetLength() - 1`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L80) **call_expression** `m_strAppPath.GetLength()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L80) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L82) **call_expression** `m_strAppPath.GetString()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L82) **call_expression** `strcpy ( m_szAppPath, m_strAppPath.GetString() )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L86) **call_expression** `RANPARAM::LOAD ( m_szAppPath )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L88) **call_expression** `CGMToolPresetItem::GetInstance()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L88) **call_expression** `CGMToolPresetItem::GetInstance().SetPath( m_szAppPath )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L89) **call_expression** `CGMToolPresetItem::GetInstance()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L89) **call_expression** `CGMToolPresetItem::GetInstance().PresetLoad()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L91) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L91) **call_expression** `CGMToolPresetSkill::GetInstance().SetPath( m_szAppPath )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L92) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L92) **call_expression** `CGMToolPresetSkill::GetInstance().PresetLoad()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L94) **call_expression** `DxResponseMan::GetInstance()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L94) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L95) **call_expression** `GMTOOL::Create(m_strAppPath.GetString())`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L95) **call_expression** `m_strAppPath.GetString()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L97) **call_expression** `GMTOOL_GLOBAL::gmtoolMapList.LoadMapsListFile( "<string>" )`
- [L100–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L100-L103) **call_expression** `strWELCOME.Format( "<string>", GMTOOL_GLOBAL::strUserLevelIndex[ UserTypeToIndex( (EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType ) ].c_str(), GMTOOL_CONFIG::m_dwLoginID, GMTOOL_CONFIG::m_szLoginUser )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L101) **call_expression** `GMTOOL_GLOBAL::strUserLevelIndex[ UserTypeToIndex( (EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType ) ].c_str()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L101) **call_expression** `UserTypeToIndex( (EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L101) **cast_expression** `(EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L104) **call_expression** `SetWin_Text( this, IDC_EDIT_GM_INFO, strWELCOME.GetString() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L104) **call_expression** `strWELCOME.GetString()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L106) **call_expression** `SetWin_Combo_Init( this, IDC_MAINPAGE_COMBO_SETTING, GMTOOL_GLOBAL::strMainPageSettingsType, MAINPAGE_SETTINGS_TYPE_SIZE )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L111) **assignment_expression** `pWnd = GetDlgItem ( IDC_GMTOOL_MAIN_STATIC )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L111) **call_expression** `GetDlgItem ( IDC_GMTOOL_MAIN_STATIC )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L112) **call_expression** `pWnd->GetWindowRect ( SheetRect )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L113) **call_expression** `ScreenToClient ( &SheetRect )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L114) **init_declarator** `logfont = {0}`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L116) **call_expression** `GetFont()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L116) **init_declarator** `* pFont = GetFont()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L117) **call_expression** `pFont->GetLogFont( &logfont )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L117) **if_statement** `if ( pFont )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L119) **assignment_expression** `m_pSheetTab = new CsheetWithTab ( SheetRect, logfont, this )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L119) **new_expression** `new CsheetWithTab ( SheetRect, logfont, this )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L120) **binary_expression** `WS_CHILD\|WS_VISIBLE`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L120) **binary_expression** `WS_CHILD\|WS_VISIBLE\|WS_TABSTOP`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L120) **call_expression** `m_pSheetTab->Create( this, WS_CHILD\|WS_VISIBLE\|WS_TABSTOP, 0 )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L121) **call_expression** `m_pSheetTab->ModifyStyleEx (0, WS_EX_CONTROLPARENT)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L122) **call_expression** `m_pSheetTab->InitPages()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L125) **return_statement** `return TRUE;`

### CGMToolDlg::PostNcDestroy — [L128–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L128-L137)

`void CGMToolDlg::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L130) **call_expression** `SAFE_DELETE ( m_pSheetTab )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L132) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L132) **call_expression** `CGMToolOdbcBase::GetInstance()->DatabaseClose()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L133) **call_expression** `DxResponseMan::GetInstance()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L133) **call_expression** `DxResponseMan::GetInstance().FinalCleanup ()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L134) **call_expression** `GMTOOL::CleanUp ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L136) **call_expression** `CDialog::PostNcDestroy()`

### CGMToolDlg::OnPaint — [L143–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L143-L166)

`void CGMToolDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L145) **call_expression** `IsIconic()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L145) **if_statement** `if (IsIconic())`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L147) **init_declarator** `dc(this)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L149) **call_expression** `SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L149) **call_expression** `dc.GetSafeHdc()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L149) **call_expression** `reinterpret_cast<WPARAM>(dc.GetSafeHdc())`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L152) **call_expression** `GetSystemMetrics(SM_CXICON)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L152) **init_declarator** `cxIcon = GetSystemMetrics(SM_CXICON)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L153) **call_expression** `GetSystemMetrics(SM_CYICON)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L153) **init_declarator** `cyIcon = GetSystemMetrics(SM_CYICON)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L155) **call_expression** `GetClientRect(&rect)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L156) **binary_expression** `(rect.Width() - cxIcon + 1) / 2`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L156) **binary_expression** `rect.Width() - cxIcon`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L156) **binary_expression** `rect.Width() - cxIcon + 1`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L156) **call_expression** `rect.Width()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L156) **init_declarator** `x = (rect.Width() - cxIcon + 1) / 2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L157) **binary_expression** `(rect.Height() - cyIcon + 1) / 2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L157) **binary_expression** `rect.Height() - cyIcon`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L157) **binary_expression** `rect.Height() - cyIcon + 1`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L157) **call_expression** `rect.Height()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L157) **init_declarator** `y = (rect.Height() - cyIcon + 1) / 2`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L160) **call_expression** `dc.DrawIcon(x, y, m_hIcon)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L164) **call_expression** `CDialog::OnPaint()`

### CGMToolDlg::OnQueryDragIcon — [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L170-L173)

`HCURSOR CGMToolDlg::OnQueryDragIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L172) **call_expression** `static_cast<HCURSOR>(m_hIcon)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L172) **return_statement** `return static_cast<HCURSOR>(m_hIcon);`

### CGMToolDlg::OnBnClickedMainpageButtonSetting — [L177–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L177-L215)

`void CGMToolDlg::OnBnClickedMainpageButtonSetting()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L179) **call_expression** `UserTypeToIndex( (EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L179) **cast_expression** `(EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L179) **init_declarator** `emUserTypeIndex = UserTypeToIndex( (EMUSERTYPE) GMTOOL_CONFIG::m_wLoginType )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L180) **binary_expression** `emUserTypeIndex != USERLEVEL_INDEX_ADMINISTRATOR`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L180) **if_statement** `if ( emUserTypeIndex != USERLEVEL_INDEX_ADMINISTRATOR )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L181) **call_expression** `CDebugSet::MsgBoxAfx( "<string>", GMTOOL_GLOBAL::strUserLevelIndex[USERLEVEL_INDEX_ADMINISTRATOR].c_str() )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L181) **call_expression** `GMTOOL_GLOBAL::strUserLevelIndex[USERLEVEL_INDEX_ADMINISTRATOR].c_str()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L182) **return_statement** `return;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L185) **call_expression** `GetWin_Combo_Sel( this, IDC_MAINPAGE_COMBO_SETTING )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L185) **call_expression** `static_cast<MAINPAGE_SETTINGS_TYPE> ( GetWin_Combo_Sel( this, IDC_MAINPAGE_COMBO_SETTING ))`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L185) **init_declarator** `emType = static_cast<MAINPAGE_SETTINGS_TYPE> ( GetWin_Combo_Sel( this, IDC_MAINPAGE_COMBO_SETTING ))`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L186) **switch_statement** `switch ( emType )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L188) **case_statement** `case MAINPAGE_SETTINGS_TYPE_TOOL`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L191) **binary_expression** `dlg.DoModal() == IDOK`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L191) **call_expression** `dlg.DoModal()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L191) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L192) **call_expression** `GMTOOL_CONFIG::SettingsSave()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L193) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L195) **break_statement** `break;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L197) **case_statement** `case MAINPAGE_SETTINGS_TYPE_ITEMPRESET`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L200) **binary_expression** `dlg.DoModal() == IDOK`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L200) **call_expression** `dlg.DoModal()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L200) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L201) **call_expression** `CGMToolPresetItem::GetInstance()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L201) **call_expression** `CGMToolPresetItem::GetInstance().PresetSave()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L202) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L204) **break_statement** `break;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L206) **case_statement** `case MAINPAGE_SETTINGS_TYPE_SKILLPRESET`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L209) **binary_expression** `dlg.DoModal() == IDOK`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L209) **call_expression** `dlg.DoModal()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L209) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L210) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L210) **call_expression** `CGMToolPresetSkill::GetInstance().PresetSave()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L211) **call_expression** `GMTOOL_LOGS::LogInfo( "<string>" )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L213) **break_statement** `break;`

### CGMToolDlg::OnClose — [L217–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L217-L231)

`void CGMToolDlg::OnClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L219) **if_statement** `if( m_pSheetTab )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L220) **call_expression** `m_pSheetTab->IsDialogAllFree()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L220) **if_statement** `if ( !m_pSheetTab->IsDialogAllFree() )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L220) **unary_expression** `!m_pSheetTab->IsDialogAllFree()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L221) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L221) **call_expression** `GetSafeHwnd()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L222) **return_statement** `return;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L226) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L226) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>")`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L226) **call_expression** `GetSafeHwnd()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L226) **if_statement** `if( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L227) **return_statement** `return;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L230) **call_expression** `CDialog::OnClose()`

## Global, member initializer and inline expression evidence
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L47) **call_expression** `BEGIN_MESSAGE_MAP(CGMToolDlg, CDialog)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L48) **call_expression** `ON_WM_PAINT()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L49) **call_expression** `ON_WM_QUERYDRAGICON()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L50) **call_expression** `ON_WM_CLOSE()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_MAINPAGE_BUTTON_SETTING, OnBnClickedMainpageButtonSetting)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L52) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L39)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L70)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L47)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L134)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L95), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L120)
- [`DatabaseClose`](../../symbols/9d.md#sym-9df2a8e516b30618aaf482e3b7acf6c75382905d): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L132)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L44)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L191), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L200), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L209)
- [`DrawIcon`](../../symbols/39.md#sym-39de99edaaf5fe8429dcfdd60f83f283827193ab): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L160)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L52)
- [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L133)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L100)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L79)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L155)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L111)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L116)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L89), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L92), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L94), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L132), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L133), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L201), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L210)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L80)
- [`GetLogFont`](../../symbols/b8.md#sym-b8d821b4370e0a0d75b0b5b934144b9f1e0e0276): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L117)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L70)
- [`GetSafeHdc`](../../symbols/a5.md#sym-a584867380ca81f184e33ccf851b835816fedbd2): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L149)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L221), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L226)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L82), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L95), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L104)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L152), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L153)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L185)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L112)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L157)
- [`InitPages`](../../symbols/23.md#sym-23088dfa4bbcc9eef9105b99592e6ded5ee38ad9): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L122)
- [`IsDialogAllFree`](../../symbols/71.md#sym-71aaa9ca8f60cba73c156480ca78a219908a00a6): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L220)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L73), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L78)
- [`IsIconic`](../../symbols/be.md#sym-beb1e0a143b8c79f476c5f7c97b58f84a7ffb2e3): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L145)
- [`LOAD`](../../symbols/97.md#sym-97eb8c80f7fd9d9f6120c3bffd79e5e23e575196): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L86)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L76)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L39)
- [`LoadMapsListFile`](../../symbols/c2.md#sym-c2721a78dfce38398d90e9dd4466de383448e99b): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L97)
- [`LogInfo`](../../symbols/8d.md#sym-8d3bd8066a886e3697e20d1bf5b363f8e3cbad7e): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L193), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L202), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L211)
- [`ModifyStyleEx`](../../symbols/44.md#sym-44b5a1a7af274817f059f26ea3ea6ba29d94a5b8): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L121)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L221)
- [`MsgBoxAfx`](../../symbols/81.md#sym-8195674aacc257e02430726b84a78cec96d1694a): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L181)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L226)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L51)
- [`ON_WM_CLOSE`](../../symbols/2f.md#sym-2fa458daf15162f136c8b2e23a56db2b3cedef08): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L50)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L48)
- [`ON_WM_QUERYDRAGICON`](../../symbols/91.md#sym-919bfc6934f48732cf559e36f2a9c62e171cf2de): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L49)
- [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L230)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L59)
- [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L164)
- [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L94)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L136)
- [`PresetLoad`](../../symbols/9c.md#sym-9cdff7481dcdc9193161ef921624af606e6874ab): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L89), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L92)
- [`PresetSave`](../../symbols/9d.md#sym-9d79fc518db740a6f1d462846c9e7fda3616f5f4): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L201), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L210)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L74)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L80)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L130)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L113)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L149)
- [`SetIcon`](../../symbols/7f.md#sym-7facb23b66c919a81669ec3218cc17763f695d73): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L64)
- [`SetPath`](../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L88), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L91)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L106)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L104)
- [`SettingsSave`](../../symbols/3d.md#sym-3dc8c9b11e95cf786593ae4f175690a178e73b55): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L192)
- [`UserTypeToIndex`](../../symbols/0f.md#sym-0ff375968cd47d96652787ce5c28baae79e9236c): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L101), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L179)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L156)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L101), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L181)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L149)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L172), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L185)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L82)

## Lexical fallback (review macro or parser coverage)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L36) `CGMToolDlg::CGMToolDlg(CWnd* pParent )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L42) `void CGMToolDlg::DoDataExchange(CDataExchange* pDX)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L110) `CWnd *pWnd;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMToolDlg.cpp#L162) `else`
