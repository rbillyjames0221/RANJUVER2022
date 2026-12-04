# RanSource/EditorMobNpc/EditorMobNpcDlg.cpp

Source: [RanSource/EditorMobNpc/EditorMobNpcDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp)

- Encoding: `utf-8-sig`; lines: 342
- Parsed function definitions: 16; syntax errors: 0
- Project membership: [RanSource/EditorMobNpc/EditorMobNpc.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpc.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L6) `EditorMobNpc.h` — relative-exact: [RanSource/EditorMobNpc/EditorMobNpc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpc.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L7) `EditorMobNpcDlg.h` — relative-exact: [RanSource/EditorMobNpc/EditorMobNpcDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L8) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L10) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L11) `GLCrowData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L12) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L13) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L14) `GLStringTable.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLStringTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L15) `SheetWithTab.h` — relative-exact: [RanSource/EditorMobNpc/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/SheetWithTab.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L17) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L21) `#endif`

## Function list
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L29-L33) `CEditorMobNpcDlg::CEditorMobNpcDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorMobNpcDlg::IDD, pParent)` → [`CEditorMobNpcDlg`](../../symbols/40.md#sym-40b550001a1b05e11bbc89622c229c4be1c6c7b4)
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L35-L38) `void CEditorMobNpcDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L57–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L57-L112) `BOOL CEditorMobNpcDlg::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L118–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L118-L141) `void CEditorMobNpcDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L145-L148) `HCURSOR CEditorMobNpcDlg::OnQueryDragIcon()` → [`OnQueryDragIcon`](../../symbols/d3.md#sym-d3ccdbec513bfee5526947c376d3199475ea5699)
- [L150–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L150-L157) `void CEditorMobNpcDlg::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L159–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L159-L185) `bool CEditorMobNpcDlg::DataLoad()` → [`DataLoad`](../../symbols/19.md#sym-1991eb55f82886a68e4e3494c132b29b37b9859a)
- [L187–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L187-L213) `bool CEditorMobNpcDlg::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L215–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L215-L235) `void CEditorMobNpcDlg::OnClose()` → [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606)
- [L237–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L237-L240) `void CEditorMobNpcDlg::OnBnClickedLoadMnsf()` → [`OnBnClickedLoadMnsf`](../../symbols/09.md#sym-097b0c95e1370be4e77aa5f58b4c53112fa58a0f)
- [L242–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L242-L245) `void CEditorMobNpcDlg::OnBnClickedSaveMnsf()` → [`OnBnClickedSaveMnsf`](../../symbols/fc.md#sym-fce65a30a57d8a288c6046c8633ec0df8c59844f)
- [L247–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L247-L260) `void CEditorMobNpcDlg::OnBnClickedLoadCsv()` → [`OnBnClickedLoadCsv`](../../symbols/d5.md#sym-d5dc7b7e007629b59f7aba201d6700c51b064f31)
- [L262–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L262-L266) `void CEditorMobNpcDlg::OnBnClickedSaveCsv()` → [`OnBnClickedSaveCsv`](../../symbols/d7.md#sym-d7a8f798474ac154816cede721233861848ae80c)
- [L268–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L268-L288) `void CEditorMobNpcDlg::OnBnClickedSearch()` → [`OnBnClickedSearch`](../../symbols/aa.md#sym-aafd694c59d93e6705e1bba5938876f362eb554e)
- [L290–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L290-L309) `void CEditorMobNpcDlg::OnBnClickedDivideHp()` → [`OnBnClickedDivideHp`](../../symbols/18.md#sym-186ba124d5c8992b6cf9f4ccc1445abfe33ee67b)
- [L311–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L311-L342) `void CEditorMobNpcDlg::OnBnClickedDivideDamage()` → [`OnBnClickedDivideDamage`](../../symbols/7d.md#sym-7dd282cab46e062c47e5f8e2c6e1fe6b00ad3812)

### CEditorMobNpcDlg::CEditorMobNpcDlg — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L29-L33)

`CEditorMobNpcDlg::CEditorMobNpcDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorMobNpcDlg::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L32) **assignment_expression** `m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L32) **call_expression** `AfxGetApp()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L32) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`

### CEditorMobNpcDlg::DoDataExchange — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L35-L38)

`void CEditorMobNpcDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L37) **call_expression** `CDialog::DoDataExchange(pDX)`

