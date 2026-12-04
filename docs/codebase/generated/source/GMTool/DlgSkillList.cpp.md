# RanSource/GMTool/DlgSkillList.cpp

Source: [RanSource/GMTool/DlgSkillList.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp)

- Encoding: `utf-8-sig`; lines: 224
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L6) `DlgSkillList.h` — relative-exact: [RanSource/GMTool/DlgSkillList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L9) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L10) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L11) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)

## Function list
- [L17–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L17-L22) `CDlgSkillList::CDlgSkillList(CWnd* pParent /*=NULL*/) : CDialog(CDlgSkillList::IDD, pParent) , m_pData(NULL)` → [`CDlgSkillList`](../../symbols/76.md#sym-76c5f980948c961d8fbb5855149a592a9035f2ae)
- [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L24-L29) `CDlgSkillList::CDlgSkillList(SCHARDATA2* pData, CWnd* pParent /*= NULL*/) : CDialog(CDlgSkillList::IDD, pParent) , m_pData(NULL)` → [`CDlgSkillList`](../../symbols/76.md#sym-76c5f980948c961d8fbb5855149a592a9035f2ae)
- [L32–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L32-L34) `CDlgSkillList::~CDlgSkillList()` → [`~CDlgSkillList`](../../symbols/d1.md#sym-d1d8cac86807c23f8cd3a7360ff351e5f6800b74)
- [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L36-L40) `void CDlgSkillList::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L52–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L52-L74) `BOOL CDlgSkillList::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L76–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L76-L91) `void CDlgSkillList::ReadData()` → [`ReadData`](../../symbols/d0.md#sym-d0133d40e55342d784990455fcdde77b74c121f2)
- [L93–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L93-L113) `void CDlgSkillList::ShowSkills()` → [`ShowSkills`](../../symbols/9e.md#sym-9ee5b3a353d5bd5b9143662185f04571cf6d7852)
- [L115–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L115-L119) `void CDlgSkillList::SelectionReset()` → [`SelectionReset`](../../symbols/70.md#sym-70eb20a3541a306a1298b137ed2c8f912b407ba8)
- [L121–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L121-L176) `void CDlgSkillList::SearchData()` → [`SearchData`](../../symbols/15.md#sym-158eec5a5ac5c865f13e62b3bb58a219d1586f77)
- [L178–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L178-L181) `void CDlgSkillList::OnBnClickedButtonSearch()` → [`OnBnClickedButtonSearch`](../../symbols/17.md#sym-17fd81204a5d2500e2ce6d231e93a61243d6d94d)
- [L183–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L183-L212) `void CDlgSkillList::OnLvnItemchangedSkillList(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnLvnItemchangedSkillList`](../../symbols/36.md#sym-36c0dcaaea812b5d2d463cea27d8522c417d69c5)
- [L214–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L214-L218) `void CDlgSkillList::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L220–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L220-L224) `void CDlgSkillList::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)

### CDlgSkillList::CDlgSkillList — [L17–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L17-L22)

`CDlgSkillList::CDlgSkillList(CWnd* pParent /*=NULL*/) : CDialog(CDlgSkillList::IDD, pParent) , m_pData(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgSkillList::CDlgSkillList — [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L24-L29)

`CDlgSkillList::CDlgSkillList(SCHARDATA2* pData, CWnd* pParent /*= NULL*/) : CDialog(CDlgSkillList::IDD, pParent) , m_pData(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L28) **assignment_expression** `m_pData = pData`

### CDlgSkillList::~CDlgSkillList — [L32–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L32-L34)

`CDlgSkillList::~CDlgSkillList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgSkillList::DoDataExchange — [L36–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L36-L40)

`void CDlgSkillList::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L38) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L39) **call_expression** `DDX_Control(pDX, IDC_SKILL_LIST, m_List)`

### CDlgSkillList::OnInitDialog — [L52–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L52-L74)

`BOOL CDlgSkillList::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L54) **call_expression** `CDialog::OnInitDialog()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L57) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L57) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L57) **call_expression** `m_List.GetExtendedStyle()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L57) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L58) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L59) **binary_expression** `( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L59) **binary_expression** `5* ( rectCtrl.right - rectCtrl.left )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L59) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L59) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 5* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L60) **binary_expression** `( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L60) **binary_expression** `70* ( rectCtrl.right - rectCtrl.left )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L60) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L60) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L61) **binary_expression** `( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L61) **binary_expression** `20* ( rectCtrl.right - rectCtrl.left )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L61) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L61) **call_expression** `m_List.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L63) **call_expression** `ReadData()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L64) **call_expression** `SelectionReset()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L66) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_SEARCH, GMTOOL_GLOBAL::strSkillDataSearchType, EMSKILLDATA_SEARCH_SIZE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L67) **call_expression** `GMTOOL_GLOBAL::strSkillDataSearchType[EMSKILLDATA_SEARCH_CLASS].c_str()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L67) **call_expression** `SetWin_Combo_Del( this, IDC_COMBO_SEARCH, GMTOOL_GLOBAL::strSkillDataSearchType[EMSKILLDATA_SEARCH_CLASS].c_str() )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L68) **call_expression** `GMTOOL_GLOBAL::strSkillDataSearchType[EMSKILLDATA_SEARCH_PET].c_str()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L68) **call_expression** `SetWin_Combo_Del( this, IDC_COMBO_SEARCH, GMTOOL_GLOBAL::strSkillDataSearchType[EMSKILLDATA_SEARCH_PET].c_str() )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L69) **call_expression** `SetWin_Text( this, IDC_EDIT_SEARCH, "<string>" )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L71) **call_expression** `SearchData()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L73) **return_statement** `return TRUE;`

