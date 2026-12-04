# RanSource/EditorItem/PageTree.cpp

Source: [RanSource/EditorItem/PageTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp)

- Encoding: `utf-8-sig`; lines: 317
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/EditorItem/EditorItem.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/EditorItem.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L5) `EditorItem.h` — relative-exact: [RanSource/EditorItem/EditorItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/EditorItem.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L6) `PageTree.h` — relative-exact: [RanSource/EditorItem/PageTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorItem/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h)

## Function list
- [L13–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L13-L23) `CPageTree::CPageTree(LOGFONT logfont) : CPropertyPage(CPageTree::IDD), m_pFont ( NULL )` → [`CPageTree`](../../symbols/b8.md#sym-b830c403ccae3872d03d1f78c112aa5e441b2f50)
- [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L25-L30) `CPageTree::~CPageTree()` → [`~CPageTree`](../../symbols/1b.md#sym-1bb02ef9a5a96df87dc7e499bc449c027c26395b)
- [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L32-L36) `void CPageTree::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L45–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L45-L56) `BOOL CPageTree::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L58–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L58-L94) `BOOL CPageTree::UpdateTree ()` → [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d)
- [L96–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L96-L154) `BOOL CPageTree::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L156–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L156-L167) `void CPageTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMRClickTree`](../../symbols/13.md#sym-1338f1a23356f9ae02e45aaf467bbc176928a1d5)
- [L169–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L169-L185) `void CPageTree::ForceSelectOnRightClick ( POINT pt )` → [`ForceSelectOnRightClick`](../../symbols/95.md#sym-95add543d30c51ae2670480e71b51debaeec025e)
- [L187–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L187-L198) `int CPageTree::GetSelectMenu ( POINT pt )` → [`GetSelectMenu`](../../symbols/d2.md#sym-d248939a5cede6303d92cc153bcaedd662b5d32f)
- [L200–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L200-L276) `void CPageTree::RunSelectMenu ( int nSelect )` → [`RunSelectMenu`](../../symbols/10.md#sym-10fc5b3607e8bf96b19a92c1287a43c6d191231b)
- [L278–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L278-L291) `void CPageTree::SelectTree( WORD wMID, WORD wSID )` → [`SelectTree`](../../symbols/e1.md#sym-e1052c8123b4ea83d4e1443d4c9c7a31748d1651)
- [L293–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L293-L308) `BOOL CPageTree::UpdateItem ( SITEM* pItem, HTREEITEM hMainItem )` → [`UpdateItem`](../../symbols/f7.md#sym-f7657caf39e925173e32c1693cc19774317eb575)
- [L310–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L310-L317) `void CPageTree::UpdateName ()` → [`UpdateName`](../../symbols/53.md#sym-539e7b26b20e4394d26a5c2f93a931dbc6ec96a4)

### CPageTree::CPageTree — [L13–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L13-L23)

`CPageTree::CPageTree(LOGFONT logfont) : CPropertyPage(CPageTree::IDD), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L17) **assignment_expression** `m_bDlgInit = FALSE`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L18) **assignment_expression** `m_pFont = new CFont()`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L18) **new_expression** `new CFont()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L19) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L21) **assignment_expression** `m_pDummyItemNode = new CItemNode`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L21) **new_expression** `new CItemNode`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L22) **assignment_expression** `m_bDummyHasItem = FALSE`

### CPageTree::~CPageTree — [L25–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L25-L30)

`CPageTree::~CPageTree()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L27) **call_expression** `SAFE_DELETE ( m_pDummyItemNode )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L28) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L29) **call_expression** `m_MapsList.CleanUp()`

### CPageTree::DoDataExchange — [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L32-L36)

`void CPageTree::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L34) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L35) **call_expression** `DDX_Control(pDX, IDC_TREE, m_ctrlTree)`

### CPageTree::OnInitDialog — [L45–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L45-L56)

`BOOL CPageTree::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L47) **call_expression** `CPropertyPage::OnInitDialog()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L48) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L49) **assignment_expression** `m_bDlgInit = TRUE`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L51) **call_expression** `m_MapsList.LoadMapsListFile( "<string>" )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L53) **call_expression** `UpdateTree ()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L55) **return_statement** `return TRUE;`

### CPageTree::UpdateTree — [L58–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L58-L94)