### CEditorMobNpcDlg::OnInitDialog — [L57–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L57-L112)

`BOOL CEditorMobNpcDlg::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L59) **call_expression** `CDialog::OnInitDialog()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L63) **call_expression** `SetIcon(m_hIcon, TRUE)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L64) **call_expression** `SetIcon(m_hIcon, FALSE)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L69) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L70) **call_expression** `::AfxGetInstanceHandle()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L70) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L71) **assignment_expression** `strAppPath = szPath`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L73) **call_expression** `strAppPath.IsEmpty()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L73) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L73) **unary_expression** `!strAppPath.IsEmpty()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L75) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L75) **init_declarator** `dwFind = strAppPath.ReverseFind ( "<string>" )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L76) **binary_expression** `dwFind != -1`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L76) **if_statement** `if ( dwFind != -1 )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L78) **assignment_expression** `m_strAppPath = strAppPath.Left ( dwFind )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L78) **call_expression** `strAppPath.Left ( dwFind )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L80) **call_expression** `m_strAppPath.IsEmpty()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L80) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L80) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L81) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L81) **call_expression** `m_strAppPath.GetAt(0)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L81) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L82) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L82) **binary_expression** `m_strAppPath.GetLength() - 1`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L82) **call_expression** `m_strAppPath.GetLength()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L82) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L84) **call_expression** `m_strAppPath.GetString()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L84) **call_expression** `strcpy ( m_szAppPath, m_strAppPath.GetString() )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L88) **call_expression** `RANPARAM::LOAD( m_szAppPath )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L89) **call_expression** `DxResponseMan::GetInstance()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L89) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L90) **call_expression** `GLCrowDataMan::GetInstance()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L90) **call_expression** `GLCrowDataMan::GetInstance().OneTimeSceneInit()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L92) **call_expression** `GMTOOL::Create ( m_szAppPath )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L96) **assignment_expression** `pWnd = GetDlgItem ( IDC_STATIC_TOOL )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L96) **call_expression** `GetDlgItem ( IDC_STATIC_TOOL )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L97) **call_expression** `pWnd->GetWindowRect ( SheetRect )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L98) **call_expression** `ScreenToClient ( &SheetRect )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L99) **init_declarator** `logfont = {0}`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L101) **call_expression** `GetFont()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L101) **init_declarator** `* pFont = GetFont()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L102) **call_expression** `pFont->GetLogFont( &logfont )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L102) **if_statement** `if ( pFont )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L104) **assignment_expression** `m_pSheetTab = new CsheetWithTab ( SheetRect, logfont, this )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L104) **new_expression** `new CsheetWithTab ( SheetRect, logfont, this )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L105) **binary_expression** `WS_CHILD\|WS_VISIBLE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L105) **binary_expression** `WS_CHILD\|WS_VISIBLE\|WS_TABSTOP`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L105) **call_expression** `m_pSheetTab->Create( this, WS_CHILD\|WS_VISIBLE\|WS_TABSTOP, 0 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L106) **call_expression** `m_pSheetTab->ModifyStyleEx (0, WS_EX_CONTROLPARENT)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L107) **call_expression** `m_pSheetTab->SetActivePage ( PAGE_TREE )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L109) **call_expression** `m_vec.clear()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L111) **return_statement** `return TRUE;`

### CEditorMobNpcDlg::OnPaint — [L118–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L118-L141)

