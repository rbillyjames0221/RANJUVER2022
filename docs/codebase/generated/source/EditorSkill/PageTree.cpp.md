# RanSource/EditorSkill/PageTree.cpp

Source: [RanSource/EditorSkill/PageTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp)

- Encoding: `utf-8-sig`; lines: 307
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/EditorSkill/EditorSkill.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L5) `EditorSkill.h` — relative-exact: [RanSource/EditorSkill/EditorSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/EditorSkill.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L6) `PageTree.h` — relative-exact: [RanSource/EditorSkill/PageTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkill/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L10) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)

## Function list
- [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L15-L25) `CPageTree::CPageTree(LOGFONT logfont) : CPropertyPage(CPageTree::IDD), m_pFont ( NULL )` → [`CPageTree`](../../symbols/b8.md#sym-b830c403ccae3872d03d1f78c112aa5e441b2f50)
- [L27–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L27-L31) `CPageTree::~CPageTree()` → [`~CPageTree`](../../symbols/1b.md#sym-1bb02ef9a5a96df87dc7e499bc449c027c26395b)
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L33-L37) `void CPageTree::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L46–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L46-L55) `BOOL CPageTree::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L57–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L57-L83) `BOOL CPageTree::UpdateTree ()` → [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d)
- [L85–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L85-L143) `BOOL CPageTree::PreTranslateMessage(MSG* pMsg)` → [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746)
- [L145–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L145-L160) `void CPageTree::ForceSelectOnRightClick ( POINT pt )` → [`ForceSelectOnRightClick`](../../symbols/95.md#sym-95add543d30c51ae2670480e71b51debaeec025e)
- [L162–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L162-L171) `void CPageTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMRClickTree`](../../symbols/13.md#sym-1338f1a23356f9ae02e45aaf467bbc176928a1d5)
- [L173–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L173-L184) `int CPageTree::GetSelectMenu ( POINT pt )` → [`GetSelectMenu`](../../symbols/d2.md#sym-d248939a5cede6303d92cc153bcaedd662b5d32f)
- [L186–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L186-L265) `void CPageTree::RunSelectMenu ( int nSelect )` → [`RunSelectMenu`](../../symbols/10.md#sym-10fc5b3607e8bf96b19a92c1287a43c6d191231b)
- [L267–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L267-L280) `void CPageTree::SelectTree( WORD wMID, WORD wSID )` → [`SelectTree`](../../symbols/e1.md#sym-e1052c8123b4ea83d4e1443d4c9c7a31748d1651)
- [L282–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L282-L298) `BOOL CPageTree::UpdateItem ( PGLSKILL pSkill, HTREEITEM hITEM )` → [`UpdateItem`](../../symbols/f7.md#sym-f7657caf39e925173e32c1693cc19774317eb575)
- [L300–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L300-L307) `void CPageTree::UpdateName ()` → [`UpdateName`](../../symbols/53.md#sym-539e7b26b20e4394d26a5c2f93a931dbc6ec96a4)

### CPageTree::CPageTree — [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L15-L25)

`CPageTree::CPageTree(LOGFONT logfont) : CPropertyPage(CPageTree::IDD), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L19) **assignment_expression** `m_bDlgInit = FALSE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L20) **assignment_expression** `m_pFont = new CFont()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L20) **new_expression** `new CFont()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L21) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L23) **assignment_expression** `m_pDummySkill = new GLSKILL`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L23) **new_expression** `new GLSKILL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L24) **assignment_expression** `m_bDummyHasSkill = FALSE`

### CPageTree::~CPageTree — [L27–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L27-L31)

`CPageTree::~CPageTree()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L29) **call_expression** `SAFE_DELETE ( m_pDummySkill )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L30) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageTree::DoDataExchange — [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L33-L37)

`void CPageTree::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L35) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L36) **call_expression** `DDX_Control(pDX, IDC_TREE, m_ctrlTree)`

### CPageTree::OnInitDialog — [L46–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L46-L55)

