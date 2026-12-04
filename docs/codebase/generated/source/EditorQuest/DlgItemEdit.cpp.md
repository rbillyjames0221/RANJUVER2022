# RanSource/EditorQuest/DlgItemEdit.cpp

Source: [RanSource/EditorQuest/DlgItemEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp)

- Encoding: `utf-8-sig`; lines: 80
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/EditorQuest/EditorQuest.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L5) `EditorQuest.h` — relative-exact: [RanSource/EditorQuest/EditorQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L6) `DlgItemEdit.h` — relative-exact: [RanSource/EditorQuest/DlgItemEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L8) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)

## Function list
- [L14–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L14-L18) `CDlgItemEdit::CDlgItemEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgItemEdit::IDD, pParent)` → [`CDlgItemEdit`](../../symbols/05.md#sym-05e4817645a452e7ee2f0212281ae7de946772e1)
- [L20–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L20-L22) `CDlgItemEdit::~CDlgItemEdit()` → [`~CDlgItemEdit`](../../symbols/3d.md#sym-3d4997cbbf50672217e074bbfe327e47584bbd62)
- [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L24-L27) `void CDlgItemEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L37–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L37-L60) `BOOL CDlgItemEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L62–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L62-L74) `void CDlgItemEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L76–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L76-L80) `void CDlgItemEdit::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)

### CDlgItemEdit::CDlgItemEdit — [L14–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L14-L18)

`CDlgItemEdit::CDlgItemEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgItemEdit::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgItemEdit::~CDlgItemEdit — [L20–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L20-L22)

`CDlgItemEdit::~CDlgItemEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgItemEdit::DoDataExchange — [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L24-L27)

`void CDlgItemEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L26) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgItemEdit::OnInitDialog — [L37–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L37-L60)

`BOOL CDlgItemEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L39) **call_expression** `CDialog::OnInitDialog()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L41) **call_expression** `GLItemMan::GetInstance()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L41) **call_expression** `GLItemMan::GetInstance().GetItem ( m_sITEMCUSTOM.sNativeID )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L41) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( m_sITEMCUSTOM.sNativeID )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L42) **if_statement** `if ( !pITEM )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L42) **return_statement** `return TRUE;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L42) **unary_expression** `!pITEM`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L44) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_MID, m_sITEMCUSTOM.sNativeID.wMainID )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L45) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_SID, m_sITEMCUSTOM.sNativeID.wSubID )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L46) **call_expression** `SetWin_Text ( this, IDC_EDIT_NAME, pITEM->GetName() )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L46) **call_expression** `pITEM->GetName()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L48) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_DAMAGE, m_sITEMCUSTOM.cDAMAGE )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L49) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_DEFENSE, m_sITEMCUSTOM.cDEFENSE )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L51) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_ELECTRIC, m_sITEMCUSTOM.cRESIST_ELEC )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L52) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_FIRE, m_sITEMCUSTOM.cRESIST_FIRE )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L53) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_ICE, m_sITEMCUSTOM.cRESIST_ICE )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L54) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_POISON, m_sITEMCUSTOM.cRESIST_POISON )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L55) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_SPIRIT, m_sITEMCUSTOM.cRESIST_SPIRIT )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L57) **call_expression** `SetWin_Num_int ( this, IDC_EDIT_TURNNUM, m_sITEMCUSTOM.wTurnNum )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L59) **return_statement** `return TRUE;`

### CDlgItemEdit::OnBnClickedOk — [L62–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L62-L74)

`void CDlgItemEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L64) **assignment_expression** `m_sITEMCUSTOM.cDAMAGE = GetWin_Num_int ( this, IDC_EDIT_DAMAGE )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L64) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_DAMAGE )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L65) **assignment_expression** `m_sITEMCUSTOM.cDEFENSE = GetWin_Num_int ( this, IDC_EDIT_DEFENSE )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L65) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_DEFENSE )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L66) **assignment_expression** `m_sITEMCUSTOM.cRESIST_ELEC = GetWin_Num_int ( this, IDC_EDIT_ELECTRIC )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L66) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_ELECTRIC )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L67) **assignment_expression** `m_sITEMCUSTOM.cRESIST_FIRE = GetWin_Num_int ( this, IDC_EDIT_FIRE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L67) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_FIRE )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L68) **assignment_expression** `m_sITEMCUSTOM.cRESIST_ICE = GetWin_Num_int ( this, IDC_EDIT_ICE )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L68) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_ICE )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L69) **assignment_expression** `m_sITEMCUSTOM.cRESIST_POISON = GetWin_Num_int ( this, IDC_EDIT_POISON )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L69) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_POISON )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L70) **assignment_expression** `m_sITEMCUSTOM.cRESIST_SPIRIT = GetWin_Num_int ( this, IDC_EDIT_SPIRIT )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L70) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_SPIRIT )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L71) **assignment_expression** `m_sITEMCUSTOM.wTurnNum = GetWin_Num_int ( this, IDC_EDIT_TURNNUM )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L71) **call_expression** `GetWin_Num_int ( this, IDC_EDIT_TURNNUM )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L73) **call_expression** `OnOK()`

### CDlgItemEdit::OnBnClickedCancel — [L76–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L76-L80)

`void CDlgItemEdit::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L79) **call_expression** `OnCancel()`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L12) **call_expression** `IMPLEMENT_DYNAMIC(CDlgItemEdit, CDialog)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L30) **call_expression** `BEGIN_MESSAGE_MAP(CDlgItemEdit, CDialog)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L31) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L32) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L33) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L30)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L26)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L33)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L41)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L41)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L46)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L71)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L12)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L31), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L32)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L79)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L39)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L73)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L45), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L49), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L55), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L57)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L46)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L14) `CDlgItemEdit::CDlgItemEdit(CWnd* pParent )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgItemEdit.cpp#L24) `void CDlgItemEdit::DoDataExchange(CDataExchange* pDX)`
