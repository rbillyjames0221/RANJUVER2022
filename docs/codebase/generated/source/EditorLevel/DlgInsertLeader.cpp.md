# RanSource/EditorLevel/DlgInsertLeader.cpp

Source: [RanSource/EditorLevel/DlgInsertLeader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp)

- Encoding: `utf-8-sig`; lines: 124
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L6) `DlgInsertLeader.h` — relative-exact: [RanSource/EditorLevel/DlgInsertLeader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L7) `.\dlginsertleader.h` — relative-casefold: [RanSource/EditorLevel/DlgInsertLeader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L14–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L14-L21) `CDlgInsertLeader::CDlgInsertLeader(CWnd* pParent /*=NULL*/, GLLandMan* pLand /*= NULL*/, GLMobSchedule* pSCHED /*= NULL*/) : CDialog(CDlgInsertLeader::IDD, pParent) , m_pGLLand(NULL) , m_pSched(NULL)` → [`CDlgInsertLeader`](../../symbols/31.md#sym-31a20dd2b337069b691b66881a99a9422f28ee9c)
- [L23–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L23-L25) `CDlgInsertLeader::~CDlgInsertLeader()` → [`~CDlgInsertLeader`](../../symbols/06.md#sym-067ff11b5c3be4610aba1cf189724f660e0ae2ff)
- [L27–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L27-L31) `void CDlgInsertLeader::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L41–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L41-L54) `BOOL CDlgInsertLeader::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L56–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L56-L83) `void CDlgInsertLeader::ShowData()` → [`ShowData`](../../symbols/b7.md#sym-b71a65070b4077c32b191ebaddbe152ce438a4be)
- [L85–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L85-L90) `void CDlgInsertLeader::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L92–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L92-L96) `void CDlgInsertLeader::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)
- [L98–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L98-L124) `BOOL CDlgInsertLeader::InsertLeader()` → [`InsertLeader`](../../symbols/76.md#sym-763c22510657189edb014aee9c588883994989f9)

### CDlgInsertLeader::CDlgInsertLeader — [L14–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L14-L21)

`CDlgInsertLeader::CDlgInsertLeader(CWnd* pParent /*=NULL*/, GLLandMan* pLand /*= NULL*/, GLMobSchedule* pSCHED /*= NULL*/) : CDialog(CDlgInsertLeader::IDD, pParent) , m_pGLLand(NULL) , m_pSched(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L19) **assignment_expression** `m_pGLLand = pLand`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L20) **assignment_expression** `m_pSched = pSCHED`

### CDlgInsertLeader::~CDlgInsertLeader — [L23–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L23-L25)

`CDlgInsertLeader::~CDlgInsertLeader()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgInsertLeader::DoDataExchange — [L27–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L27-L31)

`void CDlgInsertLeader::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L29) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L30) **call_expression** `DDX_Control(pDX, IDC_LIST, m_List)`

### CDlgInsertLeader::OnInitDialog — [L41–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L41-L54)

`BOOL CDlgInsertLeader::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L43) **call_expression** `CDialog::OnInitDialog()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L46) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L46) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L46) **call_expression** `m_List.GetExtendedStyle()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L46) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L47) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L48) **binary_expression** `( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L48) **binary_expression** `40* ( rectCtrl.right - rectCtrl.left )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L48) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L48) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L49) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L49) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L49) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L49) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L51) **call_expression** `ShowData()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L53) **return_statement** `return TRUE;`

### CDlgInsertLeader::ShowData — [L56–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L56-L83)

`void CDlgInsertLeader::ShowData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L58) **call_expression** `m_List.DeleteAllItems()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L60) **if_statement** `if ( !m_pGLLand )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L60) **return_statement** `return;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L60) **unary_expression** `!m_pGLLand`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L62) **call_expression** `m_pGLLand->GetMobSchMan()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L62) **call_expression** `m_pGLLand->GetMobSchMan()->GetMobSchList()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L62) **init_declarator** `* GLMobSchList = m_pGLLand->GetMobSchMan()->GetMobSchList()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L63) **init_declarator** `* pCur = GLMobSchList->m_pHead`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L65) **call_expression** `m_List.SetRedraw( FALSE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L67) **init_declarator** `i = 0`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L68) **while_statement** `while ( pCur )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L70) **if_statement** `if ( pCur->Data->m_bLeaderMonster )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L72) **call_expression** `m_List.InsertItem( i, pCur->Data->m_szName )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L73) **call_expression** `m_List.SetItemText( i, 1, pCur->Data->m_strGroupName.c_str() )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L73) **call_expression** `pCur->Data->m_strGroupName.c_str()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L74) **call_expression** `m_List.SetItemData( i, (DWORD_PTR)pCur->Data )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L74) **cast_expression** `(DWORD_PTR)pCur->Data`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L76) **update_expression** `i++`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L79) **assignment_expression** `pCur = pCur->pNext`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L82) **call_expression** `m_List.SetRedraw( TRUE )`

### CDlgInsertLeader::OnBnClickedOk — [L85–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L85-L90)

`void CDlgInsertLeader::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L87) **call_expression** `InsertLeader()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L87) **if_statement** `if ( !InsertLeader() )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L87) **return_statement** `return;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L87) **unary_expression** `!InsertLeader()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L89) **call_expression** `OnOK()`