`BOOL CPageTree::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L48) **call_expression** `CPropertyPage::OnInitDialog()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L49) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L50) **assignment_expression** `m_bDlgInit = TRUE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L52) **call_expression** `UpdateTree ()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L54) **return_statement** `return TRUE;`

### CPageTree::UpdateTree — [L57–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L57-L83)

`BOOL CPageTree::UpdateTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L59) **if_statement** `if ( !m_bDlgInit )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L59) **return_statement** `return FALSE;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L59) **unary_expression** `!m_bDlgInit`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L61) **call_expression** `m_ctrlTree.DeleteAllItems()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L62) **call_expression** `m_ctrlTree.SetRedraw( FALSE )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L64) **binary_expression** `MID < EMSKILLCLASS_NSIZE`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L64) **for_statement** `for ( int MID = 0; MID < EMSKILLCLASS_NSIZE; MID++ )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L64) **init_declarator** `MID = 0`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L64) **update_expression** `MID++`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L66) **call_expression** `COMMENT::SKILLCLASS[MID].c_str()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L66) **call_expression** `m_ctrlTree.InsertItem ( COMMENT::SKILLCLASS[MID].c_str() )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L66) **init_declarator** `hMainItem = m_ctrlTree.InsertItem ( COMMENT::SKILLCLASS[MID].c_str() )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L68) **binary_expression** `SID < GLSkillMan::MAX_CLASSSKILL`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L68) **for_statement** `for ( int SID = 0; SID < GLSkillMan::MAX_CLASSSKILL; SID++ )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L68) **init_declarator** `SID = 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L68) **update_expression** `SID++`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L70) **call_expression** `GLSkillMan::GetInstance()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L70) **call_expression** `GLSkillMan::GetInstance().GetData( MID, SID )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L70) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( MID, SID )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L71) **if_statement** `if ( pSKILL )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L73) **call_expression** `GetFormatName ( pSKILL )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L73) **call_expression** `m_ctrlTree.InsertItem ( GetFormatName ( pSKILL ), hMainItem )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L73) **init_declarator** `hSubItem = m_ctrlTree.InsertItem ( GetFormatName ( pSKILL ), hMainItem )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L74) **call_expression** `m_ctrlTree.SetItemData ( hSubItem, (DWORD_PTR)pSKILL )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L74) **cast_expression** `(DWORD_PTR)pSKILL`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L75) **assignment_expression** `m_TreeList[MID][SID] = hSubItem`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L80) **call_expression** `m_ctrlTree.SetRedraw( TRUE )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L82) **return_statement** `return TRUE;`

### CPageTree::PreTranslateMessage — [L85–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L85-L143)

`BOOL CPageTree::PreTranslateMessage(MSG* pMsg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L87) **switch_statement** `switch ( pMsg->message )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L89) **case_statement** `case WM_KEYDOWN`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L91) **binary_expression** `pMsg->wParam == VK_RETURN`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L91) **if_statement** `if ( pMsg->wParam == VK_RETURN )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L93) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L93) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L94) **if_statement** `if ( !hItem )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L94) **return_statement** `return TRUE;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L94) **unary_expression** `!hItem`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L96) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L96) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L96) **init_declarator** `pSKILL = (PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L97) **if_statement** `if ( !pSKILL )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L97) **return_statement** `return TRUE;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L97) **unary_expression** `!pSKILL`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L99) **call_expression** `m_pSheetTab->ActivePageEdit1 ( PAGE_TREE, pSKILL )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L102) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L102) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L102) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L104) **binary_expression** `pMsg->wParam == "<string>"`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L104) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L106) **call_expression** `RunSelectMenu ( ID_TOOL_COPY )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L110) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L110) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L110) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L112) **binary_expression** `pMsg->wParam == "<string>"`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L112) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L114) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L114) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L115) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L115) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L115) **init_declarator** `pSKILL = (PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L116) **call_expression** `SetSelectSkill ( pSKILL )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L117) **call_expression** `RunSelectMenu ( ID_TOOL_PASTE_NEW )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L121) **binary_expression** `::GetKeyState ( VK_CONTROL ) < 0`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L121) **call_expression** `::GetKeyState ( VK_CONTROL )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L121) **if_statement** `if ( ::GetKeyState ( VK_CONTROL ) < 0 )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L123) **binary_expression** `pMsg->wParam == "<string>"`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L123) **if_statement** `if ( pMsg->wParam == "<string>" )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L125) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L125) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L126) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L126) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L126) **init_declarator** `pSKILL = (PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L127) **call_expression** `SetSelectSkill ( pSKILL )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L128) **call_expression** `RunSelectMenu ( ID_TOOL_PASTE_VAL )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L132) **binary_expression** `::GetKeyState ( VK_DELETE ) < 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L132) **call_expression** `::GetKeyState ( VK_DELETE )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L132) **if_statement** `if ( ::GetKeyState ( VK_DELETE ) < 0 )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L134) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L134) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L135) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L135) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L135) **init_declarator** `pSKILL = (PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L136) **call_expression** `SetSelectSkill ( pSKILL )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L137) **call_expression** `RunSelectMenu ( ID_TOOL_DELETE )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L140) **break_statement** `break;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L142) **call_expression** `CPropertyPage::PreTranslateMessage(pMsg)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L142) **return_statement** `return CPropertyPage::PreTranslateMessage(pMsg);`

