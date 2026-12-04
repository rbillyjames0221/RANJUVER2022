# RanSource/EditorQuest/PageQuestTree.cpp

Source: [RanSource/EditorQuest/PageQuestTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp)

- Encoding: `utf-8-sig`; lines: 368
- Parsed function definitions: 18; syntax errors: 0
- Project membership: [RanSource/EditorQuest/EditorQuest.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L5) `EditorQuest.h` — relative-exact: [RanSource/EditorQuest/EditorQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L6) `PageQuestTree.h` — relative-exact: [RanSource/EditorQuest/PageQuestTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorQuest/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L15-L25) `CPageQuestTree::CPageQuestTree( LOGFONT logfont ) : CPropertyPage(CPageQuestTree::IDD) , m_pFont ( NULL )` → [`CPageQuestTree`](../../symbols/86.md#sym-860c788ba1a299a675c5b396c394c742f4949799)
- [L27–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L27-L32) `CPageQuestTree::~CPageQuestTree()` → [`~CPageQuestTree`](../../symbols/8f.md#sym-8f5937b562422c096e1f5508ea2cf1d95f41832e)
- [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L34-L38) `void CPageQuestTree::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L47–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L47-L57) `BOOL CPageQuestTree::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L59–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L59-L94) `BOOL CPageQuestTree::UpdateTree ()` → [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d)
- [L96–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L96-L103) `void CPageQuestTree::CleanAllQuest ()` → [`CleanAllQuest`](../../symbols/99.md#sym-99c779f8175c8353a731dd845b435573c3402509)
- [L105–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L105-L115) `const char* CPageQuestTree::GetFormatName ( PQUESTNODE pQuestNode )` → [`GetFormatName`](../../symbols/ae.md#sym-ae0cb7d6a6fb6fa63dba6375ebc23530c3c35865)
- [L117–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L117-L134) `BOOL CPageQuestTree::UpdateItem ( PQUESTNODE pQuestNode, HTREEITEM hMainItem )` → [`UpdateItem`](../../symbols/f7.md#sym-f7657caf39e925173e32c1693cc19774317eb575)
- [L136–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L136-L144) `void CPageQuestTree::UpdateName ()` → [`UpdateName`](../../symbols/53.md#sym-539e7b26b20e4394d26a5c2f93a931dbc6ec96a4)
- [L146–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L146-L156) `void CPageQuestTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMRClickTree`](../../symbols/13.md#sym-1338f1a23356f9ae02e45aaf467bbc176928a1d5)
- [L158–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L158-L175) `void CPageQuestTree::ForceSelectOnRightClick ( POINT pt )` → [`ForceSelectOnRightClick`](../../symbols/95.md#sym-95add543d30c51ae2670480e71b51debaeec025e)
- [L177–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L177-L235) `void CPageQuestTree::RunSelectMenu ( int nSelect )` → [`RunSelectMenu`](../../symbols/10.md#sym-10fc5b3607e8bf96b19a92c1287a43c6d191231b)
- [L237–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L237-L251) `int CPageQuestTree::GetSelectMenu ( POINT pt )` → [`GetSelectMenu`](../../symbols/d2.md#sym-d248939a5cede6303d92cc153bcaedd662b5d32f)
- [L253–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L253-L256) `void CPageQuestTree::SetSelectItem ( PQUESTNODE pQuestNode )` → [`SetSelectItem`](../../symbols/75.md#sym-75eb1af36fba4a002b61f77e6d1d689595b90fc3)
- [L258–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L258-L261) `PQUESTNODE CPageQuestTree::GetSelectItem ()` → [`GetSelectItem`](../../symbols/d3.md#sym-d321e9a5a1239c25bdbd93b1debe999210f22303)
- [L263–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L263-L322) `BOOL CPageQuestTree::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L324–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L324-L336) `void CPageQuestTree::SelectTree( DWORD dwID )` → [`SelectTree`](../../symbols/e1.md#sym-e1052c8123b4ea83d4e1443d4c9c7a31748d1651)
- [L338–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L338-L368) `void CPageQuestTree::CheckInvalid()` → [`CheckInvalid`](../../symbols/51.md#sym-51aaccc155b8855422bb28ac01e5cf6c9c9a5ab0)

### CPageQuestTree::CPageQuestTree — [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L15-L25)

`CPageQuestTree::CPageQuestTree( LOGFONT logfont ) : CPropertyPage(CPageQuestTree::IDD) , m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L19) **assignment_expression** `m_pFont = new CFont()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L19) **new_expression** `new CFont()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L20) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L22) **assignment_expression** `m_pDummyQuestNode = new QUESTNODE`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L22) **new_expression** `new QUESTNODE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L23) **assignment_expression** `m_pDummyQuestNode->pQUEST = new GLQUEST`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L23) **new_expression** `new GLQUEST`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L24) **assignment_expression** `m_bDummyHasQuest = FALSE`

### CPageQuestTree::~CPageQuestTree — [L27–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L27-L32)

`CPageQuestTree::~CPageQuestTree()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L29) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L30) **call_expression** `SAFE_DELETE ( m_pDummyQuestNode->pQUEST )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L31) **call_expression** `SAFE_DELETE ( m_pDummyQuestNode )`

### CPageQuestTree::DoDataExchange — [L34–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L34-L38)

`void CPageQuestTree::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L36) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L37) **call_expression** `DDX_Control(pDX, IDC_TREE, m_ctrlQuestTree)`

### CPageQuestTree::OnInitDialog — [L47–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L47-L57)

`BOOL CPageQuestTree::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L49) **call_expression** `CPropertyPage::OnInitDialog()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L51) **assignment_expression** `m_bDlgInit = TRUE`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L53) **call_expression** `CheckInvalid()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L54) **call_expression** `UpdateTree ()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L56) **return_statement** `return TRUE;`