### CDlgInsertLeader::OnBnClickedCancel — [L92–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L92-L96)

`void CDlgInsertLeader::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L95) **call_expression** `OnCancel()`

### CDlgInsertLeader::InsertLeader — [L98–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L98-L124)

`BOOL CDlgInsertLeader::InsertLeader()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L100) **if_statement** `if ( !m_pSched )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L100) **return_statement** `return FALSE;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L100) **unary_expression** `!m_pSched`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L101) **if_statement** `if ( !m_pGLLand )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L101) **return_statement** `return FALSE;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L101) **unary_expression** `!m_pGLLand`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L103) **call_expression** `GetWin_Text( this, IDC_EDIT_LEADER_INSERT )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L103) **init_declarator** `strName = GetWin_Text( this, IDC_EDIT_LEADER_INSERT )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L104) **call_expression** `strName.empty()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L104) **if_statement** `if ( strName.empty() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L104) **return_statement** `return FALSE;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L106) **call_expression** `m_pGLLand->GET_GROUPLEADER( strName.c_str() )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L106) **call_expression** `strName.c_str()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L106) **init_declarator** `pcrow_check = m_pGLLand->GET_GROUPLEADER( strName.c_str() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L107) **if_statement** `if ( pcrow_check )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L109) **call_expression** `CDebugSet::MsgBox( "<string>", pcrow_check->GetMobSchedule()->m_szName, strName.c_str() )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L109) **call_expression** `pcrow_check->GetMobSchedule()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L109) **call_expression** `strName.c_str()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L110) **return_statement** `return FALSE;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L113) **assignment_expression** `m_pSched->m_bLeaderMonster = TRUE`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L114) **assignment_expression** `m_pSched->m_strGroupName = strName.c_str()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L114) **call_expression** `strName.c_str()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L116) **call_expression** `m_pGLLand->ADD_GROUPMEMBER( strName.c_str(), m_pSched->m_dwGlobID )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L116) **call_expression** `strName.c_str()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L117) **call_expression** `m_pGLLand->ADD_GROUPLEADER( strName.c_str(), m_pSched->m_dwGlobID )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L117) **call_expression** `strName.c_str()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L119) **call_expression** `m_pGLLand->DropOutCrow( m_pSched->m_dwGlobID )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L121) **call_expression** `ShowData()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L123) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CDlgInsertLeader, CDialog)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L34) **call_expression** `BEGIN_MESSAGE_MAP(CDlgInsertLeader, CDialog)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L35) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L36) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L37) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ADD_GROUPLEADER`](../../symbols/f3.md#sym-f3c536b06d7d9bd1d70a98cf64004c156a144553): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L117)
- [`ADD_GROUPMEMBER`](../../symbols/14.md#sym-143a063ad029bb8c424a605186b375ec72d5e6be): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L116)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L34)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L30)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L58)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L29)
- [`DropOutCrow`](../../symbols/b4.md#sym-b48daedc1cc45a85589c2e78d6e7ce69eb3e504c): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L119)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L37)
- [`GET_GROUPLEADER`](../../symbols/60.md#sym-60de6cd7730265b294f78564e3b42ccb6813f9ca): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L106)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L47)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L46)
- [`GetMobSchList`](../../symbols/eb.md#sym-ebbaf911b3cd01dc194c11aa0618a126bd863d93): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L62)
- [`GetMobSchMan`](../../symbols/1a.md#sym-1aaa448b9f959739c5ef4bf10b57799e7670523d): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L62)
- [`GetMobSchedule`](../../symbols/90.md#sym-90243783812a02b4ab880a710f8399c971cb70bc): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L109)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L103)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L13)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L49)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L72)
- [`InsertLeader`](../../symbols/76.md#sym-763c22510657189edb014aee9c588883994989f9): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L87)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L109)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L35), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L36)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L95)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L43)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L89)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L46)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L74)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L73)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L65), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L82)
- [`ShowData`](../../symbols/b7.md#sym-b71a65070b4077c32b191ebaddbe152ce438a4be): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L51), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L121)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L73), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L106), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L109), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L114), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L117)
- [`empty`](../../symbols/ad.md#sym-ad87109bfff0765f4dd8cf4943b04d16a4070fea): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L104)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L14) `CDlgInsertLeader::CDlgInsertLeader(CWnd* pParent , GLLandMan* pLand , GLMobSchedule* pSCHED )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgInsertLeader.cpp#L27) `void CDlgInsertLeader::DoDataExchange(CDataExchange* pDX)`
