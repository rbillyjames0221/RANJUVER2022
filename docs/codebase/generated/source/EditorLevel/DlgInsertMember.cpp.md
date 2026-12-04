# RanSource/EditorLevel/DlgInsertMember.cpp

Source: [RanSource/EditorLevel/DlgInsertMember.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp)

- Encoding: `utf-8-sig`; lines: 118
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L6) `DlgInsertMember.h` — relative-exact: [RanSource/EditorLevel/DlgInsertMember.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L7) `.\dlginsertmember.h` — relative-casefold: [RanSource/EditorLevel/DlgInsertMember.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.h)

## Function list
- [L13–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L13-L20) `CDlgInsertMember::CDlgInsertMember(CWnd* pParent /*=NULL*/, GLLandMan* pLand /*= NULL*/, GLMobSchedule* pSCHED /*= NULL*/) : CDialog(CDlgInsertMember::IDD, pParent) , m_pGLLand(NULL) , m_pSched(NULL)` → [`CDlgInsertMember`](../../symbols/98.md#sym-98684d867878bd2530640d0f09a78e145b172e21)
- [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L22-L24) `CDlgInsertMember::~CDlgInsertMember()` → [`~CDlgInsertMember`](../../symbols/43.md#sym-43de37cf5b00755c2835ad8f91a450d3c7cc44a8)
- [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L26-L30) `void CDlgInsertMember::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L40–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L40-L52) `BOOL CDlgInsertMember::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L54–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L54-L80) `void CDlgInsertMember::ShowData()` → [`ShowData`](../../symbols/b7.md#sym-b71a65070b4077c32b191ebaddbe152ce438a4be)
- [L82–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L82-L112) `void CDlgInsertMember::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L114-L118) `void CDlgInsertMember::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)

### CDlgInsertMember::CDlgInsertMember — [L13–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L13-L20)

`CDlgInsertMember::CDlgInsertMember(CWnd* pParent /*=NULL*/, GLLandMan* pLand /*= NULL*/, GLMobSchedule* pSCHED /*= NULL*/) : CDialog(CDlgInsertMember::IDD, pParent) , m_pGLLand(NULL) , m_pSched(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L18) **assignment_expression** `m_pGLLand = pLand`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L19) **assignment_expression** `m_pSched = pSCHED`

### CDlgInsertMember::~CDlgInsertMember — [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L22-L24)

`CDlgInsertMember::~CDlgInsertMember()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgInsertMember::DoDataExchange — [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L26-L30)

`void CDlgInsertMember::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L28) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L29) **call_expression** `DDX_Control(pDX, IDC_LIST, m_List)`

### CDlgInsertMember::OnInitDialog — [L40–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L40-L52)

`BOOL CDlgInsertMember::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L42) **call_expression** `CDialog::OnInitDialog()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L45) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L45) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L45) **call_expression** `m_List.GetExtendedStyle()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L45) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L46) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L47) **binary_expression** `( 100* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L47) **binary_expression** `100* ( rectCtrl.right - rectCtrl.left )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L47) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L47) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 100* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L49) **call_expression** `ShowData()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L51) **return_statement** `return TRUE;`

### CDlgInsertMember::ShowData — [L54–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L54-L80)

`void CDlgInsertMember::ShowData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L56) **call_expression** `m_List.DeleteAllItems()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L58) **if_statement** `if ( !m_pGLLand )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L58) **return_statement** `return;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L58) **unary_expression** `!m_pGLLand`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L60) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L60) **call_expression** `m_pGLLand->GetMobSchMan()->GetMobSchList()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L60) **init_declarator** `* GLMobSchList = m_pGLLand->GetMobSchMan()->GetMobSchList()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L61) **init_declarator** `* pCur = GLMobSchList->m_pHead`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L63) **call_expression** `m_List.SetRedraw( FALSE )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L65) **init_declarator** `i = 0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L66) **while_statement** `while ( pCur )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L68) **if_statement** `if ( pCur->Data->m_bLeaderMonster )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L70) **call_expression** `m_List.InsertItem( i, pCur->Data->m_strGroupName.c_str() )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L70) **call_expression** `pCur->Data->m_strGroupName.c_str()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L71) **call_expression** `m_List.SetItemData( i, (DWORD_PTR)pCur->Data )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L71) **cast_expression** `(DWORD_PTR)pCur->Data`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L73) **update_expression** `i++`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L76) **assignment_expression** `pCur = pCur->pNext`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L79) **call_expression** `m_List.SetRedraw( TRUE )`