`void CEditorMobNpcDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L120) **call_expression** `IsIconic()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L120) **if_statement** `if (IsIconic())`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L122) **init_declarator** `dc(this)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L124) **call_expression** `SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L124) **call_expression** `dc.GetSafeHdc()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L124) **call_expression** `reinterpret_cast<WPARAM>(dc.GetSafeHdc())`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L127) **call_expression** `GetSystemMetrics(SM_CXICON)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L127) **init_declarator** `cxIcon = GetSystemMetrics(SM_CXICON)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L128) **call_expression** `GetSystemMetrics(SM_CYICON)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L128) **init_declarator** `cyIcon = GetSystemMetrics(SM_CYICON)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L130) **call_expression** `GetClientRect(&rect)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L131) **binary_expression** `(rect.Width() - cxIcon + 1) / 2`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L131) **binary_expression** `rect.Width() - cxIcon`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L131) **binary_expression** `rect.Width() - cxIcon + 1`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L131) **call_expression** `rect.Width()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L131) **init_declarator** `x = (rect.Width() - cxIcon + 1) / 2`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L132) **binary_expression** `(rect.Height() - cyIcon + 1) / 2`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L132) **binary_expression** `rect.Height() - cyIcon`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L132) **binary_expression** `rect.Height() - cyIcon + 1`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L132) **call_expression** `rect.Height()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L132) **init_declarator** `y = (rect.Height() - cyIcon + 1) / 2`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L135) **call_expression** `dc.DrawIcon(x, y, m_hIcon)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L139) **call_expression** `CDialog::OnPaint()`

### CEditorMobNpcDlg::OnQueryDragIcon — [L145–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L145-L148)

`HCURSOR CEditorMobNpcDlg::OnQueryDragIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L147) **call_expression** `static_cast<HCURSOR>(m_hIcon)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L147) **return_statement** `return static_cast<HCURSOR>(m_hIcon);`

### CEditorMobNpcDlg::PostNcDestroy — [L150–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L150-L157)

`void CEditorMobNpcDlg::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L152) **call_expression** `SAFE_DELETE ( m_pSheetTab )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L153) **call_expression** `GLCrowDataMan::GetInstance()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L153) **call_expression** `GLCrowDataMan::GetInstance().FinalCleanup ()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L154) **call_expression** `DxResponseMan::GetInstance()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L154) **call_expression** `DxResponseMan::GetInstance().FinalCleanup ()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L155) **call_expression** `GMTOOL::CleanUp ()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L156) **call_expression** `CDialog::PostNcDestroy()`

### CEditorMobNpcDlg::DataLoad — [L159–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L159-L185)

`bool CEditorMobNpcDlg::DataLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L161) **init_declarator** `szFilter = "<string>"`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L162) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L162) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L164) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L164) **call_expression** `GLOGIC::GetPath ()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L165) **binary_expression** `dlg.DoModal() == IDOK`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L165) **call_expression** `dlg.DoModal()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L165) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167) **call_expression** `GLCrowDataMan::GetInstance()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167) **call_expression** `GLCrowDataMan::GetInstance().LoadFile ( dlg.GetFileName().GetString(), TRUE, TRUE )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167) **call_expression** `dlg.GetFileName()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167) **call_expression** `dlg.GetFileName().GetString()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167) **init_declarator** `hr = GLCrowDataMan::GetInstance().LoadFile ( dlg.GetFileName().GetString(), TRUE, TRUE )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L168) **call_expression** `FAILED ( hr )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L168) **if_statement** `if ( FAILED ( hr ) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L170) **call_expression** `MessageBox ( "<string>" )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L173) **call_expression** `GLStringTable::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L173) **call_expression** `GLStringTable::GetInstance().CLEAR( GLStringTable::CROW )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174) **call_expression** `GLCrowDataMan::GetInstance()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174) **call_expression** `GLStringTable::GetInstance()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174) **call_expression** `GLStringTable::GetInstance().LOADFILE( GLCrowDataMan::GetInstance()._STRINGTABLE, GLStringTable::CROW )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174) **if_statement** `if( !GLStringTable::GetInstance().LOADFILE( GLCrowDataMan::GetInstance()._STRINGTABLE, GLStringTable::CROW ) )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174) **unary_expression** `!GLStringTable::GetInstance().LOADFILE( GLCrowDataMan::GetInstance()._STRINGTABLE, GLStringTable::CROW )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L176) **call_expression** `MessageBox ( "<string>" )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L179) **call_expression** `m_vec.clear()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L181) **if_statement** `if ( m_pSheetTab )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L182) **call_expression** `m_pSheetTab->ActivePageTree( TRUE )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L184) **return_statement** `return true;`

### CEditorMobNpcDlg::DataSave — [L187–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L187-L213)