### CPageQuestTree::UpdateTree — [L59–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L59-L94)

`BOOL CPageQuestTree::UpdateTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L61) **if_statement** `if ( !m_bDlgInit )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L61) **unary_expression** `!m_bDlgInit`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L62) **return_statement** `return FALSE;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L64) **call_expression** `CleanAllQuest ()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L66) **call_expression** `GLQuestMan::GetInstance()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L66) **call_expression** `GLQuestMan::GetInstance().GetMap()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L66) **init_declarator** `& m_mapQuestMap = GLQuestMan::GetInstance().GetMap()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L69) **init_declarator** `dwQuestID = 0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L70) **init_declarator** `pQuestNode = NULL`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L73) **call_expression** `m_ctrlQuestTree.SetRedraw( FALSE )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75) **assignment_expression** `iter_pos = m_mapQuestMap.begin()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75) **binary_expression** `iter_pos != m_mapQuestMap.end()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75) **call_expression** `m_mapQuestMap.begin()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75) **call_expression** `m_mapQuestMap.end()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75) **for_statement** `for ( iter_pos = m_mapQuestMap.begin(); iter_pos != m_mapQuestMap.end(); iter_pos++ )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75) **update_expression** `iter_pos++`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L77) **init_declarator** `hMainItem= NULL`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L79) **assignment_expression** `dwQuestID = (DWORD) iter_pos->first`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L79) **cast_expression** `(DWORD) iter_pos->first`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L80) **assignment_expression** `pQuestNode = (PQUESTNODE) &iter_pos->second`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L80) **binary_expression** `(PQUESTNODE) &iter_pos->second`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L82) **if_statement** `if ( pQuestNode )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L84) **assignment_expression** `strItem = GetFormatName ( pQuestNode )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L84) **call_expression** `GetFormatName ( pQuestNode )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L85) **assignment_expression** `hMainItem = m_ctrlQuestTree.InsertItem ( strItem, m_TreeRoot )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L85) **call_expression** `m_ctrlQuestTree.InsertItem ( strItem, m_TreeRoot )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L86) **call_expression** `m_ctrlQuestTree.SetItemData ( hMainItem, (DWORD_PTR)pQuestNode )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L86) **cast_expression** `(DWORD_PTR)pQuestNode`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L87) **assignment_expression** `m_TreeList[pQuestNode->pQUEST->m_sNID.dwID] = hMainItem`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L91) **call_expression** `m_ctrlQuestTree.SetRedraw( TRUE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L93) **return_statement** `return TRUE;`

### CPageQuestTree::CleanAllQuest — [L96–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L96-L103)

`void CPageQuestTree::CleanAllQuest ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L98) **if_statement** `if ( !m_bDlgInit )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L98) **unary_expression** `!m_bDlgInit`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L99) **return_statement** `return;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L101) **call_expression** `m_ctrlQuestTree.DeleteAllItems ()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L102) **assignment_expression** `m_TreeRoot = m_ctrlQuestTree.InsertItem ( "<string>" )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L102) **call_expression** `m_ctrlQuestTree.InsertItem ( "<string>" )`

