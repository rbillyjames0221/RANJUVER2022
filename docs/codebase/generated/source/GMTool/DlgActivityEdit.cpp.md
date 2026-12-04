# RanSource/GMTool/DlgActivityEdit.cpp

Source: [RanSource/GMTool/DlgActivityEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp)

- Encoding: `utf-8-sig`; lines: 94
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L6) `DlgActivityEdit.h` — relative-exact: [RanSource/GMTool/DlgActivityEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L7) `DlgActivityList.h` — relative-exact: [RanSource/GMTool/DlgActivityList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityList.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L8) `GLActivity.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLActivity.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLActivity.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L10) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)

## Function list
- [L16–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L16-L21) `CDlgActivityEdit::CDlgActivityEdit(CWnd* pParent /*=NULL*/, SACTIVITY_CHAR_DATA* pData /*= NULL*/) : CDialog(CDlgActivityEdit::IDD, pParent) , m_pData(NULL)` → [`CDlgActivityEdit`](../../symbols/ac.md#sym-ac3001d9f0ecc6ff99c81a35982393382a1b32b5)
- [L23–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L23-L25) `CDlgActivityEdit::~CDlgActivityEdit()` → [`~CDlgActivityEdit`](../../symbols/20.md#sym-20191fb2bd5ced48ac3222a52eff5b64e195f8a5)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L27-L30) `void CDlgActivityEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L40–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L40-L48) `BOOL CDlgActivityEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L50–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L50-L57) `BOOL CDlgActivityEdit::DataDefault()` → [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501)
- [L59–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L59-L70) `BOOL CDlgActivityEdit::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L72–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L72-L80) `BOOL CDlgActivityEdit::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L82–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L82-L87) `void CDlgActivityEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L89-L92) `void CDlgActivityEdit::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)

### CDlgActivityEdit::CDlgActivityEdit — [L16–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L16-L21)

`CDlgActivityEdit::CDlgActivityEdit(CWnd* pParent /*=NULL*/, SACTIVITY_CHAR_DATA* pData /*= NULL*/) : CDialog(CDlgActivityEdit::IDD, pParent) , m_pData(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L20) **assignment_expression** `m_pData = pData`

### CDlgActivityEdit::~CDlgActivityEdit — [L23–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L23-L25)

`CDlgActivityEdit::~CDlgActivityEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgActivityEdit::DoDataExchange — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L27-L30)

`void CDlgActivityEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L29) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgActivityEdit::OnInitDialog — [L40–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L40-L48)

`BOOL CDlgActivityEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L42) **call_expression** `CDialog::OnInitDialog()`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L44) **call_expression** `DataDefault()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L45) **call_expression** `DataShow()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L47) **return_statement** `return TRUE;`

### CDlgActivityEdit::DataDefault — [L50–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L50-L57)

`BOOL CDlgActivityEdit::DataDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L52) **call_expression** `SetWin_Text( this, IDC_EDIT_ACTIVITY_NAME, "<string>" )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L53) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_NOW, 0 )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L54) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_MAX, 0 )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L56) **return_statement** `return TRUE;`

### CDlgActivityEdit::DataShow — [L59–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L59-L70)

`BOOL CDlgActivityEdit::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L61) **if_statement** `if ( !m_pData )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L61) **return_statement** `return FALSE;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L61) **unary_expression** `!m_pData`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L63) **call_expression** `GLActivity::GetInstance()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L63) **call_expression** `GLActivity::GetInstance().GetActivity( m_pData->dwActivityID )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L63) **init_declarator** `* pActivity = GLActivity::GetInstance().GetActivity( m_pData->dwActivityID )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64) **call_expression** `SetWin_Text( this, IDC_EDIT_ACTIVITY_NAME, _HLIB::cstringformat( "<string>", m_pData->dwActivityID, pActivity? pActivity->strActivityTitle.c_str() : "<string>" ).GetString() )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64) **call_expression** `_HLIB::cstringformat( "<string>", m_pData->dwActivityID, pActivity? pActivity->strActivityTitle.c_str() : "<string>" )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64) **call_expression** `_HLIB::cstringformat( "<string>", m_pData->dwActivityID, pActivity? pActivity->strActivityTitle.c_str() : "<string>" ).GetString()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64) **call_expression** `pActivity->strActivityTitle.c_str()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64) **conditional_expression** `pActivity? pActivity->strActivityTitle.c_str() : "<string>"`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L66) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_NOW, m_pData->dwProgressNow )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L67) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_MAX, m_pData->dwProgressMax )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L69) **return_statement** `return TRUE;`

### CDlgActivityEdit::DataSave — [L72–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L72-L80)

`BOOL CDlgActivityEdit::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L74) **if_statement** `if ( !m_pData )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L74) **return_statement** `return FALSE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L74) **unary_expression** `!m_pData`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L76) **assignment_expression** `m_pData->dwProgressNow = GetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_NOW )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L76) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_NOW )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L77) **assignment_expression** `m_pData->dwProgressMax = GetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_MAX )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L77) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ACTIVITY_PROGRESS_MAX )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L79) **return_statement** `return TRUE;`

### CDlgActivityEdit::OnBnClickedOk — [L82–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L82-L87)

`void CDlgActivityEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L84) **call_expression** `DataSave()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L84) **if_statement** `if ( !DataSave() )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L84) **return_statement** `return;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L84) **unary_expression** `!DataSave()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L86) **call_expression** `OnOK()`

### CDlgActivityEdit::OnBnClickedCancel — [L89–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L89-L92)

`void CDlgActivityEdit::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L91) **call_expression** `OnCancel()`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L14) **call_expression** `IMPLEMENT_DYNAMIC(CDlgActivityEdit, CDialog)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L33) **call_expression** `BEGIN_MESSAGE_MAP(CDlgActivityEdit, CDialog)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L34) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L35) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L36) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L33)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L44)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L84)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L45)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L29)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L36)
- [`GetActivity`](../../symbols/49.md#sym-495a59ce955f60b580c94ab55811285ef33d63c8): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L63)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L63)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L77)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L14)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L34), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L35)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L91)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L42)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L86)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L54), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L67)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L52), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L64)

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L16) `CDlgActivityEdit::CDlgActivityEdit(CWnd* pParent , SACTIVITY_CHAR_DATA* pData )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgActivityEdit.cpp#L27) `void CDlgActivityEdit::DoDataExchange(CDataExchange* pDX)`
