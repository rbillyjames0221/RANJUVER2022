# RanSource/EditorLevel/DlgFindMap.cpp

Source: [RanSource/EditorLevel/DlgFindMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp)

- Encoding: `utf-8-sig`; lines: 199
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L6) `DlgFindMap.h` — relative-exact: [RanSource/EditorLevel/DlgFindMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L8) `EditorLevelView.h` — relative-exact: [RanSource/EditorLevel/EditorLevelView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevelView.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L9) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)

## Function list
- [L15–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L15-L21) `CDlgFindMap::CDlgFindMap(CWnd* pParent /*=NULL*/) : CDialog(CDlgFindMap::IDD, pParent)` → [`CDlgFindMap`](../../symbols/87.md#sym-875c8ca85ed30dbaf559edcf730b69f06960a427)
- [L23–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L23-L27) `CDlgFindMap::~CDlgFindMap()` → [`~CDlgFindMap`](../../symbols/02.md#sym-02c6e9d70d5f4c1c2e0de283490e4ce06cb1fa8d)
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L29-L33) `void CDlgFindMap::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L43–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L43-L85) `BOOL CDlgFindMap::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L87–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L87-L107) `void CDlgFindMap::GetMaps()` → [`GetMaps`](../../symbols/2f.md#sym-2f61d7995adede2dfb63d9c6c9e6bce28ded3ff5)
- [L109–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L109-L128) `void CDlgFindMap::ShowResults()` → [`ShowResults`](../../symbols/7e.md#sym-7ef987a72d8b0378a421b717c3d615eefc1fdbe4)
- [L130–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L130-L144) `void CDlgFindMap::OnBnClickedButtonOk()` → [`OnBnClickedButtonOk`](../../symbols/4f.md#sym-4f134e0f9a755aa3d2608415dbc714e0ff0479a9)
- [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L146-L149) `void CDlgFindMap::OnBnClickedButtonHelperSearch()` → [`OnBnClickedButtonHelperSearch`](../../symbols/94.md#sym-948d54928439ef324ae8c55d231db7aadad72f90)
- [L151–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L151-L199) `void CDlgFindMap::DataSearch()` → [`DataSearch`](../../symbols/94.md#sym-94a2332cd7ed320bdcbde53b1a1978f29c3d98ff)

### CDlgFindMap::CDlgFindMap — [L15–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L15-L21)

`CDlgFindMap::CDlgFindMap(CWnd* pParent /*=NULL*/) : CDialog(CDlgFindMap::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L18) **call_expression** `m_vecMap.clear()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L19) **call_expression** `m_vecResult.clear()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L20) **assignment_expression** `m_sSELECTED = SMAPDATA_LIST()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L20) **call_expression** `SMAPDATA_LIST()`

### CDlgFindMap::~CDlgFindMap — [L23–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L23-L27)

`CDlgFindMap::~CDlgFindMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L25) **call_expression** `m_vecMap.clear()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L26) **call_expression** `m_vecResult.clear()`

### CDlgFindMap::DoDataExchange — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L29-L33)

`void CDlgFindMap::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L31) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L32) **call_expression** `DDX_Control(pDX, IDC_LIST, m_List)`

### CDlgFindMap::OnInitDialog — [L43–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L43-L85)

`BOOL CDlgFindMap::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L45) **call_expression** `CDialog::OnInitDialog()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L51) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L51) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L51) **call_expression** `m_List.GetExtendedStyle()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L51) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L52) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L53) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L53) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L55) **init_declarator** `nColumnCount = 3`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L56) **init_declarator** `* szColumnName[nColumnCount] = { "<string>", "<string>", "<string>" }`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L57) **init_declarator** `nColumnWidthPercent[nColumnCount] = { 20, 20, 60 }`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L59) **binary_expression** `i < nColumnCount`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L59) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L59) **init_declarator** `i = 0`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L59) **update_expression** `i++`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L61) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L61) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L61) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L61) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L62) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L63) **assignment_expression** `lvColumn.pszText = szColumnName[i]`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L64) **assignment_expression** `lvColumn.iSubItem = i`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L65) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent[i] ) / 100`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L65) **binary_expression** `( lnWidth*nColumnWidthPercent[i] ) / 100`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L65) **binary_expression** `lnWidth*nColumnWidthPercent[i]`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L66) **call_expression** `m_List.InsertColumn (i, &lvColumn )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L69) **call_expression** `GetMaps()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L71) **init_declarator** `nSIZE = 3`
- [L72–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L72-L77) **init_declarator** `strSearchMap[nSIZE] = { _T("<string>"), _T("<string>"), _T("<string>"), }`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L74) **call_expression** `_T("<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L75) **call_expression** `_T("<string>")`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L76) **call_expression** `_T("<string>")`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L79) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_MAP_SEARCH, strSearchMap, nSIZE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L80) **call_expression** `SetWin_Text( this, IDC_EDIT_MAP_SEARCH, "<string>" )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L82) **call_expression** `DataSearch()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L84) **return_statement** `return TRUE;`

### CDlgFindMap::GetMaps — [L87–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L87-L107)

`void CDlgFindMap::GetMaps()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L89) **call_expression** `m_vecMap.clear()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L91) **call_expression** `CEditorLevelView::GetView()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L91) **call_expression** `CEditorLevelView::GetView()->m_sMap.GetMapList()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L91) **init_declarator** `MapsList = CEditorLevelView::GetView()->m_sMap.GetMapList()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L92) **call_expression** `MapsList.begin()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L92) **init_declarator** `iter_start = MapsList.begin()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L93) **call_expression** `MapsList.end()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L93) **init_declarator** `iter_end = MapsList.end()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L95) **binary_expression** `iter_start != iter_end`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L95) **for_statement** `for( ; iter_start != iter_end; ++iter_start )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L95) **update_expression** `++iter_start`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L97) **init_declarator** `*pMapNode = &(*iter_start).second`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L98) **if_statement** `if ( pMapNode )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L101) **assignment_expression** `sMAP.sMAPID = pMapNode->sNativeID`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L102) **assignment_expression** `sMAP.strNAME = pMapNode->strMapName.c_str()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L102) **call_expression** `pMapNode->strMapName.c_str()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L104) **call_expression** `m_vecMap.push_back( sMAP )`

### CDlgFindMap::ShowResults — [L109–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L109-L128)

`void CDlgFindMap::ShowResults()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L111) **call_expression** `m_List.DeleteAllItems()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L113) **call_expression** `m_vecResult.size()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L113) **cast_expression** `(int)m_vecResult.size()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L113) **init_declarator** `nSIZE = (int)m_vecResult.size()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L114) **binary_expression** `nSIZE <= 0`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L114) **if_statement** `if ( nSIZE <= 0 )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L114) **return_statement** `return;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L116) **call_expression** `m_List.SetRedraw( FALSE )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L118) **binary_expression** `i < nSIZE`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L118) **for_statement** `for ( int i = 0; i < nSIZE; i++ )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L118) **init_declarator** `i = 0`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L118) **update_expression** `i++`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L120) **init_declarator** `sDATA = m_vecResult[i]`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L121) **call_expression** `_HLIB::cstring_dword(sDATA.sMAPID.wMainID)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L121) **call_expression** `_HLIB::cstring_dword(sDATA.sMAPID.wMainID).GetString()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L121) **call_expression** `m_List.InsertItem( i, _HLIB::cstring_dword(sDATA.sMAPID.wMainID).GetString() )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L122) **call_expression** `_HLIB::cstring_dword(sDATA.sMAPID.wSubID)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L122) **call_expression** `_HLIB::cstring_dword(sDATA.sMAPID.wSubID).GetString()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L122) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstring_dword(sDATA.sMAPID.wSubID).GetString() )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L123) **call_expression** `m_List.SetItemText( i, 2, sDATA.strNAME.c_str() )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L123) **call_expression** `sDATA.strNAME.c_str()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L124) **call_expression** `m_List.SetItemData ( i, sDATA.sMAPID.dwID )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L127) **call_expression** `m_List.SetRedraw( TRUE )`