### CDlgInsertMember::OnBnClickedOk — [L82–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L82-L112)

`void CDlgInsertMember::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L84) **binary_expression** `m_pGLLand && m_pSched`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L84) **if_statement** `if ( m_pGLLand && m_pSched )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L86) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L86) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L86) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L87) **binary_expression** `nSelect != -1`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L87) **if_statement** `if( nSelect != -1 )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L89) **call_expression** `m_List.GetItemText( nSelect, 0 )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L89) **init_declarator** `strCrow = m_List.GetItemText( nSelect, 0 )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L91) **call_expression** `strCrow.size()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L91) **if_statement** `if ( strCrow.size() )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L93) **call_expression** `m_pSched->m_strGroupName.size()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L93) **if_statement** `if ( m_pSched->m_strGroupName.size() )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L95) **call_expression** `m_pGLLand->DEL_GROUPMEMBER( m_pSched->m_strGroupName.c_str(), m_pSched->m_dwGlobID )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L95) **call_expression** `m_pSched->m_strGroupName.c_str()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L96) **if_statement** `if( m_pSched->m_bLeaderMonster )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L98) **call_expression** `m_pGLLand->DEL_GROUPLEADER( m_pSched->m_strGroupName.c_str() )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L98) **call_expression** `m_pSched->m_strGroupName.c_str()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L102) **assignment_expression** `m_pSched->m_strGroupName = strCrow.c_str()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L102) **call_expression** `strCrow.c_str()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L103) **call_expression** `m_pGLLand->ADD_GROUPMEMBER( strCrow.c_str(), m_pSched->m_dwGlobID )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L103) **call_expression** `strCrow.c_str()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L105) **call_expression** `m_pGLLand->DropOutCrow( m_pSched->m_dwGlobID )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L111) **call_expression** `OnOK()`

### CDlgInsertMember::OnBnClickedCancel — [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L114-L118)

`void CDlgInsertMember::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L117) **call_expression** `OnCancel()`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L12) **call_expression** `IMPLEMENT_DYNAMIC(CDlgInsertMember, CDialog)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L33) **call_expression** `BEGIN_MESSAGE_MAP(CDlgInsertMember, CDialog)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L34) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L35) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L36) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ADD_GROUPMEMBER`](../../symbols/14.md#sym-143a063ad029bb8c424a605186b375ec72d5e6be): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L103)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L33)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L29)
- [`DEL_GROUPLEADER`](../../symbols/ae.md#sym-ae41605cebcc3c51ea9ff2e3318cadb5748813b2): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L98)
- [`DEL_GROUPMEMBER`](../../symbols/23.md#sym-23c610692156d9953a9b267aa9ea94ec87802afd): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L95)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L56)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L28)
- [`DropOutCrow`](../../symbols/b4.md#sym-b48daedc1cc45a85589c2e78d6e7ce69eb3e504c): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L105)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L36)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L46)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L45)
- [`GetItemText`](../../symbols/e5.md#sym-e5b29e75da17bdaf7a1357693e67a660f2dd093c): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L89)
- [`GetMobSchList`](../../symbols/eb.md#sym-ebbaf911b3cd01dc194c11aa0618a126bd863d93): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L60)
- [`GetMobSchMan`](../../symbols/1a.md#sym-1aaa448b9f959739c5ef4bf10b57799e7670523d): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L60)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L86)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L12)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L47)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L70)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L34), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L35)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L117)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L42)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L111)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L45)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L71)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L63), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L79)
- [`ShowData`](../../symbols/b7.md#sym-b71a65070b4077c32b191ebaddbe152ce438a4be): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L49)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L70), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L95), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L98), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L103)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L91), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L93)

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L13) `CDlgInsertMember::CDlgInsertMember(CWnd* pParent , GLLandMan* pLand , GLMobSchedule* pSCHED )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertMember.cpp#L26) `void CDlgInsertMember::DoDataExchange(CDataExchange* pDX)`