### CDlgSkillList::ReadData — [L76–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L76-L91)

`void CDlgSkillList::ReadData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L78) **call_expression** `m_vecData.clear()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L80) **if_statement** `if ( !m_pData )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L80) **unary_expression** `!m_pData`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L81) **return_statement** `return;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L84) **call_expression** `m_pData->m_ExpSkills.begin()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L84) **init_declarator** `iter_start = m_pData->m_ExpSkills.begin()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L85) **call_expression** `m_pData->m_ExpSkills.end()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L85) **init_declarator** `iter_end = m_pData->m_ExpSkills.end()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L87) **binary_expression** `iter_start != iter_end`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L87) **for_statement** `for ( int i=0; iter_start != iter_end; ++iter_start, ++i )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L87) **init_declarator** `i=0`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L87) **update_expression** `++i`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L87) **update_expression** `++iter_start`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L88) **init_declarator** `&sSkill = (*iter_start).second`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L89) **call_expression** `m_vecData.push_back( sSkill )`

### CDlgSkillList::ShowSkills — [L93–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L93-L113)

`void CDlgSkillList::ShowSkills()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L95) **call_expression** `m_List.DeleteAllItems()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L97) **call_expression** `m_List.SetRedraw( FALSE )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99) **binary_expression** `i<(int)m_vecResult.size()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99) **call_expression** `m_vecResult.size()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99) **cast_expression** `(int)m_vecResult.size()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99) **for_statement** `for ( int i=0; i<(int)m_vecResult.size(); i++ )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99) **init_declarator** `i=0`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99) **update_expression** `i++`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L100) **init_declarator** `sData = m_vecResult[i]`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L101) **call_expression** `GLSkillMan::GetInstance()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L101) **call_expression** `GLSkillMan::GetInstance().GetData( sData.sNativeID )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L101) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sData.sNativeID )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L102) **if_statement** `if ( !pSKILL )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L102) **unary_expression** `!pSKILL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L103) **continue_statement** `continue;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L106) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107) **call_expression** `_HLIB::cstringformat( "<string>", sData.sNativeID.wMainID, sData.sNativeID.wSubID, pSKILL->GetName() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107) **call_expression** `_HLIB::cstringformat( "<string>", sData.sNativeID.wMainID, sData.sNativeID.wSubID, pSKILL->GetName() ).GetString()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107) **call_expression** `m_List.SetItemText( i, 1, _HLIB::cstringformat( "<string>", sData.sNativeID.wMainID, sData.sNativeID.wSubID, pSKILL->GetName() ).GetString() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107) **call_expression** `pSKILL->GetName()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L108) **call_expression** `COMMENT::SKILL_LEVEL[sData.wLevel].c_str()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L108) **call_expression** `m_List.SetItemText( i, 2, COMMENT::SKILL_LEVEL[sData.wLevel].c_str() )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L109) **call_expression** `m_List.SetItemData ( i, sData.sNativeID.dwID )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L112) **call_expression** `m_List.SetRedraw( TRUE )`

### CDlgSkillList::SelectionReset — [L115–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L115-L119)