`bool CEditorMobNpcDlg::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L189) **init_declarator** `szFilter = "<string>"`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L190) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L190) **init_declarator** `dlg(FALSE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L192) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L192) **call_expression** `GLOGIC::GetPath ()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L193) **binary_expression** `dlg.DoModal() == IDOK`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L193) **call_expression** `dlg.DoModal()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L193) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196) **assignment_expression** `hr = GLCrowDataMan::GetInstance().SaveFile ( dlg.GetFileName().GetString() )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196) **call_expression** `GLCrowDataMan::GetInstance()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196) **call_expression** `GLCrowDataMan::GetInstance().SaveFile ( dlg.GetFileName().GetString() )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196) **call_expression** `dlg.GetFileName()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196) **call_expression** `dlg.GetFileName().GetString()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L197) **call_expression** `FAILED ( hr )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L197) **if_statement** `if ( FAILED ( hr ) )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L199) **call_expression** `MessageBox ( "<string>" )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L200) **return_statement** `return false;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L203) **call_expression** `GLStringTable::GetInstance()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L203) **call_expression** `GLStringTable::GetInstance().SAVEFILE( GLStringTable::CROW )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L203) **if_statement** `if ( !GLStringTable::GetInstance().SAVEFILE( GLStringTable::CROW ) )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L203) **unary_expression** `!GLStringTable::GetInstance().SAVEFILE( GLStringTable::CROW )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L205) **call_expression** `MessageBox ( "<string>" )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L206) **return_statement** `return false;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L209) **return_statement** `return true;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L212) **return_statement** `return false;`

### CEditorMobNpcDlg::OnClose — [L215–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L215-L235)

`void CEditorMobNpcDlg::OnClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L217) **call_expression** `GLCrowDataMan::GetInstance()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L217) **call_expression** `GLCrowDataMan::GetInstance().IsModify()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L217) **if_statement** `if ( GLCrowDataMan::GetInstance().IsModify() )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L219) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNOCANCEL )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L219) **init_declarator** `nret = MessageBox ( "<string>", "<string>", MB_YESNOCANCEL )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L220) **switch_statement** `switch ( nret )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L222) **case_statement** `case IDYES`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L223) **call_expression** `DataSave ()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L223) **if_statement** `if ( !DataSave () )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L223) **return_statement** `return;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L223) **unary_expression** `!DataSave ()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L224) **break_statement** `break;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L226) **case_statement** `case IDNO`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L227) **break_statement** `break;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L229) **case_statement** `case IDCANCEL`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L230) **return_statement** `return;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L234) **call_expression** `CDialog::OnClose()`

### CEditorMobNpcDlg::OnBnClickedLoadMnsf — [L237–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L237-L240)

`void CEditorMobNpcDlg::OnBnClickedLoadMnsf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L239) **call_expression** `DataLoad()`

### CEditorMobNpcDlg::OnBnClickedSaveMnsf — [L242–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L242-L245)

`void CEditorMobNpcDlg::OnBnClickedSaveMnsf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L244) **call_expression** `DataSave()`

### CEditorMobNpcDlg::OnBnClickedLoadCsv — [L247–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L247-L260)

`void CEditorMobNpcDlg::OnBnClickedLoadCsv()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L249) **binary_expression** `GLCrowDataMan::GetInstance().LoadCsvFile( this ) == S_OK`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L249) **call_expression** `GLCrowDataMan::GetInstance()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L249) **call_expression** `GLCrowDataMan::GetInstance().LoadCsvFile( this )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L249) **if_statement** `if( GLCrowDataMan::GetInstance().LoadCsvFile( this ) == S_OK )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L251) **call_expression** `m_vec.clear()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L253) **if_statement** `if ( m_pSheetTab )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L254) **call_expression** `m_pSheetTab->ActivePageTree( TRUE )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L256) **call_expression** `GLStringTable::GetInstance()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L256) **call_expression** `GLStringTable::GetInstance().CLEAR( GLStringTable::CROW )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L257) **call_expression** `GLCrowDataMan::GetInstance()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L257) **call_expression** `GLStringTable::GetInstance()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L257) **call_expression** `GLStringTable::GetInstance().LOADFILE( GLCrowDataMan::GetInstance()._STRINGTABLE, GLStringTable::CROW )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L258) **call_expression** `MessageBox( _T("<string>"), _T("<string>"), MB_OK )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L258) **call_expression** `_T("<string>")`