### CPageQuestTree::GetFormatName — [L105–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L105-L115)

`const char* CPageQuestTree::GetFormatName ( PQUESTNODE pQuestNode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L107) **call_expression** `GASSERT ( pQuestNode->pQUEST )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L111) **if_statement** `if ( pQuestNode->pQUEST )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L112) **call_expression** `pQuestNode->pQUEST->m_strTITLE.c_str()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L112) **call_expression** `pQuestNode->strFILE.c_str()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L112) **call_expression** `strItem.Format ( "<string>", pQuestNode->pQUEST->m_sNID, (WORD)pQuestNode->pQUEST->m_emQuestArea, pQuestNode->pQUEST->m_strTITLE.c_str(), pQuestNode->strFILE.c_str() )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L112) **cast_expression** `(WORD)pQuestNode->pQUEST->m_emQuestArea`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L114) **call_expression** `strItem.GetString ()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L114) **return_statement** `return strItem.GetString ();`

### CPageQuestTree::UpdateItem — [L117–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L117-L134)

`BOOL CPageQuestTree::UpdateItem ( PQUESTNODE pQuestNode, HTREEITEM hMainItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L120) **assignment_expression** `strItem = GetFormatName ( pQuestNode )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L120) **call_expression** `GetFormatName ( pQuestNode )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L122) **if_statement** `if ( !hMainItem )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L122) **unary_expression** `!hMainItem`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L124) **assignment_expression** `hMainItem = m_ctrlQuestTree.InsertItem ( strItem, m_TreeRoot )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L124) **call_expression** `m_ctrlQuestTree.InsertItem ( strItem, m_TreeRoot )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L125) **call_expression** `m_ctrlQuestTree.SetItemData ( hMainItem, (DWORD_PTR)pQuestNode )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L125) **cast_expression** `(DWORD_PTR)pQuestNode`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L129) **call_expression** `m_ctrlQuestTree.InsertItem ( strItem, hMainItem )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L129) **init_declarator** `hSubItem = m_ctrlQuestTree.InsertItem ( strItem, hMainItem )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L130) **call_expression** `m_ctrlQuestTree.SetItemData ( hSubItem, (DWORD_PTR)pQuestNode )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L130) **cast_expression** `(DWORD_PTR)pQuestNode`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L133) **return_statement** `return TRUE;`

### CPageQuestTree::UpdateName — [L136–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L136-L144)

`void CPageQuestTree::UpdateName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L138) **call_expression** `m_ctrlQuestTree.GetSelectedItem ()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L138) **init_declarator** `hItem = m_ctrlQuestTree.GetSelectedItem ()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L139) **call_expression** `GASSERT ( hItem )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L140) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L140) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L140) **init_declarator** `pQuestNode = (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L141) **call_expression** `GASSERT ( pQuestNode )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L143) **call_expression** `GetFormatName ( pQuestNode )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L143) **call_expression** `m_ctrlQuestTree.SetItemText ( hItem, GetFormatName ( pQuestNode ) )`

### CPageQuestTree::OnNMRClickTree — [L146–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L146-L156)

