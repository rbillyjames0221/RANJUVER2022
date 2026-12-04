# RanSource/EditorSkill/EditorSkillDlg.cpp

Source: [RanSource/EditorSkill/EditorSkillDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp)

- Encoding: `utf-8-sig`; lines: 286
- Parsed function definitions: 14; syntax errors: 0
- Project membership: [RanSource/EditorSkill/EditorSkill.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L6) `EditorSkill.h` — relative-exact: [RanSource/EditorSkill/EditorSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L7) `EditorSkillDlg.h` — relative-exact: [RanSource/EditorSkill/EditorSkillDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L8) `DxResponseMan.h` — basename-candidate: [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L10) `RANPARAM.h` — basename-candidate: [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L11) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L12) `DxServerInstance.h` — basename-candidate: [RanSource/Lib_Client/DxServerInstance.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/DxServerInstance.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L13) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L14) `GLStringTable.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLStringTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L15) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkill/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/SheetWithTab.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L17) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L21) `#endif`

## Function list
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L29-L33) `CEditorSkillDlg::CEditorSkillDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorSkillDlg::IDD, pParent)` → [`CEditorSkillDlg`](../../symbols/6e.md#sym-6e327cfcd481bc8106bd140ad9fa5c17517b195a)
- [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L35-L38) `void CEditorSkillDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L55–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L55-L110) `BOOL CEditorSkillDlg::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L116–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L116-L139) `void CEditorSkillDlg::OnPaint()` → [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca)
- [L143–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L143-L146) `HCURSOR CEditorSkillDlg::OnQueryDragIcon()` → [`OnQueryDragIcon`](../../symbols/d3.md#sym-d3ccdbec513bfee5526947c376d3199475ea5699)
- [L148–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L148-L155) `void CEditorSkillDlg::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L157–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L157-L183) `bool CEditorSkillDlg::DataLoad()` → [`DataLoad`](../../symbols/19.md#sym-1991eb55f82886a68e4e3494c132b29b37b9859a)
- [L185–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L185-L211) `bool CEditorSkillDlg::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L213–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L213-L233) `void CEditorSkillDlg::OnClose()` → [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606)
- [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L235-L238) `void CEditorSkillDlg::OnBnClickedLoadSkill()` → [`OnBnClickedLoadSkill`](../../symbols/ce.md#sym-cea3274538f15215c3ad9ce4c7db33a3810902ff)
- [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L240-L243) `void CEditorSkillDlg::OnBnClickedSaveSkill()` → [`OnBnClickedSaveSkill`](../../symbols/bc.md#sym-bccadff41a4d781f03c95dded293436130aac5d1)
- [L245–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L245-L258) `void CEditorSkillDlg::OnBnClickedLoadCsv()` → [`OnBnClickedLoadCsv`](../../symbols/d5.md#sym-d5dc7b7e007629b59f7aba201d6700c51b064f31)
- [L260–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L260-L264) `void CEditorSkillDlg::OnBnClickedSaveCsv()` → [`OnBnClickedSaveCsv`](../../symbols/d7.md#sym-d7a8f798474ac154816cede721233861848ae80c)
- [L266–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L266-L286) `void CEditorSkillDlg::OnBnClickedSearch()` → [`OnBnClickedSearch`](../../symbols/aa.md#sym-aafd694c59d93e6705e1bba5938876f362eb554e)

### CEditorSkillDlg::CEditorSkillDlg — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L29-L33)

`CEditorSkillDlg::CEditorSkillDlg(CWnd* pParent /*=NULL*/) : CDialog(CEditorSkillDlg::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L32) **assignment_expression** `m_hIcon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L32) **call_expression** `AfxGetApp()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L32) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`

### CEditorSkillDlg::DoDataExchange — [L35–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L35-L38)

`void CEditorSkillDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L37) **call_expression** `CDialog::DoDataExchange(pDX)`

### CEditorSkillDlg::OnInitDialog — [L55–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L55-L110)

`BOOL CEditorSkillDlg::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L57) **call_expression** `CDialog::OnInitDialog()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L61) **call_expression** `SetIcon(m_hIcon, TRUE)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L62) **call_expression** `SetIcon(m_hIcon, FALSE)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L67) **init_declarator** `szPath[MAX_PATH] = {0}`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L68) **call_expression** `::AfxGetInstanceHandle()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L68) **call_expression** `GetModuleFileName(::AfxGetInstanceHandle(), szPath, MAX_PATH)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L69) **assignment_expression** `strAppPath = szPath`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L71) **call_expression** `strAppPath.IsEmpty()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L71) **if_statement** `if ( !strAppPath.IsEmpty() )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L71) **unary_expression** `!strAppPath.IsEmpty()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L73) **call_expression** `strAppPath.ReverseFind ( "<string>" )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L73) **init_declarator** `dwFind = strAppPath.ReverseFind ( "<string>" )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L74) **binary_expression** `dwFind != -1`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L74) **if_statement** `if ( dwFind != -1 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L76) **assignment_expression** `m_strAppPath = strAppPath.Left ( dwFind )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L76) **call_expression** `strAppPath.Left ( dwFind )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L78) **call_expression** `m_strAppPath.IsEmpty()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L78) **if_statement** `if ( !m_strAppPath.IsEmpty() )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L78) **unary_expression** `!m_strAppPath.IsEmpty()`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L79) **binary_expression** `m_strAppPath.GetAt(0) == "<string>"`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L79) **call_expression** `m_strAppPath.GetAt(0)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L79) **if_statement** `if ( m_strAppPath.GetAt(0) == "<string>" )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L80) **assignment_expression** `m_strAppPath = m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L80) **binary_expression** `m_strAppPath.GetLength() - 1`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L80) **call_expression** `m_strAppPath.GetLength()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L80) **call_expression** `m_strAppPath.Right ( m_strAppPath.GetLength() - 1 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L82) **call_expression** `m_strAppPath.GetString()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L82) **call_expression** `strcpy ( m_szAppPath, m_strAppPath.GetString() )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L86) **call_expression** `RANPARAM::LOAD( m_szAppPath )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L87) **call_expression** `DxResponseMan::GetInstance()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L87) **call_expression** `DxResponseMan::GetInstance().OneTimeSceneInit ( m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L88) **call_expression** `GLSkillMan::GetInstance()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L88) **call_expression** `GLSkillMan::GetInstance().OneTimeSceneInit()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L90) **call_expression** `GMTOOL::Create ( m_szAppPath )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L94) **assignment_expression** `pWnd = GetDlgItem ( IDC_STATIC_TOOL )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L94) **call_expression** `GetDlgItem ( IDC_STATIC_TOOL )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L95) **call_expression** `pWnd->GetWindowRect ( SheetRect )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L96) **call_expression** `ScreenToClient ( &SheetRect )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L97) **init_declarator** `logfont = {0}`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L99) **call_expression** `GetFont()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L99) **init_declarator** `* pFont = GetFont()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L100) **call_expression** `pFont->GetLogFont( &logfont )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L100) **if_statement** `if ( pFont )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L102) **assignment_expression** `m_pSheetTab = new CsheetWithTab ( SheetRect, logfont, this )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L102) **new_expression** `new CsheetWithTab ( SheetRect, logfont, this )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L103) **binary_expression** `WS_CHILD\|WS_VISIBLE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L103) **binary_expression** `WS_CHILD\|WS_VISIBLE\|WS_TABSTOP`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L103) **call_expression** `m_pSheetTab->Create( this, WS_CHILD\|WS_VISIBLE\|WS_TABSTOP, 0 )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L104) **call_expression** `m_pSheetTab->ModifyStyleEx (0, WS_EX_CONTROLPARENT)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L105) **call_expression** `m_pSheetTab->SetActivePage ( PAGE_TREE )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L107) **call_expression** `m_vec.clear()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L109) **return_statement** `return TRUE;`

### CEditorSkillDlg::OnPaint — [L116–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L116-L139)

`void CEditorSkillDlg::OnPaint()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L118) **call_expression** `IsIconic()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L118) **if_statement** `if (IsIconic())`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L120) **init_declarator** `dc(this)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L122) **call_expression** `SendMessage(WM_ICONERASEBKGND, reinterpret_cast<WPARAM>(dc.GetSafeHdc()), 0)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L122) **call_expression** `dc.GetSafeHdc()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L122) **call_expression** `reinterpret_cast<WPARAM>(dc.GetSafeHdc())`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L125) **call_expression** `GetSystemMetrics(SM_CXICON)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L125) **init_declarator** `cxIcon = GetSystemMetrics(SM_CXICON)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L126) **call_expression** `GetSystemMetrics(SM_CYICON)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L126) **init_declarator** `cyIcon = GetSystemMetrics(SM_CYICON)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L128) **call_expression** `GetClientRect(&rect)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L129) **binary_expression** `(rect.Width() - cxIcon + 1) / 2`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L129) **binary_expression** `rect.Width() - cxIcon`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L129) **binary_expression** `rect.Width() - cxIcon + 1`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L129) **call_expression** `rect.Width()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L129) **init_declarator** `x = (rect.Width() - cxIcon + 1) / 2`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L130) **binary_expression** `(rect.Height() - cyIcon + 1) / 2`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L130) **binary_expression** `rect.Height() - cyIcon`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L130) **binary_expression** `rect.Height() - cyIcon + 1`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L130) **call_expression** `rect.Height()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L130) **init_declarator** `y = (rect.Height() - cyIcon + 1) / 2`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L133) **call_expression** `dc.DrawIcon(x, y, m_hIcon)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L137) **call_expression** `CDialog::OnPaint()`