### CEditorMobNpcDlg::OnBnClickedSaveCsv — [L262–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L262-L266)

`void CEditorMobNpcDlg::OnBnClickedSaveCsv()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L264) **binary_expression** `GLCrowDataMan::GetInstance().SaveCsvFile( this ) == S_OK`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L264) **call_expression** `GLCrowDataMan::GetInstance()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L264) **call_expression** `GLCrowDataMan::GetInstance().SaveCsvFile( this )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L264) **if_statement** `if( GLCrowDataMan::GetInstance().SaveCsvFile( this ) == S_OK )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L265) **call_expression** `MessageBox( _T("<string>"), _T("<string>"), MB_OK )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L265) **call_expression** `_T("<string>")`

### CEditorMobNpcDlg::OnBnClickedSearch — [L268–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L268-L288)

`void CEditorMobNpcDlg::OnBnClickedSearch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L270) **if_statement** `if ( m_pSheetTab )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L272) **call_expression** `m_SearchDlg.SetContainer( &m_vec )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L273) **binary_expression** `m_SearchDlg.DoModal() == IDOK`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L273) **call_expression** `m_SearchDlg.DoModal()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L273) **if_statement** `if ( m_SearchDlg.DoModal() == IDOK )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L275) **if_statement** `if ( m_pSheetTab )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L277) **binary_expression** `m_pSheetTab->GetActivePage () != &m_pSheetTab->m_PageTree`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L277) **call_expression** `m_pSheetTab->GetActivePage ()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L277) **if_statement** `if ( m_pSheetTab->GetActivePage () != &m_pSheetTab->m_PageTree )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L279) **call_expression** `m_pSheetTab->m_PageEdit1.CrowClear()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L280) **call_expression** `m_pSheetTab->m_PageEdit2.CrowClear()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L281) **call_expression** `m_pSheetTab->ActivePageTree( TRUE )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L284) **call_expression** `m_pSheetTab->m_PageTree.SelectTree( m_SearchDlg.m_sID.wMainID, m_SearchDlg.m_sID.wSubID )`

### CEditorMobNpcDlg::OnBnClickedDivideHp — [L290–309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L290-L309)

`void CEditorMobNpcDlg::OnBnClickedDivideHp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>")`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292) **call_expression** `GetSafeHwnd()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292) **return_statement** `return;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L294) **binary_expression** `MID < GLCrowDataMan::MAX_CROW_MID`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L294) **for_statement** `for ( int MID = 0; MID < GLCrowDataMan::MAX_CROW_MID; MID++ )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L294) **init_declarator** `MID = 0`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L294) **update_expression** `MID++`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L296) **binary_expression** `SID < GLCrowDataMan::MAX_CROW_SID`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L296) **for_statement** `for ( int SID = 0; SID < GLCrowDataMan::MAX_CROW_SID; SID++ )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L296) **init_declarator** `SID = 0`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L296) **update_expression** `SID++`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L298) **call_expression** `GLCrowDataMan::GetInstance()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L298) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( MID, SID )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L298) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData ( MID, SID )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L299) **if_statement** `if ( pCROW )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L301) **binary_expression** `pCROW->m_emCrow == CROW_MOB`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L301) **if_statement** `if ( pCROW->m_emCrow == CROW_MOB )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L303) **binary_expression** `pCROW->m_dwHP >= 2`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L303) **if_statement** `if ( pCROW->m_dwHP >= 2 )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L304) **assignment_expression** `pCROW->m_dwHP = pCROW->m_dwHP / 2`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L304) **binary_expression** `pCROW->m_dwHP / 2`

### CEditorMobNpcDlg::OnBnClickedDivideDamage — [L311–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L311-L342)

