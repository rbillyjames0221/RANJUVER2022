# RanSource/EditorQuest/DlgInput.cpp

Source: [RanSource/EditorQuest/DlgInput.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp)

- Encoding: `utf-8-sig`; lines: 102
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/EditorQuest/EditorQuest.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L5) `EditorQuest.h` — relative-exact: [RanSource/EditorQuest/EditorQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/EditorQuest.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L6) `DlgInput.h` — relative-exact: [RanSource/EditorQuest/DlgInput.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L8) `GLQuestMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuestMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L9) `GLQuest.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L10) `cctype` — external/unresolved

## Function list
- [L17–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L17-L22) `CDlgInput::CDlgInput(CWnd* pParent /*=NULL*/) : CDialog(CDlgInput::IDD, pParent) , m_nNEWID(0)` → [`CDlgInput`](../../symbols/f6.md#sym-f66557e7c28cf3ca8775218f60e0bdc9fce47ecd)
- [L24–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L24-L26) `CDlgInput::~CDlgInput()` → [`~CDlgInput`](../../symbols/17.md#sym-1768c12a98a2f36fe7805aa4d1ba53e467dfa687)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L28-L31) `void CDlgInput::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L42–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L42-L50) `BOOL CDlgInput::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L52–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L52-L56) `void CDlgInput::OnBnClickedButtonCreateId()` → [`OnBnClickedButtonCreateId`](../../symbols/a8.md#sym-a8ce287dcd53a94032a41f82b6b5aa3e54fc9808)
- [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L58-L63) `void CDlgInput::OnBnClickedButtonCreateName()` → [`OnBnClickedButtonCreateName`](../../symbols/1b.md#sym-1bcf7bf6a567c3a2f6ad0eb7407d26f7dbb53bc1)
- [L65–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L65-L101) `void CDlgInput::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)

### CDlgInput::CDlgInput — [L17–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L17-L22)

`CDlgInput::CDlgInput(CWnd* pParent /*=NULL*/) : CDialog(CDlgInput::IDD, pParent) , m_nNEWID(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L21) **assignment_expression** `m_strNEWNAME = "<string>"`

### CDlgInput::~CDlgInput — [L24–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L24-L26)

`CDlgInput::~CDlgInput()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgInput::DoDataExchange — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L28-L31)

`void CDlgInput::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L30) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgInput::OnInitDialog — [L42–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L42-L50)

`BOOL CDlgInput::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L44) **call_expression** `CDialog::OnInitDialog()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L46) **call_expression** `OnBnClickedButtonCreateId()`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L47) **call_expression** `OnBnClickedButtonCreateName()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L49) **return_statement** `return TRUE;`

### CDlgInput::OnBnClickedButtonCreateId — [L52–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L52-L56)

`void CDlgInput::OnBnClickedButtonCreateId()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L54) **assignment_expression** `m_nNEWID = GLQuestMan::GetInstance().MakeNewQNID()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L54) **call_expression** `GLQuestMan::GetInstance()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L54) **call_expression** `GLQuestMan::GetInstance().MakeNewQNID()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L55) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ID, m_nNEWID )`

### CDlgInput::OnBnClickedButtonCreateName — [L58–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L58-L63)

`void CDlgInput::OnBnClickedButtonCreateName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L60) **assignment_expression** `m_nNEWID = GetWin_Num_int( this, IDC_EDIT_ID )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L60) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ID )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L61) **call_expression** `m_strNEWNAME.Format( "<string>", m_nNEWID )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L62) **call_expression** `SetWin_Text( this, IDC_EDIT_NAME, m_strNEWNAME )`

### CDlgInput::OnBnClickedOk — [L65–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L65-L101)

`void CDlgInput::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L67) **assignment_expression** `m_nNEWID = GetWin_Num_int( this, IDC_EDIT_ID )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L67) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ID )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L68) **assignment_expression** `m_strNEWNAME = GetWin_Text( this, IDC_EDIT_NAME )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L68) **call_expression** `GetWin_Text( this, IDC_EDIT_NAME )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L70) **call_expression** `GLQuestMan::GetInstance()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L70) **call_expression** `GLQuestMan::GetInstance().Find( m_nNEWID )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L70) **init_declarator** `* pQuest = GLQuestMan::GetInstance().Find( m_nNEWID )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L71) **if_statement** `if ( pQuest )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L73) **call_expression** `MessageBox ( "<string>" )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L74) **return_statement** `return;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L77) **binary_expression** `m_strNEWNAME.GetLength() <= 0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L77) **call_expression** `m_strNEWNAME.GetLength()`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L77) **if_statement** `if ( m_strNEWNAME.GetLength() <= 0 )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L79) **call_expression** `MessageBox ( "<string>" )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L80) **return_statement** `return;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L83) **binary_expression** `m_nNEWID >= MAXWORD`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L83) **if_statement** `if ( m_nNEWID >= MAXWORD )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L85) **call_expression** `MessageBox ( "<string>" )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L86) **return_statement** `return;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L89) **call_expression** `m_strNEWNAME.GetString()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L89) **init_declarator** `strFILENAME = m_strNEWNAME.GetString()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L90) **call_expression** `std::transform ( strFILENAME.begin(), strFILENAME.end(), strFILENAME.begin(), std::tolower )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L90) **call_expression** `strFILENAME.begin()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L90) **call_expression** `strFILENAME.end()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L92) **call_expression** `sQUEST.LOAD( strFILENAME.c_str() )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L92) **call_expression** `strFILENAME.c_str()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L92) **init_declarator** `bLOAD = sQUEST.LOAD( strFILENAME.c_str() )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L93) **if_statement** `if ( bLOAD )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L95) **call_expression** `MessageBox ( "<string>" )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L96) **return_statement** `return;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L100) **call_expression** `OnOK()`

## Global, member initializer and inline expression evidence
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L15) **call_expression** `IMPLEMENT_DYNAMIC(CDlgInput, CDialog)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L34) **call_expression** `BEGIN_MESSAGE_MAP(CDlgInput, CDialog)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L35) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CREATE_ID, OnBnClickedButtonCreateId)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L36) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CREATE_NAME, OnBnClickedButtonCreateName)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L37) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L38) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L34)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L30)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L38)
- [`Find`](../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L70)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L61)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L54), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L70)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L77)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L89)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L60), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L67)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L68)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L15)
- [`LOAD`](../../symbols/97.md#sym-97eb8c80f7fd9d9f6120c3bffd79e5e23e575196): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L92)
- [`MakeNewQNID`](../../symbols/3a.md#sym-3a2ffedcc246d17581e46ea6480319e4770c607a): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L54)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L73), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L79), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L85), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L95)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L35), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L36), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L37)
- [`OnBnClickedButtonCreateId`](../../symbols/a8.md#sym-a8ce287dcd53a94032a41f82b6b5aa3e54fc9808): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L46)
- [`OnBnClickedButtonCreateName`](../../symbols/1b.md#sym-1bcf7bf6a567c3a2f6ad0eb7407d26f7dbb53bc1): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L47)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L44)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L100)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L55)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L62)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L90)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L92)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L90)
- [`transform`](../../symbols/dd.md#sym-dd8ce13ad1ba5d660b1c242d9f2cb063a8429155): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L90)

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L17) `CDlgInput::CDlgInput(CWnd* pParent )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/DlgInput.cpp#L28) `void CDlgInput::DoDataExchange(CDataExchange* pDX)`