### CEditorSkillDlg::OnQueryDragIcon — [L143–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L143-L146)

`HCURSOR CEditorSkillDlg::OnQueryDragIcon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L145) **call_expression** `static_cast<HCURSOR>(m_hIcon)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L145) **return_statement** `return static_cast<HCURSOR>(m_hIcon);`

### CEditorSkillDlg::PostNcDestroy — [L148–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L148-L155)

`void CEditorSkillDlg::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L150) **call_expression** `SAFE_DELETE ( m_pSheetTab )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L151) **call_expression** `GLSkillMan::GetInstance()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L151) **call_expression** `GLSkillMan::GetInstance().FinalCleanup ()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L152) **call_expression** `DxResponseMan::GetInstance()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L152) **call_expression** `DxResponseMan::GetInstance().FinalCleanup ()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L153) **call_expression** `GMTOOL::CleanUp ()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L154) **call_expression** `CDialog::PostNcDestroy()`

### CEditorSkillDlg::DataLoad — [L157–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L157-L183)

`bool CEditorSkillDlg::DataLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L159) **init_declarator** `szFilter = "<string>"`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L160) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L160) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L162) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L162) **call_expression** `GLOGIC::GetPath ()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L163) **binary_expression** `dlg.DoModal() == IDOK`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L163) **call_expression** `dlg.DoModal()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L163) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165) **call_expression** `GLSkillMan::GetInstance()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165) **call_expression** `GLSkillMan::GetInstance().LoadFile ( dlg.GetFileName().GetString(), TRUE )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165) **call_expression** `dlg.GetFileName()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165) **call_expression** `dlg.GetFileName().GetString()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165) **init_declarator** `hr = GLSkillMan::GetInstance().LoadFile ( dlg.GetFileName().GetString(), TRUE )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L166) **call_expression** `FAILED ( hr )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L166) **if_statement** `if ( FAILED ( hr ) )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L168) **call_expression** `MessageBox ( "<string>" )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L171) **call_expression** `GLStringTable::GetInstance()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L171) **call_expression** `GLStringTable::GetInstance().CLEAR( GLStringTable::SKILL )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172) **call_expression** `GLSkillMan::GetInstance()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172) **call_expression** `GLStringTable::GetInstance()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172) **call_expression** `GLStringTable::GetInstance().LOADFILE( GLSkillMan::GetInstance()._STRINGTABLE, GLStringTable::SKILL )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172) **if_statement** `if( !GLStringTable::GetInstance().LOADFILE( GLSkillMan::GetInstance()._STRINGTABLE, GLStringTable::SKILL ) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172) **unary_expression** `!GLStringTable::GetInstance().LOADFILE( GLSkillMan::GetInstance()._STRINGTABLE, GLStringTable::SKILL )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L174) **call_expression** `MessageBox ( "<string>" )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L177) **call_expression** `m_vec.clear()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L179) **if_statement** `if ( m_pSheetTab )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L180) **call_expression** `m_pSheetTab->ActivePageTree( TRUE )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L182) **return_statement** `return true;`

### CEditorSkillDlg::DataSave — [L185–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L185-L211)

`bool CEditorSkillDlg::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L187) **init_declarator** `szFilter = "<string>"`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L188) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L188) **init_declarator** `dlg(FALSE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L190) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L190) **call_expression** `GLOGIC::GetPath ()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L191) **binary_expression** `dlg.DoModal() == IDOK`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L191) **call_expression** `dlg.DoModal()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L191) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194) **assignment_expression** `hr = GLSkillMan::GetInstance().SaveFile ( dlg.GetFileName().GetString() )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194) **call_expression** `GLSkillMan::GetInstance()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194) **call_expression** `GLSkillMan::GetInstance().SaveFile ( dlg.GetFileName().GetString() )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194) **call_expression** `dlg.GetFileName()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194) **call_expression** `dlg.GetFileName().GetString()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L195) **call_expression** `FAILED ( hr )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L195) **if_statement** `if ( FAILED ( hr ) )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L197) **call_expression** `MessageBox ( "<string>" )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L198) **return_statement** `return false;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L201) **call_expression** `GLStringTable::GetInstance()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L201) **call_expression** `GLStringTable::GetInstance().SAVEFILE( GLStringTable::SKILL )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L201) **if_statement** `if ( !GLStringTable::GetInstance().SAVEFILE( GLStringTable::SKILL ) )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L201) **unary_expression** `!GLStringTable::GetInstance().SAVEFILE( GLStringTable::SKILL )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L203) **call_expression** `MessageBox ( "<string>" )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L204) **return_statement** `return false;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L207) **return_statement** `return true;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L210) **return_statement** `return false;`

### CEditorSkillDlg::OnClose — [L213–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L213-L233)

`void CEditorSkillDlg::OnClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L215) **call_expression** `GLSkillMan::GetInstance()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L215) **call_expression** `GLSkillMan::GetInstance().IsModify()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L215) **if_statement** `if ( GLSkillMan::GetInstance().IsModify() )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L217) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNOCANCEL )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L217) **init_declarator** `nret = MessageBox ( "<string>", "<string>", MB_YESNOCANCEL )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L218) **switch_statement** `switch ( nret )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L220) **case_statement** `case IDYES`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L221) **call_expression** `DataSave ()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L221) **if_statement** `if ( !DataSave () )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L221) **return_statement** `return;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L221) **unary_expression** `!DataSave ()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L222) **break_statement** `break;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L224) **case_statement** `case IDNO`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L225) **break_statement** `break;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L227) **case_statement** `case IDCANCEL`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L228) **return_statement** `return;`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L232) **call_expression** `CDialog::OnClose()`

### CEditorSkillDlg::OnBnClickedLoadSkill — [L235–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L235-L238)

`void CEditorSkillDlg::OnBnClickedLoadSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L237) **call_expression** `DataLoad()`