`void CEditorMobNpcDlg::OnBnClickedDivideDamage()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>")`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313) **call_expression** `GetSafeHwnd()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>") != IDYES )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313) **return_statement** `return;`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L315) **binary_expression** `MID < GLCrowDataMan::MAX_CROW_MID`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L315) **for_statement** `for ( int MID = 0; MID < GLCrowDataMan::MAX_CROW_MID; MID++ )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L315) **init_declarator** `MID = 0`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L315) **update_expression** `MID++`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L317) **binary_expression** `SID < GLCrowDataMan::MAX_CROW_SID`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L317) **for_statement** `for ( int SID = 0; SID < GLCrowDataMan::MAX_CROW_SID; SID++ )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L317) **init_declarator** `SID = 0`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L317) **update_expression** `SID++`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L319) **call_expression** `GLCrowDataMan::GetInstance()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L319) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( MID, SID )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L319) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData ( MID, SID )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L320) **if_statement** `if ( pCROW )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L322) **binary_expression** `pCROW->m_emCrow == CROW_MOB`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L322) **if_statement** `if ( pCROW->m_emCrow == CROW_MOB )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L324) **binary_expression** `i<SCROWDATA::EMMAXATTACK`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L324) **for_statement** `for ( int i=0; i<SCROWDATA::EMMAXATTACK; ++i )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L324) **init_declarator** `i=0`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L324) **update_expression** `++i`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L326) **binary_expression** `pCROW->m_sCrowAttack[i].sDamage.wLow >= 2`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L326) **if_statement** `if ( pCROW->m_sCrowAttack[i].sDamage.wLow >= 2 )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L327) **assignment_expression** `pCROW->m_sCrowAttack[i].sDamage.wLow = pCROW->m_sCrowAttack[i].sDamage.wLow / 2`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L327) **binary_expression** `pCROW->m_sCrowAttack[i].sDamage.wLow / 2`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L329) **binary_expression** `pCROW->m_sCrowAttack[i].sDamage.wHigh >= 2`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L329) **if_statement** `if ( pCROW->m_sCrowAttack[i].sDamage.wHigh >= 2 )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L330) **assignment_expression** `pCROW->m_sCrowAttack[i].sDamage.wHigh = pCROW->m_sCrowAttack[i].sDamage.wHigh / 2`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L330) **binary_expression** `pCROW->m_sCrowAttack[i].sDamage.wHigh / 2`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L332) **binary_expression** `pCROW->m_sCrowAttack[i].sDamage.wLow >= pCROW->m_sCrowAttack[i].sDamage.wHigh`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L332) **if_statement** `if ( pCROW->m_sCrowAttack[i].sDamage.wLow >= pCROW->m_sCrowAttack[i].sDamage.wHigh )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L334) **assignment_expression** `pCROW->m_sCrowAttack[i].sDamage.wHigh = pCROW->m_sCrowAttack[i].sDamage.wLow`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L335) **assignment_expression** `pCROW->m_sCrowAttack[i].sDamage.wHigh += 2`