`BOOL CPageTree::UpdateTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L60) **if_statement** `if ( !m_bDlgInit )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L60) **return_statement** `return FALSE;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L60) **unary_expression** `!m_bDlgInit`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L62) **call_expression** `m_ctrlTree.DeleteAllItems ()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L63) **call_expression** `m_ctrlTree.SetRedraw( FALSE )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L65) **assignment_expression** `m_TreeRoot = m_ctrlTree.InsertItem ( "<string>" )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L65) **call_expression** `m_ctrlTree.InsertItem ( "<string>" )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L67) **binary_expression** `MID < GLItemMan::MAX_MID`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L67) **for_statement** `for ( int MID = 0; MID < GLItemMan::MAX_MID; MID++ )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L67) **init_declarator** `MID = 0`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L67) **update_expression** `MID++`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L69) **init_declarator** `hMainItem = NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L70) **init_declarator** `hSubItem = NULL`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L71) **binary_expression** `SID < GLItemMan::MAX_SID`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L71) **for_statement** `for ( int SID = 0; SID < GLItemMan::MAX_SID; SID++ )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L71) **init_declarator** `SID = 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L71) **update_expression** `SID++`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L73) **call_expression** `GLItemMan::GetInstance()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L73) **call_expression** `GLItemMan::GetInstance().GetItem ( MID, SID )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L73) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( MID, SID )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L74) **if_statement** `if ( pItem )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L76) **call_expression** `GetFormatName ( pItem )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L76) **init_declarator** `strItem = GetFormatName ( pItem )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L77) **if_statement** `if ( !hMainItem )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L77) **unary_expression** `!hMainItem`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L79) **assignment_expression** `hMainItem = m_ctrlTree.InsertItem ( strItem, m_TreeRoot )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L79) **call_expression** `m_ctrlTree.InsertItem ( strItem, m_TreeRoot )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L80) **call_expression** `m_ctrlTree.SetItemData ( hMainItem, (DWORD_PTR)pItem )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L80) **cast_expression** `(DWORD_PTR)pItem`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L81) **assignment_expression** `m_TreeList[MID][SID] = hMainItem`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L83) **assignment_expression** `hSubItem = m_ctrlTree.InsertItem ( strItem, hMainItem )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L83) **call_expression** `m_ctrlTree.InsertItem ( strItem, hMainItem )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L84) **call_expression** `m_ctrlTree.SetItemData ( hSubItem, (DWORD_PTR)pItem )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L84) **cast_expression** `(DWORD_PTR)pItem`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L85) **assignment_expression** `m_TreeList[MID][SID] = hSubItem`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L91) **call_expression** `m_ctrlTree.SetRedraw( TRUE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L93) **return_statement** `return TRUE;`

### CPageTree::PreTranslateMessage — [L96–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L96-L154)

`BOOL CPageTree::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L98) **switch_statement** `switch ( pMsg->message )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L100) **case_statement** `case WM_KEYDOWN`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L102) **binary_expression** `pMsg->wParam == VK_RETURN`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L102) **if_statement** `if ( pMsg->wParam == VK_RETURN )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L104) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L104) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L105) **if_statement** `if ( !hItem )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L105) **return_statement** `return TRUE;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L105) **unary_expression** `!hItem`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L107) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L107) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L107) **init_declarator** `pItemNode = (PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L108) **if_statement** `if ( !pItemNode )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L108) **return_statement** `return TRUE;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L108) **unary_expression** `!pItemNode`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L110) **call_expression** `m_pSheetTab->ActivePageEdit1 ( PAGE_TREE, &pItemNode->m_sItem )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L113) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L113) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L113) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L115) **binary_expression** `pMsg->wParam == "<string>"`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L115) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L117) **call_expression** `RunSelectMenu ( ID_TOOL_COPY )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L121) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L121) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L121) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L123) **binary_expression** `pMsg->wParam == "<string>"`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L123) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L125) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L125) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L126) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L126) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L126) **init_declarator** `pItemNode = (PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L127) **call_expression** `SetSelectItem ( pItemNode )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L128) **call_expression** `RunSelectMenu ( ID_TOOL_PASTE_NEW )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L132) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L132) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L132) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L134) **binary_expression** `pMsg->wParam == "<string>"`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L134) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L136) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L136) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L137) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L137) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L137) **init_declarator** `pItemNode = (PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L138) **call_expression** `SetSelectItem ( pItemNode )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L139) **call_expression** `RunSelectMenu ( ID_TOOL_PASTE_VAL )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L143) **binary_expression** `::GetKeyState ( VK_DELETE ) < 0`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L143) **call_expression** `::GetKeyState ( VK_DELETE )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L143) **if_statement** `if ( ::GetKeyState ( VK_DELETE ) < 0 )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L145) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L145) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L146) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L146) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L146) **init_declarator** `pItemNode = (PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L147) **call_expression** `SetSelectItem ( pItemNode )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L148) **call_expression** `RunSelectMenu ( ID_TOOL_DELETE )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L151) **break_statement** `break;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L153) **call_expression** `CPropertyPage::PreTranslateMessage(pMsg)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L153) **return_statement** `return CPropertyPage::PreTranslateMessage(pMsg);`

### CPageTree::OnNMRClickTree — [L156–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L156-L167)

`void CPageTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L159) **assignment_expression** `*pResult = 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L161) **assignment_expression** `*pResult = 0`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L164) **call_expression** `GetCursorPos ( &OriginPoint )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L165) **call_expression** `ForceSelectOnRightClick ( OriginPoint )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L166) **call_expression** `GetSelectMenu ( OriginPoint )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L166) **call_expression** `RunSelectMenu ( GetSelectMenu ( OriginPoint ) )`