### CEditorSkillDlg::OnBnClickedSaveSkill — [L240–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L240-L243)

`void CEditorSkillDlg::OnBnClickedSaveSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L242) **call_expression** `DataSave()`

### CEditorSkillDlg::OnBnClickedLoadCsv — [L245–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L245-L258)

`void CEditorSkillDlg::OnBnClickedLoadCsv()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L247) **binary_expression** `GLSkillMan::GetInstance().LoadCsvFile( this ) == S_OK`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L247) **call_expression** `GLSkillMan::GetInstance()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L247) **call_expression** `GLSkillMan::GetInstance().LoadCsvFile( this )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L247) **if_statement** `if( GLSkillMan::GetInstance().LoadCsvFile( this ) == S_OK )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L249) **call_expression** `m_vec.clear()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L251) **if_statement** `if ( m_pSheetTab )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L252) **call_expression** `m_pSheetTab->ActivePageTree( TRUE )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L254) **call_expression** `GLStringTable::GetInstance()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L254) **call_expression** `GLStringTable::GetInstance().CLEAR( GLStringTable::SKILL )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L255) **call_expression** `GLSkillMan::GetInstance()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L255) **call_expression** `GLStringTable::GetInstance()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L255) **call_expression** `GLStringTable::GetInstance().LOADFILE( GLSkillMan::GetInstance()._STRINGTABLE, GLStringTable::SKILL )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L256) **call_expression** `MessageBox( _T("<string>"), _T("<string>"), MB_OK )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L256) **call_expression** `_T("<string>")`