`void CPageQuestTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L149) **assignment_expression** `*pResult = 0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L152) **call_expression** `GetCursorPos ( &OriginPoint )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L154) **call_expression** `ForceSelectOnRightClick ( OriginPoint )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L155) **call_expression** `GetSelectMenu ( OriginPoint )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L155) **call_expression** `RunSelectMenu ( GetSelectMenu ( OriginPoint ) )`

### CPageQuestTree::ForceSelectOnRightClick — [L158–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L158-L175)

`void CPageQuestTree::ForceSelectOnRightClick ( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L160) **call_expression** `m_ctrlQuestTree.ScreenToClient( &pt )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L162) **init_declarator** `uFlag = 0`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L163) **init_declarator** `pItemNode = NULL`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L164) **call_expression** `CPoint(pt)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L164) **call_expression** `m_ctrlQuestTree.HitTest ( CPoint(pt), &uFlag )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L164) **init_declarator** `hItem = m_ctrlQuestTree.HitTest ( CPoint(pt), &uFlag )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L166) **call_expression** `SetSelectItem ( NULL )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L167) **if_statement** `if ( hItem )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L169) **call_expression** `m_ctrlQuestTree.SelectItem ( hItem )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L170) **binary_expression** `uFlag & TVHT_ONITEMLABEL`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L170) **if_statement** `if ( uFlag & TVHT_ONITEMLABEL )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L172) **call_expression** `SetSelectItem ( (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem ) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L172) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L172) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`

### CPageQuestTree::RunSelectMenu — [L177–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L177-L235)

`void CPageQuestTree::RunSelectMenu ( int nSelect )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L179) **call_expression** `m_ctrlQuestTree.GetSelectedItem ()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L179) **init_declarator** `hItem = m_ctrlQuestTree.GetSelectedItem ()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L181) **init_declarator** `pQuestNode = NULL`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L182) **if_statement** `if ( hItem )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L184) **assignment_expression** `pQuestNode = (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L184) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L184) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L187) **switch_statement** `switch ( nSelect )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L189) **case_statement** `case ID_FILE_QUESTEDIT`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L191) **call_expression** `GetSelectItem ()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L191) **if_statement** `if ( GetSelectItem () )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L193) **call_expression** `m_pSheetTab->ActiveQuestBasicPage ( QUEST_TREE_PAGE, pQuestNode )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L195) **break_statement** `break;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L197) **case_statement** `case ID_FILE_QUESTSTEPEDIT`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L199) **call_expression** `GetSelectItem ()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L199) **if_statement** `if ( GetSelectItem () )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L201) **call_expression** `m_pSheetTab->ActiveQuestStepPage ( QUEST_TREE_PAGE, pQuestNode )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L203) **break_statement** `break;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L205) **case_statement** `case ID_FILE_ADD`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L207) **call_expression** `AddQuest()`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L208) **break_statement** `break;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L210) **case_statement** `case ID_FILE_DEL`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L212) **call_expression** `GetSelectItem ()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L212) **if_statement** `if ( GetSelectItem () )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L214) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO ) == IDYES`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L214) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L214) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO ) == IDYES )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L215) **call_expression** `DelQuest()`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L217) **break_statement** `break;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L219) **case_statement** `case ID_FILE_COPY`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L221) **call_expression** `CopyQuest ()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L222) **break_statement** `break;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L224) **case_statement** `case ID_FILE_PASTE`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L226) **call_expression** `PasteQuestNew ()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L227) **break_statement** `break;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L229) **case_statement** `case ID_FILE_PASTEVALUE`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L231) **binary_expression** `MessageBox ( "<string>", "<string>", MB_YESNO ) == IDYES`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L231) **call_expression** `MessageBox ( "<string>", "<string>", MB_YESNO )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L231) **if_statement** `if ( MessageBox ( "<string>", "<string>", MB_YESNO ) == IDYES )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L232) **call_expression** `PasteQuestValue ()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L233) **break_statement** `break;`

### CPageQuestTree::GetSelectMenu — [L237–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L237-L251)