## Global, member initializer and inline expression evidence
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CEditorMobNpcDlg, CDialog)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L41) **call_expression** `ON_WM_PAINT()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L42) **call_expression** `ON_WM_QUERYDRAGICON()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L43) **call_expression** `ON_WM_CLOSE()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L45) **call_expression** `ON_BN_CLICKED(ID_LOAD_MNSF, OnBnClickedLoadMnsf)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L46) **call_expression** `ON_BN_CLICKED(ID_SAVE_MNSF, OnBnClickedSaveMnsf)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L47) **call_expression** `ON_BN_CLICKED(ID_LOAD_CSV, OnBnClickedLoadCsv)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L48) **call_expression** `ON_BN_CLICKED(ID_SAVE_CSV, OnBnClickedSaveCsv)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L49) **call_expression** `ON_BN_CLICKED(ID_SEARCH, OnBnClickedSearch)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L50) **call_expression** `ON_BN_CLICKED(ID_DIVIDE_HP, OnBnClickedDivideHp)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L51) **call_expression** `ON_BN_CLICKED(ID_DIVIDE_DAMAGE, OnBnClickedDivideDamage)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L52) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L182), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L254), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L281)
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L32)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L70)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L40)
- [`CLEAR`](../../symbols/16.md#sym-16ec74fc0a433fb02e0d1f99b9c32251a3f73264): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L173), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L256)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L155)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L92), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L105)
- [`CrowClear`](../../symbols/74.md#sym-74cc2b35b2e367275ddd15f915064e952e3f2c00): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L279), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L280)
- [`DataLoad`](../../symbols/19.md#sym-1991eb55f82886a68e4e3494c132b29b37b9859a): [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L239)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L223), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L244)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L37)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L165), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L193), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L273)
- [`DrawIcon`](../../symbols/39.md#sym-39de99edaaf5fe8429dcfdd60f83f283827193ab): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L135)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L52)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L168), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L197)
- [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L154)
- [`GetActivePage`](../../symbols/ce.md#sym-ce9744d80d32f4c688b10e2b4520449f455410ad): [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L277)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L81)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L130)
- [`GetCrowData`](../../symbols/48.md#sym-4899c8eaaa0a153aa83a0f7528067047e2842bfb): [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L298), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L319)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L96)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L101)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L90), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L154), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L173), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L203), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L217), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L249), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L256), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L257), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L264), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L298), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L319)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L82)
- [`GetLogFont`](../../symbols/b8.md#sym-b8d821b4370e0a0d75b0b5b934144b9f1e0e0276): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L102)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L70)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L164), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L192)
- [`GetSafeHdc`](../../symbols/a5.md#sym-a584867380ca81f184e33ccf851b835816fedbd2): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L124)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L84), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L127), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L128)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L97)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L132)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L73), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L80)
- [`IsIconic`](../../symbols/be.md#sym-beb1e0a143b8c79f476c5f7c97b58f84a7ffb2e3): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L120)
- [`IsModify`](../../symbols/e1.md#sym-e11f0ecbbdc56c1647142d0725126271974de224): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L217)
- [`LOAD`](../../symbols/97.md#sym-97eb8c80f7fd9d9f6120c3bffd79e5e23e575196): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L88)
- [`LOADFILE`](../../symbols/9d.md#sym-9dc9a1b45ef46a69b316413d6cbaf56a004296dd): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L174), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L257)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L78)
- [`LoadCsvFile`](../../symbols/b7.md#sym-b753138fa99ac6780d4aefe728f06f91cbc3aa56): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L249)
- [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L167)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L32)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L170), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L176), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L199), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L205), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L219), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L258), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L265)
- [`ModifyStyleEx`](../../symbols/44.md#sym-44b5a1a7af274817f059f26ea3ea6ba29d94a5b8): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L106)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L292), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L313)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L51)
- [`ON_WM_CLOSE`](../../symbols/2f.md#sym-2fa458daf15162f136c8b2e23a56db2b3cedef08): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L43)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L41)
- [`ON_WM_QUERYDRAGICON`](../../symbols/91.md#sym-919bfc6934f48732cf559e36f2a9c62e171cf2de): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L42)
- [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L234)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L59)
- [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L139)
- [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L90)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L156)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L75)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L82)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L152)
- [`SAVEFILE`](../../symbols/cb.md#sym-cb5ad5ed63e4eb97d091d0721ce4a5e13768b323): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L203)
- [`SaveCsvFile`](../../symbols/ce.md#sym-ce4bac0eb2dd760824a0ce4b541404b3f30f9cbb): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L264)
- [`SaveFile`](../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L196)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L98)
- [`SelectTree`](../../symbols/e1.md#sym-e1052c8123b4ea83d4e1443d4c9c7a31748d1651): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L284)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L124)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L107)
- [`SetContainer`](../../symbols/03.md#sym-03ae836070e7a77ec0c05e9e19ddd193745ace1c): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L272)
- [`SetIcon`](../../symbols/7f.md#sym-7facb23b66c919a81669ec3218cc17763f695d73): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L64)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L131)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L258), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L265)
- [`clear`](../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L109), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L179), [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L251)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L124)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L147)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L84)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L29) `CEditorMobNpcDlg::CEditorMobNpcDlg(CWnd* pParent )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L35) `void CEditorMobNpcDlg::DoDataExchange(CDataExchange* pDX)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L95) `CWnd *pWnd;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpcDlg.cpp#L137) `else`