### CEditorSkillDlg::OnBnClickedSaveCsv — [L260–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L260-L264)

`void CEditorSkillDlg::OnBnClickedSaveCsv()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L262) **binary_expression** `GLSkillMan::GetInstance().SaveCsvFile( this ) == S_OK`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L262) **call_expression** `GLSkillMan::GetInstance()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L262) **call_expression** `GLSkillMan::GetInstance().SaveCsvFile( this )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L262) **if_statement** `if( GLSkillMan::GetInstance().SaveCsvFile( this ) == S_OK )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L263) **call_expression** `MessageBox( _T("<string>"), _T("<string>"), MB_OK )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L263) **call_expression** `_T("<string>")`

### CEditorSkillDlg::OnBnClickedSearch — [L266–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L266-L286)

`void CEditorSkillDlg::OnBnClickedSearch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L268) **if_statement** `if ( m_pSheetTab )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L270) **call_expression** `m_SearchDlg.SetContainer( &m_vec )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L271) **binary_expression** `m_SearchDlg.DoModal() == IDOK`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L271) **call_expression** `m_SearchDlg.DoModal()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L271) **if_statement** `if ( m_SearchDlg.DoModal() == IDOK )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L273) **if_statement** `if ( m_pSheetTab )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L275) **binary_expression** `m_pSheetTab->GetActivePage() != &m_pSheetTab->m_PageTree`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L275) **call_expression** `m_pSheetTab->GetActivePage()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L275) **if_statement** `if ( m_pSheetTab->GetActivePage() != &m_pSheetTab->m_PageTree )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L277) **call_expression** `m_pSheetTab->m_PageEdit1.SkillClear()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L278) **call_expression** `m_pSheetTab->m_PageEdit2.SkillClear()`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L279) **call_expression** `m_pSheetTab->ActivePageTree( TRUE )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L282) **call_expression** `m_pSheetTab->m_PageTree.SelectTree( m_SearchDlg.m_sID.wMainID, m_SearchDlg.m_sID.wSubID )`

## Global, member initializer and inline expression evidence
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CEditorSkillDlg, CDialog)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L41) **call_expression** `ON_WM_PAINT()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L42) **call_expression** `ON_WM_QUERYDRAGICON()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L43) **call_expression** `ON_WM_CLOSE()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L45) **call_expression** `ON_BN_CLICKED(ID_LOAD_SKILL, OnBnClickedLoadSkill)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L46) **call_expression** `ON_BN_CLICKED(ID_SAVE_SKILL, OnBnClickedSaveSkill)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L47) **call_expression** `ON_BN_CLICKED(ID_LOAD_CSV, OnBnClickedLoadCsv)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L48) **call_expression** `ON_BN_CLICKED(ID_SAVE_CSV, OnBnClickedSaveCsv)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L49) **call_expression** `ON_BN_CLICKED(ID_SEARCH, OnBnClickedSearch)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L50) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L180), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L252), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L279)
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L32)
- [`AfxGetInstanceHandle`](../../symbols/5a.md#sym-5a5a47b0fc6f1bbf82a9d00e3ac762c4de19c7b5): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L68)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L40)
- [`CLEAR`](../../symbols/16.md#sym-16ec74fc0a433fb02e0d1f99b9c32251a3f73264): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L171), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L254)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L153)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L90), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L103)
- [`DataLoad`](../../symbols/19.md#sym-1991eb55f82886a68e4e3494c132b29b37b9859a): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L237)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L221), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L242)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L37)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L163), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L191), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L271)
- [`DrawIcon`](../../symbols/39.md#sym-39de99edaaf5fe8429dcfdd60f83f283827193ab): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L133)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L50)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L166), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L195)
- [`FinalCleanup`](../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L151), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L152)
- [`GetActivePage`](../../symbols/ce.md#sym-ce9744d80d32f4c688b10e2b4520449f455410ad): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L275)
- [`GetAt`](../../symbols/87.md#sym-87a0204a42cc269b84d3956e34a60632083b347a): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L79)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L128)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L94)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L99)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L87), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L88), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L151), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L152), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L171), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L201), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L215), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L247), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L254), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L255), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L262)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L80)
- [`GetLogFont`](../../symbols/b8.md#sym-b8d821b4370e0a0d75b0b5b934144b9f1e0e0276): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L100)
- [`GetModuleFileName`](../../symbols/f6.md#sym-f6e1b53a310c3df75ea3c1837d8874b8453cf73f): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L68)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L162), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L190)
- [`GetSafeHdc`](../../symbols/a5.md#sym-a584867380ca81f184e33ccf851b835816fedbd2): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L122)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L82), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L126)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L95)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L130)
- [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L71), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L78)
- [`IsIconic`](../../symbols/be.md#sym-beb1e0a143b8c79f476c5f7c97b58f84a7ffb2e3): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L118)
- [`IsModify`](../../symbols/e1.md#sym-e11f0ecbbdc56c1647142d0725126271974de224): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L215)
- [`LOAD`](../../symbols/97.md#sym-97eb8c80f7fd9d9f6120c3bffd79e5e23e575196): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L86)
- [`LOADFILE`](../../symbols/9d.md#sym-9dc9a1b45ef46a69b316413d6cbaf56a004296dd): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L172), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L255)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L76)
- [`LoadCsvFile`](../../symbols/b7.md#sym-b753138fa99ac6780d4aefe728f06f91cbc3aa56): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L247)
- [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L165)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L32)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L168), [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L174), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L197), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L203), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L217), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L256), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L263)
- [`ModifyStyleEx`](../../symbols/44.md#sym-44b5a1a7af274817f059f26ea3ea6ba29d94a5b8): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L104)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L49)
- [`ON_WM_CLOSE`](../../symbols/2f.md#sym-2fa458daf15162f136c8b2e23a56db2b3cedef08): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L43)
- [`ON_WM_PAINT`](../../symbols/02.md#sym-02b6ecb8a862298071b40fb6742af155bded9287): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L41)
- [`ON_WM_QUERYDRAGICON`](../../symbols/91.md#sym-919bfc6934f48732cf559e36f2a9c62e171cf2de): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L42)
- [`OnClose`](../../symbols/a5.md#sym-a553070b8038618ecb5814e3862e10548e9e3606): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L232)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L57)
- [`OnPaint`](../../symbols/84.md#sym-84e3dcb1fce4926a35d97c63ac37663200378fca): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L137)
- [`OneTimeSceneInit`](../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L87), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L88)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L154)
- [`ReverseFind`](../../symbols/5c.md#sym-5cca197eaf2f00f98c538baf0d67a8553a9e7ceb): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L73)
- [`Right`](../../symbols/95.md#sym-954daa8b00335c66e262106e01f7dc22b19a4372): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L80)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L150)
- [`SAVEFILE`](../../symbols/cb.md#sym-cb5ad5ed63e4eb97d091d0721ce4a5e13768b323): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L201)
- [`SaveCsvFile`](../../symbols/ce.md#sym-ce4bac0eb2dd760824a0ce4b541404b3f30f9cbb): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L262)
- [`SaveFile`](../../symbols/0e.md#sym-0e0d43cdc131307f5e55c025312a19deda084b31): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L194)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L96)
- [`SelectTree`](../../symbols/e1.md#sym-e1052c8123b4ea83d4e1443d4c9c7a31748d1651): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L282)
- [`SendMessage`](../../symbols/7b.md#sym-7bcd7833fed3310c039d1f33a5cf588529356d43): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L122)
- [`SetActivePage`](../../symbols/06.md#sym-063f726aeb7b310d1d553122ac31e5ecd8b87a9c): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L105)
- [`SetContainer`](../../symbols/03.md#sym-03ae836070e7a77ec0c05e9e19ddd193745ace1c): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L270)
- [`SetIcon`](../../symbols/7f.md#sym-7facb23b66c919a81669ec3218cc17763f695d73): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L62)
- [`SkillClear`](../../symbols/19.md#sym-19a6e072efcbf33c6ba588b37161be2dcca285bc): [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L277), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L278)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L129)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L256), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L263)
- [`clear`](../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L107), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L177), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L249)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L122)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L145)
- [`strcpy`](../../symbols/f2.md#sym-f21c6fecef7a3274c82450856cda386f24b86510): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L82)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L29) `CEditorSkillDlg::CEditorSkillDlg(CWnd* pParent )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L35) `void CEditorSkillDlg::DoDataExchange(CDataExchange* pDX)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L93) `CWnd *pWnd;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkillDlg.cpp#L135) `else`