`void CDlgSkillList::SelectionReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L117) **assignment_expression** `m_SELECTED = NATIVEID_NULL()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L117) **call_expression** `NATIVEID_NULL()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L118) **call_expression** `SetWin_Text( this, IDC_EDIT_SEL_NAME, "<string>" )`

### CDlgSkillList::SearchData — [L121–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L121-L176)

`void CDlgSkillList::SearchData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L123) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_SEARCH )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L123) **call_expression** `static_cast<EMSKILLDATA_SEARCH> ( GetWin_Combo_Sel( this, IDC_COMBO_SEARCH ))`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L123) **init_declarator** `emSEARCH = static_cast<EMSKILLDATA_SEARCH> ( GetWin_Combo_Sel( this, IDC_COMBO_SEARCH ))`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L124) **call_expression** `GetWin_Text( this, IDC_EDIT_SEARCH )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L124) **init_declarator** `strSEARCH = GetWin_Text( this, IDC_EDIT_SEARCH )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L126) **call_expression** `m_vecResult.clear()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L128) **binary_expression** `strSEARCH.size() <= 0`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L128) **call_expression** `strSEARCH.size()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L128) **if_statement** `if ( strSEARCH.size() <= 0 )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L130) **assignment_expression** `m_vecResult = m_vecData`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134) **binary_expression** `i<(int)m_vecData.size()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134) **call_expression** `m_vecData.size()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134) **cast_expression** `(int)m_vecData.size()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134) **for_statement** `for( int i=0; i<(int)m_vecData.size(); ++i )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134) **init_declarator** `i=0`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134) **update_expression** `++i`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L136) **init_declarator** `sData = m_vecData[i]`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L137) **call_expression** `GLSkillMan::GetInstance()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L137) **call_expression** `GLSkillMan::GetInstance().GetData( sData.sNativeID )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L137) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sData.sNativeID )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L138) **if_statement** `if ( !pSKILL )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L138) **unary_expression** `!pSKILL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L139) **continue_statement** `continue;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L143) **switch_statement** `switch( emSEARCH )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L145) **case_statement** `case EMSKILLDATA_SEARCH_NAME`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L146) **call_expression** `pSKILL->GetName()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L146) **call_expression** `strFIND.Format( "<string>", pSKILL->GetName() )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L147) **break_statement** `break;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L149) **case_statement** `case EMSKILLDATA_SEARCH_MID`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L150) **call_expression** `strFIND.Format( "<string>", pSKILL->m_sBASIC.sNATIVEID.wMainID )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L151) **break_statement** `break;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L153) **case_statement** `case EMSKILLDATA_SEARCH_SID`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L154) **call_expression** `strFIND.Format( "<string>", pSKILL->m_sBASIC.sNATIVEID.wSubID )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L155) **break_statement** `break;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L158) **binary_expression** `strFIND.GetLength() <= 0`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L158) **call_expression** `strFIND.GetLength()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L158) **if_statement** `if ( strFIND.GetLength() <= 0 )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L159) **continue_statement** `continue;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L162) **call_expression** `strSEARCH.c_str()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L162) **init_declarator** `strSEARCH1 = strSEARCH.c_str()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L163) **call_expression** `strFIND.GetString()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L163) **init_declarator** `strSEARCH2 = strFIND.GetString()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L164) **call_expression** `std::transform ( strSEARCH1.begin(), strSEARCH1.end(), strSEARCH1.begin(), tolower )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L164) **call_expression** `strSEARCH1.begin()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L164) **call_expression** `strSEARCH1.end()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L165) **call_expression** `std::transform ( strSEARCH2.begin(), strSEARCH2.end(), strSEARCH2.begin(), tolower )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L165) **call_expression** `strSEARCH2.begin()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L165) **call_expression** `strSEARCH2.end()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L167) **call_expression** `strSEARCH1.c_str()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L167) **call_expression** `strSEARCH2.find(strSEARCH1.c_str())`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L167) **init_declarator** `found = strSEARCH2.find(strSEARCH1.c_str())`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L168) **binary_expression** `found!=std::string::npos`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L168) **if_statement** `if (found!=std::string::npos)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L170) **call_expression** `m_vecResult.push_back( sData )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L175) **call_expression** `ShowSkills()`

### CDlgSkillList::OnBnClickedButtonSearch — [L178–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L178-L181)