### CPageTree::ForceSelectOnRightClick — [L145–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L145-L160)

`void CPageTree::ForceSelectOnRightClick ( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L147) **call_expression** `m_ctrlTree.ScreenToClient( &pt )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L148) **init_declarator** `uFlag = 0`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L149) **call_expression** `CPoint(pt)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L149) **call_expression** `m_ctrlTree.HitTest ( CPoint(pt), &uFlag )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L149) **init_declarator** `hItem = m_ctrlTree.HitTest ( CPoint(pt), &uFlag )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L151) **call_expression** `SetSelectSkill( NULL )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L152) **if_statement** `if ( hItem )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L154) **call_expression** `m_ctrlTree.SelectItem ( hItem )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L155) **binary_expression** `uFlag & TVHT_ONITEMLABEL`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L155) **if_statement** `if ( uFlag & TVHT_ONITEMLABEL )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L157) **call_expression** `SetSelectSkill ( (PGLSKILL)m_ctrlTree.GetItemData ( hItem ) )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L157) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L157) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`

### CPageTree::OnNMRClickTree — [L162–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L162-L171)

`void CPageTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L165) **assignment_expression** `*pResult = 0`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L168) **call_expression** `GetCursorPos ( &OriginPoint )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L169) **call_expression** `ForceSelectOnRightClick ( OriginPoint )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L170) **call_expression** `GetSelectMenu ( OriginPoint )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L170) **call_expression** `RunSelectMenu ( GetSelectMenu ( OriginPoint ) )`

### CPageTree::GetSelectMenu — [L173–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L173-L184)

`int CPageTree::GetSelectMenu ( POINT pt )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L175) **init_declarator** `pMenuID = 0`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L177) **init_declarator** `SelectionMade = -1`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L178) **call_expression** `Menu.LoadMenu ( IDR_MENU_EDIT )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L178) **call_expression** `VERIFY ( Menu.LoadMenu ( IDR_MENU_EDIT ) )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L179) **call_expression** `Menu.GetSubMenu ( pMenuID )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L179) **init_declarator** `* pPopup = Menu.GetSubMenu ( pMenuID )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L180) **binary_expression** `pPopup != NULL`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L180) **call_expression** `ASSERT ( pPopup != NULL )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L181) **assignment_expression** `SelectionMade = pPopup->TrackPopupMenu ( TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD, pt.x, pt.y, this )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L181) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L181) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L181) **binary_expression** `TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L181) **call_expression** `pPopup->TrackPopupMenu ( TPM_LEFTALIGN \| TPM_LEFTBUTTON \| TPM_NONOTIFY \| TPM_RETURNCMD, pt.x, pt.y, this )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L182) **call_expression** `pPopup->DestroyMenu ()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L183) **return_statement** `return SelectionMade;`

### CPageTree::RunSelectMenu — [L186–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L186-L265)

`void CPageTree::RunSelectMenu ( int nSelect )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L188) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L188) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L190) **init_declarator** `pSKILL = NULL`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L191) **if_statement** `if ( hItem )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L193) **assignment_expression** `pSKILL = (PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L193) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L193) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L196) **switch_statement** `switch ( nSelect )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L198) **case_statement** `case ID_TOOL_EDIT1`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L200) **call_expression** `GetSelectSkill ()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L200) **if_statement** `if ( GetSelectSkill () )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L202) **if_statement** `if ( m_pSheetTab )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L204) **call_expression** `m_pSheetTab->ActivePageEdit1( PAGE_TREE, pSKILL )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L207) **break_statement** `break;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L209) **case_statement** `case ID_TOOL_EDIT2`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L211) **call_expression** `GetSelectSkill ()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L211) **if_statement** `if ( GetSelectSkill () )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L213) **if_statement** `if ( m_pSheetTab )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L215) **call_expression** `m_pSheetTab->ActivePageEdit2( PAGE_TREE, pSKILL )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L218) **break_statement** `break;`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L220) **case_statement** `case ID_TOOL_ADD`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L222) **call_expression** `AddSkill ()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L224) **break_statement** `break;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L226) **case_statement** `case ID_TOOL_DELETE`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L228) **call_expression** `GetSelectSkill ()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L228) **if_statement** `if ( GetSelectSkill () )`
- [L231–234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L231-L234) **call_expression** `strTemp.Format ( "<string>" ,GetSelectSkill()->m_sBASIC.sNATIVEID.wMainID ,GetSelectSkill()->m_sBASIC.sNATIVEID.wSubID ,GetSelectSkill()->GetName() )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L232) **call_expression** `GetSelectSkill()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L233) **call_expression** `GetSelectSkill()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L234) **call_expression** `GetSelectSkill()`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L234) **call_expression** `GetSelectSkill()->GetName()`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L236) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L236) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L236) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L237) **call_expression** `DelSkill()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L239) **break_statement** `break;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L241) **case_statement** `case ID_TOOL_COPY`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L243) **call_expression** `CopySkill()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L244) **break_statement** `break;`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L245) **case_statement** `case ID_TOOL_PASTE_NEW`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L247) **call_expression** `PasteSkillNew()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L248) **break_statement** `break;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L250) **case_statement** `case ID_TOOL_PASTE_VAL`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L252) **call_expression** `GetSelectSkill()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L252) **if_statement** `if ( GetSelectSkill() )`
- [L255–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L255-L258) **call_expression** `strTemp.Format ( "<string>" ,GetSelectSkill()->m_sBASIC.sNATIVEID.wMainID ,GetSelectSkill()->m_sBASIC.sNATIVEID.wSubID ,GetSelectSkill()->GetName() )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L256) **call_expression** `GetSelectSkill()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L257) **call_expression** `GetSelectSkill()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L258) **call_expression** `GetSelectSkill()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L258) **call_expression** `GetSelectSkill()->GetName()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L260) **binary_expression** `MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L260) **call_expression** `MessageBox ( strTemp, "<string>", MB_YESNO )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L260) **if_statement** `if ( MessageBox ( strTemp, "<string>", MB_YESNO ) == IDYES )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L261) **call_expression** `PasteSkillValue()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L263) **break_statement** `break;`

### CPageTree::SelectTree — [L267–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L267-L280)

`void CPageTree::SelectTree( WORD wMID, WORD wSID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L269) **binary_expression** `wMID >= EMSKILLCLASS_NSIZE`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L269) **if_statement** `if ( wMID >= EMSKILLCLASS_NSIZE )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L269) **return_statement** `return;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L270) **binary_expression** `wSID >= GLSkillMan::MAX_CLASSSKILL`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L270) **if_statement** `if ( wSID >= GLSkillMan::MAX_CLASSSKILL )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L270) **return_statement** `return;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L272) **init_declarator** `hItem = m_TreeList[wMID][wSID]`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L274) **call_expression** `SetSelectSkill ( NULL )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L275) **call_expression** `m_ctrlTree.SelectItem ( hItem )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L276) **call_expression** `SetSelectSkill ( (PGLSKILL)m_ctrlTree.GetItemData ( hItem ) )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L276) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L276) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L278) **call_expression** `GetDlgItem(IDC_TREE)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L278) **init_declarator** `*pWnd = GetDlgItem(IDC_TREE)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L279) **call_expression** `pWnd->SetFocus()`

### CPageTree::UpdateItem — [L282–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L282-L298)

`BOOL CPageTree::UpdateItem ( PGLSKILL pSkill, HTREEITEM hITEM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L284) **if_statement** `if ( !pSkill )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L284) **return_statement** `return FALSE;`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L284) **unary_expression** `!pSkill`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L285) **if_statement** `if ( !hITEM )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L285) **return_statement** `return FALSE;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L285) **unary_expression** `!hITEM`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L288) **assignment_expression** `strItem = GetFormatName ( pSkill )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L288) **call_expression** `GetFormatName ( pSkill )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L290) **init_declarator** `hINSERT = hITEM`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L291) **call_expression** `m_ctrlTree.GetParentItem ( hITEM )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L291) **init_declarator** `hParentItem = m_ctrlTree.GetParentItem ( hITEM )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L292) **assignment_expression** `hINSERT = hParentItem`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L292) **if_statement** `if ( hParentItem )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L294) **call_expression** `m_ctrlTree.InsertItem ( strItem, hINSERT )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L294) **init_declarator** `hSubItem = m_ctrlTree.InsertItem ( strItem, hINSERT )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L295) **call_expression** `m_ctrlTree.SetItemData ( hSubItem, (DWORD_PTR)pSkill )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L295) **cast_expression** `(DWORD_PTR)pSkill`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L297) **return_statement** `return TRUE;`

### CPageTree::UpdateName — [L300–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L300-L307)

`void CPageTree::UpdateName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L302) **call_expression** `m_ctrlTree.GetSelectedItem ()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L302) **init_declarator** `hItem = m_ctrlTree.GetSelectedItem ()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L303) **call_expression** `GASSERT ( hItem )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L304) **call_expression** `m_ctrlTree.GetItemData ( hItem )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L304) **cast_expression** `(PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L304) **init_declarator** `pSKILL = (PGLSKILL)m_ctrlTree.GetItemData ( hItem )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L305) **call_expression** `GASSERT ( pSKILL )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L306) **call_expression** `GetFormatName ( pSKILL )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L306) **call_expression** `m_ctrlTree.SetItemText ( hItem, GetFormatName ( pSKILL ) )`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageTree, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CPageTree, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L41) **call_expression** `ON_NOTIFY(NM_RCLICK, IDC_TREE, OnNMRClickTree)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L42) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L180)
- [`ActivePageEdit1`](../../symbols/c0.md#sym-c03f0b242fdc594f79d309da2e1521641d0adf30): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L99), [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L204)
- [`ActivePageEdit2`](../../symbols/cf.md#sym-cfdf3ed63b73faaf44465db90b0029316554ba8d): [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L215)
- [`AddSkill`](../../symbols/58.md#sym-580c8e9108f4800418bfd5a4f8729dd95a8747de): [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L222)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L40)
- [`CPoint`](../../symbols/17.md#sym-17ed3c080468711fa2d813c6c7d65103fd166a39): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L149)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L49)
- [`CopySkill`](../../symbols/78.md#sym-78c08e7e7f66412b6653d92ede07a457380631a4): [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L243)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L21)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L36)
- [`DelSkill`](../../symbols/1d.md#sym-1de073c775031f2afa433f2606ab667db5cca34b): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L237)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L61)
- [`DestroyMenu`](../../symbols/8e.md#sym-8e976363385b3a4db34880284184881ed32ce427): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L182)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L35)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L42)
- [`ForceSelectOnRightClick`](../../symbols/95.md#sym-95add543d30c51ae2670480e71b51debaeec025e): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L169)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L231), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L255)
- [`GASSERT`](../../symbols/06.md#sym-0642b4e5daeff79526ee4682fa4ff41b561b1d56): [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L303), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L305)
- [`GetCursorPos`](../../symbols/81.md#sym-81f3f8a2657253af724c79eb18f319bc3148237d): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L168)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L70)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L278)
- [`GetFormatName`](../../symbols/ae.md#sym-ae0cb7d6a6fb6fa63dba6375ebc23530c3c35865): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L73), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L288), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L306)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L70)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L96), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L115), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L126), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L135), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L157), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L193), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L276), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L304)
- [`GetKeyState`](../../symbols/af.md#sym-afb4640b4553159c47717d099e0a97901f2a985c): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L102), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L110), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L121), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L132)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L234), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L258)
- [`GetParentItem`](../../symbols/85.md#sym-85abae784b48119ffdba9d1d7c1aa49407c104da): [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L291)
- [`GetSelectMenu`](../../symbols/d2.md#sym-d248939a5cede6303d92cc153bcaedd662b5d32f): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L170)
- [`GetSelectSkill`](../../symbols/c4.md#sym-c4f4a3ddfb79b452c565fc71b7833d2524ff7a1c): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L200), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L211), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L228), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L232), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L233), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L234), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L252), [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L256), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L257), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L258)
- [`GetSelectedItem`](../../symbols/55.md#sym-558efb082ae5b942b8e70aa7bdd4f64f32cb5cf1): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L93), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L114), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L125), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L134), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L188), [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L302)
- [`GetSubMenu`](../../symbols/ee.md#sym-ee6dfa396917824d3b13995cabdd1b897d205cb5): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L179)
- [`HitTest`](../../symbols/05.md#sym-05b3b8af3c7b0dc8e5023ef55fd8d6d7e1ea2ea8): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L149)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L13)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L66), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L73), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L294)
- [`LoadMenu`](../../symbols/50.md#sym-50f5c7feb52a0eb3477fc2b6f5ec7e10601599d5): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L178)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L236), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L260)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L41)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L48)
- [`PasteSkillNew`](../../symbols/fd.md#sym-fdd274695362ade4d6da0930d5ef66268a732cfc): [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L247)
- [`PasteSkillValue`](../../symbols/a8.md#sym-a8728ac3935c11d5ec171d21e2a7764c6d401f0d): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L261)
- [`PreTranslateMessage`](../../symbols/11.md#sym-11b14d96478cf8c98e881fc35a16b544f7f30746): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L142)
- [`RunSelectMenu`](../../symbols/10.md#sym-10fc5b3607e8bf96b19a92c1287a43c6d191231b): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L106), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L117), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L128), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L137), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L170)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L29), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L30)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L147)
- [`SelectItem`](../../symbols/99.md#sym-99a3d1ad15204c7a48cb457f90820d07d014c617): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L154), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L275)
- [`SetFocus`](../../symbols/25.md#sym-257131b2e80b223452e051eff924288f63c742e1): [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L279)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L74), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L295)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L306)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L62), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L80)
- [`SetSelectSkill`](../../symbols/75.md#sym-75ceb1293feda801182608cc39146b92a72f2ade): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L116), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L127), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L136), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L151), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L157), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L274), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L276)
- [`TrackPopupMenu`](../../symbols/29.md#sym-29e766ca1810b6dfee38b605064d9a26ac601a3d): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L181)
- [`UpdateTree`](../../symbols/e1.md#sym-e10b71f2efba2ca8d3455a67449a27f886d1195d): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L52)
- [`VERIFY`](../../symbols/af.md#sym-af5d1b291aa8b710775487860c09c6ea29ddfcca): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L178)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L66)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L33) `void CPageTree::DoDataExchange(CDataExchange* pDX)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L85) `BOOL CPageTree::PreTranslateMessage(MSG* pMsg)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/PageTree.cpp#L162) `void CPageTree::OnNMRClickTree(NMHDR *pNMHDR, LRESULT *pResult)`
