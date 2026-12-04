# RanSource/EditorSkinChar/DlgAniSelect.cpp

Source: [RanSource/EditorSkinChar/DlgAniSelect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp)

- Encoding: `utf-8-sig`; lines: 84
- Parsed function definitions: 5; syntax errors: 0
- Project membership: [RanSource/EditorSkinChar/EditorSkinChar.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L5) `EditorSkinChar.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L6) `DlgAniSelect.h` — relative-exact: [RanSource/EditorSkinChar/DlgAniSelect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h)

## Function list
- [L13–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L13-L19) `CDlgAniSelect::CDlgAniSelect(CWnd* pParent /*=NULL*/, DxSkinChar* pSkin /*= NULL*/) : CDialog(CDlgAniSelect::IDD, pParent) , m_pSkin(NULL) , m_strAni("<string>")` → [`CDlgAniSelect`](../../symbols/46.md#sym-46de06ef6010907b71427689dfe8f81c537a1fc9)
- [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L21-L23) `CDlgAniSelect::~CDlgAniSelect()` → [`~CDlgAniSelect`](../../symbols/6f.md#sym-6f5e59396a74654f2b8769aad9db1a4a6a92f51a)
- [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L25-L29) `void CDlgAniSelect::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L38–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L38-L71) `BOOL CDlgAniSelect::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L73–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L73-L84) `void CDlgAniSelect::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)

### CDlgAniSelect::CDlgAniSelect — [L13–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L13-L19)

`CDlgAniSelect::CDlgAniSelect(CWnd* pParent /*=NULL*/, DxSkinChar* pSkin /*= NULL*/) : CDialog(CDlgAniSelect::IDD, pParent) , m_pSkin(NULL) , m_strAni("<string>")`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L18) **assignment_expression** `m_pSkin = pSkin`

### CDlgAniSelect::~CDlgAniSelect — [L21–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L21-L23)

`CDlgAniSelect::~CDlgAniSelect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgAniSelect::DoDataExchange — [L25–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L25-L29)

`void CDlgAniSelect::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L27) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L28) **call_expression** `DDX_Control(pDX, IDC_LIST_SELECT_ANIM, m_List_Anim )`

### CDlgAniSelect::OnInitDialog — [L38–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L38-L71)

`BOOL CDlgAniSelect::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L40) **call_expression** `CDialog::OnInitDialog()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L43) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L43) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L43) **call_expression** `m_List_Anim.GetExtendedStyle()`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L43) **call_expression** `m_List_Anim.SetExtendedStyle ( m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L44) **call_expression** `m_List_Anim.GetClientRect ( &rectCtrl )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L45) **binary_expression** `( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L45) **binary_expression** `15* ( rectCtrl.right - rectCtrl.left )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L45) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L45) **call_expression** `m_List_Anim.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L46) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L46) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L46) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L46) **call_expression** `m_List_Anim.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L47) **binary_expression** `( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L47) **binary_expression** `25* ( rectCtrl.right - rectCtrl.left )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L47) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L47) **call_expression** `m_List_Anim.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L49) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L51) **if_statement** `if ( m_pSkin )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L53) **call_expression** `m_List_Anim.SetRedraw( FALSE )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L55) **call_expression** `m_pSkin->GetAniList ()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L55) **init_declarator** `vecAnim = m_pSkin->GetAniList ()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56) **binary_expression** `i<(int)vecAnim.size()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56) **call_expression** `vecAnim.size()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56) **cast_expression** `(int)vecAnim.size()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56) **for_statement** `for ( int i= 0; i<(int)vecAnim.size(); ++ i )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56) **init_declarator** `i= 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56) **update_expression** `++ i`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L59) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L60) **call_expression** `m_List_Anim.InsertItem( i, szTempChar )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L61) **call_expression** `m_List_Anim.SetItemText( i, 1, vecAnim[i]->pAnimCont->m_szName )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L63) **call_expression** `sprintf( szTempChar, "<string>", vecAnim[i]->pAnimCont->m_MainType, vecAnim[i]->pAnimCont->m_SubType )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L64) **call_expression** `m_List_Anim.SetItemText( i, 2, szTempChar )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L67) **call_expression** `m_List_Anim.SetRedraw( TRUE )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L70) **return_statement** `return TRUE;`

### CDlgAniSelect::OnBnClickedOk — [L73–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L73-L84)

`void CDlgAniSelect::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L75) **if_statement** `if ( !m_pSkin )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L75) **return_statement** `return;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L75) **unary_expression** `!m_pSkin`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L77) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L77) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L77) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L78) **binary_expression** `nSelect == -1`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L78) **if_statement** `if( nSelect == -1 )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L78) **return_statement** `return;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L79) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L79) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L80) **call_expression** `m_pSkin->SELECTANI( str.c_str() )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L80) **call_expression** `str.c_str()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L83) **call_expression** `CDialog::OnOK()`

## Global, member initializer and inline expression evidence
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L11) **call_expression** `IMPLEMENT_DYNAMIC(CDlgAniSelect, CDialog)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L32) **call_expression** `BEGIN_MESSAGE_MAP(CDlgAniSelect, CDialog)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L33) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L34) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L32)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L28)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L49)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L27)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L34)
- [`GetAniList`](../../symbols/c0.md#sym-c03c56d41eb503c9ef4f869c2125b8abc03c7401): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L55)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L44)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L43)
- [`GetItemText`](../../symbols/e5.md#sym-e5b29e75da17bdaf7a1357693e67a660f2dd093c): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L79)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L77)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L11)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L47)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L60)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L33)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L40)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L83)
- [`SELECTANI`](../../symbols/a8.md#sym-a8613753e99ea9d34c920c8cbb75a1f1a935d1b7): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L80)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L43)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L61), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L64)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L53), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L67)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L80)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L56)
- [`sprintf`](../../symbols/28.md#sym-28e7617692334dfe7e5fa6201d64cc35b4288116): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L59), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L63)

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L13) `CDlgAniSelect::CDlgAniSelect(CWnd* pParent , DxSkinChar* pSkin )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.cpp#L25) `void CDlgAniSelect::DoDataExchange(CDataExchange* pDX)`