### CPageTree::ForceSelectOnRightClick — [L169–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L169-L185)

`void CPageTree::ForceSelectOnRightClick ( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L171) **call_expression** `m_ctrlTree.ScreenToClient( &pt )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L172) **init_declarator** `uFlag = 0`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L173) **init_declarator** `pItemNode = NULL`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L174) **call_expression** `CPoint(pt)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L174) **call_expression** `m_ctrlTree.HitTest ( CPoint(pt), &uFlag )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L174) **init_declarator** `hItem = m_ctrlTree.HitTest ( CPoint(pt), &uFlag )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L176) **call_expression** `SetSelectItem ( NULL )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L177) **if_statement** `if ( hItem )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L179) **call_expression** `m_ctrlTree.SelectItem ( hItem )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L180) **binary_expression** `uFlag & TVHT_ONITEMLABEL`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L180) **if_statement** `if ( uFlag & TVHT_ONITEMLABEL )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L182) **call_expression** `SetSelectItem ( (PITEMNODE)m_ctrlTree.GetItemData ( hItem ) )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L182) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L182) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`

### CPageTree::GetSelectMenu — [L187–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L187-L198)

`int CPageTree::GetSelectMenu ( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L189) **init_declarator** `pMenuID = 0`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L191) **init_declarator** `SelectionMade = -1`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L192) **call_expression** `Menu.LoadMenu ( IDR_MENU_EDIT )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L192) **call_expression** `VERIFY ( Menu.LoadMenu ( IDR_MENU_EDIT ) )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L193) **call_expression** `Menu.GetSubMenu ( pMenuID )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L193) **init_declarator** `* pPopup = Menu.GetSubMenu ( pMenuID )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L194) **binary_expression** `pPopup != NULL`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L194) **call_expression** `ASSERT ( pPopup != NULL )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L195) **assignment_expression** `SelectionMade = pPopup->TrackPopupMenu ( TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD, pt.x, pt.y, this )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L195) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L195) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L195) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L195) **call_expression** `pPopup->TrackPopupMenu ( TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD, pt.x, pt.y, this )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L196) **call_expression** `pPopup->DestroyMenu ()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L197) **return_statement** `return SelectionMade;`

### CPageTree::RunSelectMenu — [L200–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L200-L276)