### CDlgFindMap::OnBnClickedButtonOk — [L130–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L130-L144)

`void CDlgFindMap::OnBnClickedButtonOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L132) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L132) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L132) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L133) **binary_expression** `nSelect == -1`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L133) **if_statement** `if( nSelect == -1 )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L133) **return_statement** `return;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L134) **call_expression** `m_List.GetItemData ( nSelect )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L134) **cast_expression** `(DWORD) m_List.GetItemData ( nSelect )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L134) **init_declarator** `dwID = (DWORD) m_List.GetItemData ( nSelect )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136) **call_expression** `CEditorLevelView::GetView()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136) **call_expression** `CEditorLevelView::GetView()->m_sMap.FindMapNode( SNATIVEID(dwID) )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136) **call_expression** `SNATIVEID(dwID)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136) **init_declarator** `* pNODE = CEditorLevelView::GetView()->m_sMap.FindMapNode( SNATIVEID(dwID) )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L137) **if_statement** `if ( pNODE )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L139) **assignment_expression** `m_sSELECTED.sMAPID = pNODE->sNativeID`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L140) **assignment_expression** `m_sSELECTED.strNAME = pNODE->strMapName.c_str()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L140) **call_expression** `pNODE->strMapName.c_str()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L142) **call_expression** `OnOK()`

### CDlgFindMap::OnBnClickedButtonHelperSearch — [L146–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L146-L149)

`void CDlgFindMap::OnBnClickedButtonHelperSearch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L148) **call_expression** `DataSearch()`

### CDlgFindMap::DataSearch — [L151–199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L151-L199)