`int CPageQuestTree::GetSelectMenu ( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L239) **init_declarator** `pMenuID = 0`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L241) **init_declarator** `SelectionMade = -1`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L243) **call_expression** `Menu.LoadMenu ( IDR_MENU_QUEST )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L243) **call_expression** `VERIFY ( Menu.LoadMenu ( IDR_MENU_QUEST ) )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L244) **call_expression** `Menu.GetSubMenu ( pMenuID )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L244) **init_declarator** `* pPopup = Menu.GetSubMenu ( pMenuID )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L245) **binary_expression** `pPopup != NULL`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L245) **call_expression** `ASSERT ( pPopup != NULL )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L247) **assignment_expression** `SelectionMade = pPopup->TrackPopupMenu ( TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD, pt.x, pt.y, this )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L247) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L247) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L247) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L247) **call_expression** `pPopup->TrackPopupMenu ( TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD, pt.x, pt.y, this )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L248) **call_expression** `pPopup->DestroyMenu ()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L250) **return_statement** `return SelectionMade;`

### CPageQuestTree::SetSelectItem — [L253–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L253-L256)

`void CPageQuestTree::SetSelectItem ( PQUESTNODE pQuestNode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L255) **assignment_expression** `m_pQuestNode = pQuestNode`

### CPageQuestTree::GetSelectItem — [L258–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L258-L261)

`PQUESTNODE CPageQuestTree::GetSelectItem ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L260) **return_statement** `return m_pQuestNode;`

### CPageQuestTree::PreTranslateMessage — [L263–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L263-L322)

`BOOL CPageQuestTree::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L265) **switch_statement** `switch ( pMsg->message )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L267) **case_statement** `case WM_KEYDOWN`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L269) **binary_expression** `pMsg->wParam == VK_RETURN`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L269) **if_statement** `if ( pMsg->wParam == VK_RETURN )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L271) **call_expression** `m_ctrlQuestTree.GetSelectedItem ()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L271) **init_declarator** `hItem = m_ctrlQuestTree.GetSelectedItem ()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L272) **if_statement** `if ( !hItem )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L272) **unary_expression** `!hItem`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L273) **return_statement** `return TRUE;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L275) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L275) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L275) **init_declarator** `pQuestNode = (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L276) **if_statement** `if ( !pQuestNode )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L276) **unary_expression** `!pQuestNode`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L277) **return_statement** `return TRUE;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L279) **call_expression** `m_pSheetTab->ActiveQuestBasicPage ( QUEST_BASIC_PAGE, pQuestNode )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L282) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L282) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L282) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L284) **binary_expression** `pMsg->wParam == "<string>"`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L284) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L286) **call_expression** `RunSelectMenu ( ID_FILE_COPY )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L290) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L290) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L290) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L292) **binary_expression** `pMsg->wParam == "<string>"`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L292) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L294) **call_expression** `m_ctrlQuestTree.GetSelectedItem ()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L294) **init_declarator** `hItem = m_ctrlQuestTree.GetSelectedItem ()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L295) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L295) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L295) **init_declarator** `pQuestNode = (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L296) **call_expression** `SetSelectItem ( pQuestNode )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L297) **call_expression** `RunSelectMenu ( ID_FILE_PASTE )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L301) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L301) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L301) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L303) **binary_expression** `pMsg->wParam == "<string>"`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L303) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L305) **call_expression** `m_ctrlQuestTree.GetSelectedItem ()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L305) **init_declarator** `hItem = m_ctrlQuestTree.GetSelectedItem ()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L306) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L306) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L306) **init_declarator** `pQuestNode = (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L307) **call_expression** `SetSelectItem ( pQuestNode )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L308) **call_expression** `RunSelectMenu ( ID_FILE_PASTEVALUE )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L312) **binary_expression** `::GetKeyState ( VK_DELETE ) < 0`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L312) **call_expression** `::GetKeyState ( VK_DELETE )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L312) **if_statement** `if ( ::GetKeyState ( VK_DELETE ) < 0 )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L314) **call_expression** `m_ctrlQuestTree.GetSelectedItem ()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L314) **init_declarator** `hItem = m_ctrlQuestTree.GetSelectedItem ()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L315) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L315) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L315) **init_declarator** `pQuestNode = (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L316) **call_expression** `SetSelectItem ( pQuestNode )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L317) **call_expression** `RunSelectMenu ( ID_FILE_DEL )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L319) **break_statement** `break;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L321) **call_expression** `CPropertyPage::PreTranslateMessage(pMsg)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L321) **return_statement** `return CPropertyPage::PreTranslateMessage(pMsg);`