`void CPageTree::RunSelectMenu ( int nSelect )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L202) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L202) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L204) **init_declarator** `pItemNode = NULL`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L205) **if_statement** `if ( hItem )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L207) **assignment_expression** `pItemNode = (PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L207) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L207) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L210) **switch_statement** `switch ( nSelect )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L212) **case_statement** `case ID_TOOL_EDIT1`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L214) **call_expression** `GetSelectItem ()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L214) **if_statement** `if ( GetSelectItem () )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L216) **if_statement** `if ( m_pSheetTab )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L218) **call_expression** `m_pSheetTab->ActivePageEdit1( PAGE_TREE, &pItemNode->m_sItem )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L221) **break_statement** `break;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L223) **case_statement** `case ID_TOOL_EDIT2`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L225) **call_expression** `GetSelectItem ()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L225) **if_statement** `if ( GetSelectItem () )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L227) **if_statement** `if ( m_pSheetTab )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L229) **call_expression** `m_pSheetTab->ActivePageEdit2( PAGE_TREE, &pItemNode->m_sItem )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L232) **break_statement** `break;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L234) **case_statement** `case ID_TOOL_ADD`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L236) **call_expression** `AddItem ()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L238) **break_statement** `break;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L239) **case_statement** `case ID_TOOL_DELETE`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L241) **call_expression** `GetSelectItem ()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L241) **if_statement** `if ( GetSelectItem () )`
- [L244–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L244-L247) **call_expression** `strTemp.Format ( "<string>" ,GetSelectItem ()->m_sItem.sBasicOp.sNativeID.wMainID ,GetSelectItem ()->m_sItem.sBasicOp.sNativeID.wSubID ,GetSelectItem ()->m_sItem.GetName() )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L245) **call_expression** `GetSelectItem ()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L246) **call_expression** `GetSelectItem ()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L247) **call_expression** `GetSelectItem ()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L247) **call_expression** `GetSelectItem ()->m_sItem.GetName()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L249) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L249) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L249) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L250) **call_expression** `DelItem()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L252) **break_statement** `break;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L253) **case_statement** `case ID_TOOL_COPY`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L255) **call_expression** `CopyItem ()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L256) **break_statement** `break;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L257) **case_statement** `case ID_TOOL_PASTE_NEW`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L259) **call_expression** `PasteItemNew ()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L260) **break_statement** `break;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L261) **case_statement** `case ID_TOOL_PASTE_VAL`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L263) **call_expression** `GetSelectItem ()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L263) **if_statement** `if ( GetSelectItem () )`
- [L266–269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L266-L269) **call_expression** `strTemp.Format ( "<string>" ,GetSelectItem ()->m_sItem.sBasicOp.sNativeID.wMainID ,GetSelectItem ()->m_sItem.sBasicOp.sNativeID.wSubID ,GetSelectItem ()->m_sItem.GetName() )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L267) **call_expression** `GetSelectItem ()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L268) **call_expression** `GetSelectItem ()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L269) **call_expression** `GetSelectItem ()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L269) **call_expression** `GetSelectItem ()->m_sItem.GetName()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L271) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L271) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L271) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L272) **call_expression** `PasteItemValue ()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L274) **break_statement** `break;`

### CPageTree::SelectTree — [L278–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L278-L291)

`void CPageTree::SelectTree( WORD wMID, WORD wSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L280) **binary_expression** `wMID >=GLItemMan::MAX_MID`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L280) **if_statement** `if ( wMID >=GLItemMan::MAX_MID )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L280) **return_statement** `return;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L281) **binary_expression** `wSID >= GLItemMan::MAX_SID`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L281) **if_statement** `if ( wSID >= GLItemMan::MAX_SID)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L281) **return_statement** `return;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L283) **init_declarator** `hItem = m_TreeList[wMID][wSID]`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L285) **call_expression** `SetSelectItem ( NULL )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L286) **call_expression** `m_ctrlTree.SelectItem ( hItem )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L287) **call_expression** `SetSelectItem ( (PITEMNODE)m_ctrlTree.GetItemData ( hItem ) )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L287) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L287) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L289) **call_expression** `GetDlgItem(IDC_TREE)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L289) **init_declarator** `*pWnd = GetDlgItem(IDC_TREE)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L290) **call_expression** `pWnd->SetFocus()`

### CPageTree::UpdateItem — [L293–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L293-L308)

`BOOL CPageTree::UpdateItem ( SITEM* pItem, HTREEITEM hMainItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L296) **assignment_expression** `strItem = GetFormatName ( pItem )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L296) **call_expression** `GetFormatName ( pItem )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L298) **if_statement** `if ( !hMainItem )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L298) **unary_expression** `!hMainItem`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L300) **assignment_expression** `hMainItem = m_ctrlTree.InsertItem ( strItem, m_TreeRoot )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L300) **call_expression** `m_ctrlTree.InsertItem ( strItem, m_TreeRoot )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L301) **call_expression** `m_ctrlTree.SetItemData ( hMainItem, (DWORD_PTR)pItem )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L301) **cast_expression** `(DWORD_PTR)pItem`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L303) **call_expression** `m_ctrlTree.InsertItem ( strItem, hMainItem )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L303) **init_declarator** `hSubItem = m_ctrlTree.InsertItem ( strItem, hMainItem )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L304) **call_expression** `m_ctrlTree.SetItemData ( hSubItem, (DWORD_PTR)pItem )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L304) **cast_expression** `(DWORD_PTR)pItem`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L307) **return_statement** `return TRUE;`

### CPageTree::UpdateName — [L310–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L310-L317)

`void CPageTree::UpdateName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L312) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L312) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L313) **call_expression** `GASSERT ( hItem )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L314) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L314) **cast_expression** `(PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L314) **init_declarator** `pItemNode = (PITEMNODE)m_ctrlTree.GetItemData ( hItem )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L315) **call_expression** `GASSERT ( pItemNode )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L316) **call_expression** `GetFormatName ( &pItemNode->m_sItem )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L316) **call_expression** `m_ctrlTree.SetItemText ( hItem, GetFormatName ( &pItemNode->m_sItem ) )`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L11) **call_expression** `IMPLEMENT_DYNAMIC(CPageTree, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L39) **call_expression** `BEGIN_MESSAGE_MAP(CPageTree, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L40) **call_expression** `ON_NOTIFY(NM_RCLICK, IDC_TREE, OnNMRClickTree)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L41) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L194)
- [`ActivePageEdit1`](../../symbols/c0.md#sym-c03f0b242fdc594f79d309da2e1521641d0adf30): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L110), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L218)
- [`ActivePageEdit2`](../../symbols/cf.md#sym-cfdf3ed63b73faaf44465db90b0029316554ba8d): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L229)
- [`AddItem`](../../symbols/34.md#sym-34951baf1d6c0f88f534cfbff9e2ddfd724dd1de): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L236)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L39)
- [`CPoint`](../../symbols/17.md#sym-17ed3c080468711fa2d813c6c7d65103fd166a39): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L174)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L48)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L29)
- [`CopyItem`](../../symbols/88.md#sym-8831ff7a9d516a498a45cf09a95059b6de6d8cb2): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L255)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L19)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L35)
- [`DelItem`](../../symbols/60.md#sym-60c36a53a2a0d71d65a08af3749dd4ee83207f08): [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L250)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L62)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L196)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L34)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L41)
- [`ForceSelectOnRightClick`](../../symbols/95.md#sym-95add543d30c51ae2670480e71b51debaeec025e): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L165)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L244), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L266)
- [`GASSERT`](../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L313), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L315)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L164)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L289)
- [`GetFormatName`](../../symbols/ae.md#sym-ae0cb7d6a6fb6fa63dba6375ebc23530c3c35865): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L76), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L296), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L316)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L73)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L73)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L107), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L126), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L137), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L146), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L182), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L207), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L287), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L314)
- [`GetKeyState`](../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L113), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L121), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L132), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L143)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L247), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L269)
- [`GetSelectItem`](../../symbols/d3.md#sym-d321e9a5a1239c25bdbd93b1debe999210f22303): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L214), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L225), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L241), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L245), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L246), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L247), [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L263), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L267), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L268), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L269)
- [`GetSelectMenu`](../../symbols/d2.md#sym-d248939a5cede6303d92cc153bcaedd662b5d32f): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L166)
- [`GetSelectedItem`](../../symbols/55.md#sym-558efb082ae5b942b8e70aa7bdd4f64f32cb5cf1): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L104), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L125), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L136), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L145), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L202), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L312)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L193)
- [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L174)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L11)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L65), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L79), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L83), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L300), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L303)
- [`LoadMapsListFile`](../../symbols/c2.md#sym-c2721a78dfce38398d90e9dd4466de383448e99b): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L51)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L192)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L249), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L271)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L40)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L47)
- [`PasteItemNew`](../../symbols/40.md#sym-40adba2e4055f7a7929f76194561320044286a8b): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L259)
- [`PasteItemValue`](../../symbols/db.md#sym-dbbd1458386369554f80c1d836755d078dd9250f): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L272)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L153)
- [`RunSelectMenu`](../../symbols/10.md#sym-10fc5b3607e8bf96b19a92c1287a43c6d191231b): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L117), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L128), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L139), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L148), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L166)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L27), [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L28)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L171)
- [`SelectItem`](../../symbols/99.md#sym-99a3d1ad15204c7a48cb457f90820d07d014c617): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L179), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L286)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L290)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L80), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L84), [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L301), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L304)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L316)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L63), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L91)
- [`SetSelectItem`](../../symbols/75.md#sym-75eb1af36fba4a002b61f77e6d1d689595b90fc3): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L127), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L138), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L147), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L176), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L182), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L285), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L287)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L195)
- [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L53)
- [`VERIFY`](../../symbols/af.md#sym-af5d1b291aa8b710775487860c09c6ea29ddfcca): [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L192)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L32) `void CPageTree::DoDataExchange(CDataExchange* pDX)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L82) `}else{`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L96) `BOOL CPageTree::PreTranslateMessage(MSG* pMsg)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L156) `void CPageTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L293) `BOOL CPageTree::UpdateItem ( SITEM* pItem, HTREEITEM hMainItem )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageTree.cpp#L302) `}else{`