`void CDlgFindMap::DataSearch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L153) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_MAP_SEARCH )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L153) **init_declarator** `nSEARCH = GetWin_Combo_Sel( this, IDC_COMBO_MAP_SEARCH )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L154) **call_expression** `GetWin_Text( this, IDC_EDIT_MAP_SEARCH )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L154) **init_declarator** `strSEARCH = GetWin_Text( this, IDC_EDIT_MAP_SEARCH )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L156) **call_expression** `m_vecResult.clear()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L158) **binary_expression** `strSEARCH.size() <= 0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L158) **call_expression** `strSEARCH.size()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L158) **if_statement** `if ( strSEARCH.size() <= 0 )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L160) **assignment_expression** `m_vecResult = m_vecMap`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164) **binary_expression** `i < (int)m_vecMap.size()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164) **call_expression** `m_vecMap.size()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164) **cast_expression** `(int)m_vecMap.size()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164) **for_statement** `for( int i = 0; i < (int)m_vecMap.size(); ++ i )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164) **init_declarator** `i = 0`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164) **update_expression** `++ i`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L167) **switch_statement** `switch( nSEARCH )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L169) **case_statement** `case 0`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L171) **call_expression** `m_vecMap[i].strNAME.c_str()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L171) **call_expression** `strFIND.Format( "<string>", m_vecMap[i].strNAME.c_str() )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L172) **break_statement** `break;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L173) **case_statement** `case 1`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L175) **call_expression** `strFIND.Format( "<string>", m_vecMap[i].sMAPID.wMainID )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L176) **break_statement** `break;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L177) **case_statement** `case 2`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L179) **call_expression** `strFIND.Format( "<string>", m_vecMap[i].sMAPID.wSubID )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L180) **break_statement** `break;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L183) **binary_expression** `strFIND.GetLength() <= 0`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L183) **call_expression** `strFIND.GetLength()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L183) **continue_statement** `continue;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L183) **if_statement** `if ( strFIND.GetLength() <= 0 )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L185) **call_expression** `strSEARCH.c_str()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L185) **init_declarator** `strSEARCH1 = strSEARCH.c_str()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L186) **call_expression** `strFIND.GetString()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L186) **init_declarator** `strSEARCH2 = strFIND.GetString()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L187) **call_expression** `std::transform ( strSEARCH1.begin(), strSEARCH1.end(), strSEARCH1.begin(), tolower )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L187) **call_expression** `strSEARCH1.begin()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L187) **call_expression** `strSEARCH1.end()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L188) **call_expression** `std::transform ( strSEARCH2.begin(), strSEARCH2.end(), strSEARCH2.begin(), tolower )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L188) **call_expression** `strSEARCH2.begin()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L188) **call_expression** `strSEARCH2.end()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L190) **call_expression** `strSEARCH1.c_str()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L190) **call_expression** `strSEARCH2.find(strSEARCH1.c_str())`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L190) **init_declarator** `found = strSEARCH2.find(strSEARCH1.c_str())`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L191) **binary_expression** `found!=std::string::npos`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L191) **if_statement** `if (found!=std::string::npos)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L193) **call_expression** `m_vecResult.push_back( m_vecMap[i] )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L198) **call_expression** `ShowResults()`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CDlgFindMap, CDialog)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L36) **call_expression** `BEGIN_MESSAGE_MAP(CDlgFindMap, CDialog)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L37) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_OK, OnBnClickedButtonOk)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L38) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_HELPER_SEARCH, OnBnClickedButtonHelperSearch)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L39) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L36)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L32)
- [`DataSearch`](../../symbols/94.md#sym-94a2332cd7ed320bdcbde53b1a1978f29c3d98ff): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L82), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L148)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L111)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L31)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L39)
- [`FindMapNode`](../../symbols/c0.md#sym-c013b35a924cb9807bd29303a0d962316bd7c2dd): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L171), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L175), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L179)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L52)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L51)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L134)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L183)
- [`GetMapList`](../../symbols/b6.md#sym-b657390ee379fa455d28a77ab5ffd798eafaa0fc): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L91)
- [`GetMaps`](../../symbols/2f.md#sym-2f61d7995adede2dfb63d9c6c9e6bce28ded3ff5): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L69)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L132)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L122), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L186)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L91), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L153)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L154)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L13)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L66)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L121)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L38)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L45)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L142)
- [`SMAPDATA_LIST`](../../symbols/a6.md#sym-a6a7c29be289f05208d0c207ee85ab6c14f57a7d): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L20)
- [`SNATIVEID`](../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L136)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L51)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L124)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L122), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L123)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L116), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L127)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L79)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L80)
- [`ShowResults`](../../symbols/7e.md#sym-7ef987a72d8b0378a421b717c3d615eefc1fdbe4): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L198)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L76)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L92), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L187), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L188)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L102), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L123), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L140), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L171), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L185), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L190)
- [`clear`](../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L18), [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L19), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L25), [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L26), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L89), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L156)
- [`cstring_dword`](../../symbols/14.md#sym-14fc62cb8fc04c2a166ff8fd21077d3b07c9de4b): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L122)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L93), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L187), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L188)
- [`find`](../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L190)
- [`push_back`](../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L104), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L193)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L113), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L158), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L164)
- [`transform`](../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L187), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L188)

## Lexical fallback (review macro or parser coverage)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L15) `CDlgFindMap::CDlgFindMap(CWnd* pParent )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L29) `void CDlgFindMap::DoDataExchange(CDataExchange* pDX)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindMap.cpp#L162) `else`