### CPageQuestTree::SelectTree — [L324–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L324-L336)

`void CPageQuestTree::SelectTree( DWORD dwID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L326) **binary_expression** `dwID >=MAXWORD`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L326) **if_statement** `if ( dwID >=MAXWORD )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L326) **return_statement** `return;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L328) **init_declarator** `hItem = m_TreeList[dwID]`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L330) **call_expression** `SetSelectItem ( NULL )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L331) **call_expression** `m_ctrlQuestTree.SelectItem ( hItem )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L332) **call_expression** `SetSelectItem ( (PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem ) )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L332) **call_expression** `m_ctrlQuestTree.GetItemData ( hItem )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L332) **cast_expression** `(PQUESTNODE)m_ctrlQuestTree.GetItemData ( hItem )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L334) **call_expression** `GetDlgItem(IDC_TREE)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L334) **init_declarator** `*pWnd = GetDlgItem(IDC_TREE)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L335) **call_expression** `pWnd->SetFocus()`

### CPageQuestTree::CheckInvalid — [L338–368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L338-L368)

`void CPageQuestTree::CheckInvalid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L340) **call_expression** `GLQuestMan::GetInstance()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L340) **call_expression** `GLQuestMan::GetInstance().GetMap()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L340) **init_declarator** `& m_mapQuestMap = GLQuestMan::GetInstance().GetMap()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344) **assignment_expression** `iter_pos = m_mapQuestMap.begin()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344) **binary_expression** `iter_pos != m_mapQuestMap.end()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344) **call_expression** `m_mapQuestMap.begin()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344) **call_expression** `m_mapQuestMap.end()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344) **for_statement** `for ( iter_pos = m_mapQuestMap.begin(); iter_pos != m_mapQuestMap.end(); iter_pos++ )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344) **update_expression** `iter_pos++`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L346) **cast_expression** `(DWORD) iter_pos->first`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L346) **init_declarator** `dwQuestID = (DWORD) iter_pos->first`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L347) **binary_expression** `(PQUESTNODE) &iter_pos->second`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L347) **init_declarator** `pQuestNode = (PQUESTNODE) &iter_pos->second`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L349) **if_statement** `if ( pQuestNode )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L351) **if_statement** `if ( !pQuestNode->pQUEST )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L351) **unary_expression** `!pQuestNode->pQUEST`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L354) **call_expression** `pQuestNode->strFILE.c_str()`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L354) **call_expression** `strERROR.Format( "<string>", pQuestNode->strFILE.c_str() )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L356) **binary_expression** `MessageBox ( strERROR.GetString(), "<string>", MB_YESNO ) == IDYES`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L356) **call_expression** `MessageBox ( strERROR.GetString(), "<string>", MB_YESNO )`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L356) **call_expression** `strERROR.GetString()`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L356) **if_statement** `if ( MessageBox ( strERROR.GetString(), "<string>", MB_YESNO ) == IDYES )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L358) **call_expression** `vecDel.push_back( dwQuestID )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L364) **binary_expression** `i < vecDel.size()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L364) **call_expression** `vecDel.size()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L364) **for_statement** `for ( size_t i = 0; i < vecDel.size(); ++ i )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L364) **init_declarator** `i = 0`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L364) **update_expression** `++ i`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L366) **call_expression** `GLQuestMan::GetInstance()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L366) **call_expression** `GLQuestMan::GetInstance().Delete( vecDel[i] )`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageQuestTree, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L41) **call_expression** `BEGIN_MESSAGE_MAP(CPageQuestTree, CPropertyPage)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L42) **call_expression** `ON_NOTIFY(NM_RCLICK, IDC_TREE, OnNMRClickTree)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L43) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L245)
- [`ActiveQuestBasicPage`](../../symbols/d1.md#sym-d1e3fb2dbb733e26df206848fc235ba20f6fb9b2): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L193), [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L279)
- [`ActiveQuestStepPage`](../../symbols/95.md#sym-95326a5e3c56dda6c7d1adb41f5a3f0a7234e708): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L201)
- [`AddQuest`](../../symbols/7d.md#sym-7dc1cdce95ee0d8c2a054bffd20fe77ccff4f3a0): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L207)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L41)
- [`CPoint`](../../symbols/17.md#sym-17ed3c080468711fa2d813c6c7d65103fd166a39): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L164)
- [`CheckInvalid`](../../symbols/51.md#sym-51aaccc155b8855422bb28ac01e5cf6c9c9a5ab0): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L53)
- [`CleanAllQuest`](../../symbols/99.md#sym-99c779f8175c8353a731dd845b435573c3402509): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L64)
- [`CopyQuest`](../../symbols/7b.md#sym-7bca2ac2999e07e99597aa5cb4840ea5468f75a0): [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L221)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L20)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L37)
- [`DelQuest`](../../symbols/48.md#sym-48d292ccc3fca874243c79448a20961cebff8807): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L215)
- [`Delete`](../../symbols/f6.md#sym-f6fdbe48dc54dd86f63097a03bd24094dedd713a): [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L366)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L101)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L248)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L36)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L43)
- [`ForceSelectOnRightClick`](../../symbols/95.md#sym-95add543d30c51ae2670480e71b51debaeec025e): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L154)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L112), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L354)
- [`GASSERT`](../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L107), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L139), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L141)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L152)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L334)
- [`GetFormatName`](../../symbols/ae.md#sym-ae0cb7d6a6fb6fa63dba6375ebc23530c3c35865): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L84), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L120), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L143)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L66), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L340), [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L366)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L140), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L172), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L184), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L275), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L295), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L306), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L315), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L332)
- [`GetKeyState`](../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L282), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L290), [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L301), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L312)
- [`GetMap`](../../symbols/45.md#sym-45f5c0369e168abccb2c1a9be0f968eb93edcd93): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L66), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L340)
- [`GetSelectItem`](../../symbols/d3.md#sym-d321e9a5a1239c25bdbd93b1debe999210f22303): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L191), [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L199), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L212)
- [`GetSelectMenu`](../../symbols/d2.md#sym-d248939a5cede6303d92cc153bcaedd662b5d32f): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L155)
- [`GetSelectedItem`](../../symbols/55.md#sym-558efb082ae5b942b8e70aa7bdd4f64f32cb5cf1): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L138), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L179), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L271), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L294), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L305), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L314)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L114), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L356)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L244)
- [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L164)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L13)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L85), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L102), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L124), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L129)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L243)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L214), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L231), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L356)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L42)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L49)
- [`PasteQuestNew`](../../symbols/85.md#sym-858e702b8cad49d4150634c1b9f48bf3de9647a0): [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L226)
- [`PasteQuestValue`](../../symbols/f0.md#sym-f0caa5923a613e1e251ba05a6b41e177dca62268): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L232)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L321)
- [`RunSelectMenu`](../../symbols/10.md#sym-10fc5b3607e8bf96b19a92c1287a43c6d191231b): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L155), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L286), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L297), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L308), [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L317)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L29), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L30), [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L31)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L160)
- [`SelectItem`](../../symbols/99.md#sym-99a3d1ad15204c7a48cb457f90820d07d014c617): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L169), [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L331)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L335)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L86), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L125), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L130)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L143)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L73), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L91)
- [`SetSelectItem`](../../symbols/75.md#sym-75eb1af36fba4a002b61f77e6d1d689595b90fc3): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L166), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L172), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L296), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L307), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L316), [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L330), [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L332)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L247)
- [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L54)
- [`VERIFY`](../../symbols/af.md#sym-af5d1b291aa8b710775487860c09c6ea29ddfcca): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L243)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L112), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L354)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L75), [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L344)
- [`push_back`](../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L358)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L364)

## Lexical fallback (review macro or parser coverage)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L34) `void CPageQuestTree::DoDataExchange(CDataExchange* pDX)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L105) `const char* CPageQuestTree::GetFormatName ( PQUESTNODE pQuestNode )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L127) `else`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L146) `void CPageQuestTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/PageQuestTree.cpp#L263) `BOOL CPageQuestTree::PreTranslateMessage(MSG* pMsg)`