`void CDlgSkillList::OnBnClickedButtonSearch()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L180) **call_expression** `SearchData()`

### CDlgSkillList::OnLvnItemchangedSkillList — [L183–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L183-L212)

`void CDlgSkillList::OnLvnItemchangedSkillList(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L185) **call_expression** `reinterpret_cast<LPNMLISTVIEW>(pNMHDR)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L185) **init_declarator** `pNMLV = reinterpret_cast<LPNMLISTVIEW>(pNMHDR)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L187) **assignment_expression** `*pResult = 0`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L189) **call_expression** `SelectionReset()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L191) **if_statement** `if ( !m_pData )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L191) **unary_expression** `!m_pData`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L192) **return_statement** `return;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L195) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L195) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L195) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L196) **binary_expression** `nSelect == -1`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L196) **if_statement** `if( nSelect == -1 )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L196) **return_statement** `return;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L197) **call_expression** `m_List.GetItemData ( nSelect )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L197) **cast_expression** `(DWORD) m_List.GetItemData ( nSelect )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L197) **init_declarator** `dwID = (DWORD) m_List.GetItemData ( nSelect )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L199) **call_expression** `m_pData->m_ExpSkills.find(dwID)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L199) **init_declarator** `iter_data = m_pData->m_ExpSkills.find(dwID)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L200) **binary_expression** `iter_data != m_pData->m_ExpSkills.end()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L200) **call_expression** `m_pData->m_ExpSkills.end()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L200) **if_statement** `if ( iter_data != m_pData->m_ExpSkills.end() )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L201) **init_declarator** `&sSkill = (*iter_data).second`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L203) **call_expression** `GLSkillMan::GetInstance()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L203) **call_expression** `GLSkillMan::GetInstance().GetData( sSkill.sNativeID )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L203) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sSkill.sNativeID )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L204) **if_statement** `if ( pSKILL )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L205) **assignment_expression** `m_SELECTED = pSKILL->m_sBASIC.sNATIVEID`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L208) **call_expression** `pSKILL->GetName()`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L208) **call_expression** `strNAME.Format ( "<string>", m_SELECTED.wMainID, m_SELECTED.wSubID, pSKILL->GetName() )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L209) **call_expression** `SetWin_Text( this, IDC_EDIT_SEL_NAME, strNAME.GetString() )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L209) **call_expression** `strNAME.GetString()`

### CDlgSkillList::OnBnClickedOk — [L214–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L214-L218)

`void CDlgSkillList::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L217) **call_expression** `CDialog::OnOK()`

### CDlgSkillList::OnBnClickedCancel — [L220–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L220-L224)

`void CDlgSkillList::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L223) **call_expression** `CDialog::OnCancel()`

## Global, member initializer and inline expression evidence
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L15) **call_expression** `IMPLEMENT_DYNAMIC(CDlgSkillList, CDialog)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L43) **call_expression** `BEGIN_MESSAGE_MAP(CDlgSkillList, CDialog)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SEARCH, OnBnClickedButtonSearch)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L45) **call_expression** `ON_NOTIFY(LVN_ITEMCHANGED, IDC_SKILL_LIST, OnLvnItemchangedSkillList)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L46) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L47) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L48) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L43)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L39)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L95)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L38)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L48)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L146), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L150), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L154), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L208)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L58)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L101), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L137), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L203)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L57)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L101), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L137), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L203)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L197)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L158)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L146), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L208)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L195)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L163), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L209)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L123)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L124)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L15)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L61)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L106)
- [`NATIVEID_NULL`](../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L117)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L44), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L47)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L45)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L223)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L54)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L217)
- [`ReadData`](../../symbols/d0.md#sym-d0133d40e55342d784990455fcdde77b74c121f2): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L63)
- [`SearchData`](../../symbols/15.md#sym-158eec5a5ac5c865f13e62b3bb58a219d1586f77): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L71), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L180)
- [`SelectionReset`](../../symbols/70.md#sym-70eb20a3541a306a1298b137ed2c8f912b407ba8): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L64), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L189)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L57)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L109)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L108)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L97), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L112)
- [`SetWin_Combo_Del`](../../symbols/e5.md#sym-e556aa7464a7437182126e047fb2a90b14bb4d43): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L68)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L66)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L69), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L118), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L209)
- [`ShowSkills`](../../symbols/9e.md#sym-9ee5b3a353d5bd5b9143662185f04571cf6d7852): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L175)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L84), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L164), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L165)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L68), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L108), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L162), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L167)
- [`clear`](../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L78), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L126)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L107)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L85), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L164), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L165), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L200)
- [`find`](../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L167), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L199)
- [`push_back`](../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L89), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L170)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L185)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L99), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L128), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L134)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L123)
- [`transform`](../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L164), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L165)

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L17) `CDlgSkillList::CDlgSkillList(CWnd* pParent )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L24) `CDlgSkillList::CDlgSkillList(SCHARDATA2* pData, CWnd* pParent )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L36) `void CDlgSkillList::DoDataExchange(CDataExchange* pDX)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L132) `else`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSkillList.cpp#L183) `void CDlgSkillList::OnLvnItemchangedSkillList(NMHDR *pNMHDR, LRESULT *pResult)`
