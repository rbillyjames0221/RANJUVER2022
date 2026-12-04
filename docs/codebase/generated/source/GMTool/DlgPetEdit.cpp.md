# RanSource/GMTool/DlgPetEdit.cpp

Source: [RanSource/GMTool/DlgPetEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp)

- Encoding: `utf-8-sig`; lines: 167
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L6) `DlgPetEdit.h` — relative-exact: [RanSource/GMTool/DlgPetEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L9) `Logic/GMToolOdbcBase.h` — relative-exact: [RanSource/GMTool/Logic/GMToolOdbcBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolOdbcBase.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L10) `PagePet.h` — relative-exact: [RanSource/GMTool/PagePet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PagePet.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L11) `GLPet.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLPet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPet.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L12) `PetEditTab.h` — relative-exact: [RanSource/GMTool/PetEditTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/PetEditTab.h)

## Function list
- [L18–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L18-L28) `CDlgPetEdit::CDlgPetEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgPetEdit::IDD, pParent) , m_pParentWnd(NULL) , m_nDialogID(-1) , m_dwPetCharID(0) , m_dwPetID(0) , m_strNAME("<string>") , m_pData( NULL )` → [`CDlgPetEdit`](../../symbols/42.md#sym-426b034f4eac455f8486d74f63271eef08e590cf)
- [L30–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L30-L39) `CDlgPetEdit::CDlgPetEdit(int nDialogID, DWORD dwPETCHARID, DWORD dwPETID, std::string strNAME, CWnd* pParent /*= NULL*/) : CDialog(CDlgPetEdit::IDD, pParent) , m_pParentWnd(pParent) , m_nDialogID(nDialogID) , m_dwPetCharID(dwPETCHARID) , m_dwPetID(dwPETID) , m_strNAME(strNAME) , m_pData( NULL )` → [`CDlgPetEdit`](../../symbols/42.md#sym-426b034f4eac455f8486d74f63271eef08e590cf)
- [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L41-L45) `CDlgPetEdit::~CDlgPetEdit()` → [`~CDlgPetEdit`](../../symbols/22.md#sym-224a0139cac7bce3babe1d3634b7ebffe1671126)
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L47-L50) `void CDlgPetEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L61–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L61-L97) `BOOL CDlgPetEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L99–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L99-L108) `void CDlgPetEdit::PostNcDestroy()` → [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2)
- [L110–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L110-L115) `void CDlgPetEdit::OnOK()` → [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d)
- [L117–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L117-L120) `void CDlgPetEdit::OnCancel()` → [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768)
- [L122–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L122-L127) `void CDlgPetEdit::OnBnClickedOk2()` → [`OnBnClickedOk2`](../../symbols/3e.md#sym-3e4ad03c427261b75bb965fff1f77ad751e991aa)
- [L129–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L129-L134) `void CDlgPetEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L136–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L136-L139) `void CDlgPetEdit::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)
- [L141–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L141-L167) `BOOL CDlgPetEdit::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)

### CDlgPetEdit::CDlgPetEdit — [L18–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L18-L28)

`CDlgPetEdit::CDlgPetEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgPetEdit::IDD, pParent) , m_pParentWnd(NULL) , m_nDialogID(-1) , m_dwPetCharID(0) , m_dwPetID(0) , m_strNAME("<string>") , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgPetEdit::CDlgPetEdit — [L30–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L30-L39)

`CDlgPetEdit::CDlgPetEdit(int nDialogID, DWORD dwPETCHARID, DWORD dwPETID, std::string strNAME, CWnd* pParent /*= NULL*/) : CDialog(CDlgPetEdit::IDD, pParent) , m_pParentWnd(pParent) , m_nDialogID(nDialogID) , m_dwPetCharID(dwPETCHARID) , m_dwPetID(dwPETID) , m_strNAME(strNAME) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgPetEdit::~CDlgPetEdit — [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L41-L45)

`CDlgPetEdit::~CDlgPetEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L43) **call_expression** `SAFE_DELETE( m_pSheetTab )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L44) **call_expression** `SAFE_DELETE( m_pData )`

### CDlgPetEdit::DoDataExchange — [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L47-L50)

`void CDlgPetEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L49) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgPetEdit::OnInitDialog — [L61–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L61-L97)

`BOOL CDlgPetEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L63) **call_expression** `CDialog::OnInitDialog()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L65) **assignment_expression** `m_pData = new GLPET()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L65) **new_expression** `new GLPET()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L67) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L67) **call_expression** `CGMToolOdbcBase::GetInstance()->PetDataGet( m_dwPetID, m_dwPetCharID, m_pData )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L67) **init_declarator** `nRETURN = CGMToolOdbcBase::GetInstance()->PetDataGet( m_dwPetID, m_dwPetCharID, m_pData )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L68) **binary_expression** `nRETURN != DB_OK`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L68) **if_statement** `if ( nRETURN != DB_OK )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L69) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", m_dwPetID, m_dwPetCharID, m_strNAME.c_str() )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L69) **call_expression** `GetSafeHwnd()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L69) **call_expression** `m_strNAME.c_str()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L70) **return_statement** `return TRUE;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L75) **assignment_expression** `pWnd = GetDlgItem ( IDC_STATIC_TOOL_PETEDIT )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L75) **call_expression** `GetDlgItem ( IDC_STATIC_TOOL_PETEDIT )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L76) **call_expression** `pWnd->GetWindowRect ( SheetRect )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L77) **call_expression** `ScreenToClient ( &SheetRect )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L78) **init_declarator** `logfont = {0}`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L80) **call_expression** `GetFont()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L80) **init_declarator** `* pFont = GetFont()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L81) **call_expression** `pFont->GetLogFont( &logfont )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L81) **if_statement** `if ( pFont )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L83) **assignment_expression** `m_pSheetTab = new CPetEditTab ( m_pData, SheetRect, logfont, this )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L83) **new_expression** `new CPetEditTab ( m_pData, SheetRect, logfont, this )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L84) **binary_expression** `WS_CHILD\|WS_VISIBLE`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L84) **binary_expression** `WS_CHILD\|WS_VISIBLE\|WS_TABSTOP`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L84) **call_expression** `m_pSheetTab->Create( this, WS_CHILD\|WS_VISIBLE\|WS_TABSTOP, 0 )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L85) **call_expression** `m_pSheetTab->ModifyStyleEx (0, WS_EX_CONTROLPARENT)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L86) **call_expression** `m_pSheetTab->InitPages()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L88) **call_expression** `SetWin_Num_int( this, IDC_PETEDIT_EDIT_PETCHANUM, m_dwPetCharID )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L89) **call_expression** `SetWin_Num_int( this, IDC_PETEDIT_EDIT_PETNUM, m_dwPetID )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L90) **call_expression** `SetWin_Text( this, IDC_PETEDIT_EDIT_PETNAME, m_strNAME.c_str() )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L90) **call_expression** `m_strNAME.c_str()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L93) **call_expression** `m_strNAME.c_str()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L93) **call_expression** `strWindowText.Format( "<string>", m_dwPetID, m_strNAME.c_str() )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L94) **call_expression** `SetWindowText( strWindowText.GetString() )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L94) **call_expression** `strWindowText.GetString()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L96) **return_statement** `return TRUE;`

### CDlgPetEdit::PostNcDestroy — [L99–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L99-L108)

`void CDlgPetEdit::PostNcDestroy()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L101) **call_expression** `CDialog::PostNcDestroy()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L103) **if_statement** `if ( m_pParentWnd )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L104) **call_expression** `((CPagePet*)m_pParentWnd)->DialogDeleteID(m_nDialogID)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L104) **cast_expression** `(CPagePet*)m_pParentWnd`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L107) **delete_expression** `delete this`

### CDlgPetEdit::OnOK — [L110–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L110-L115)

`void CDlgPetEdit::OnOK()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L112) **call_expression** `UpdateData(true)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L112) **if_statement** `if(UpdateData(true))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L113) **call_expression** `DestroyWindow()`

### CDlgPetEdit::OnCancel — [L117–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L117-L120)

`void CDlgPetEdit::OnCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L119) **call_expression** `DestroyWindow()`

### CDlgPetEdit::OnBnClickedOk2 — [L122–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L122-L127)

`void CDlgPetEdit::OnBnClickedOk2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L124) **call_expression** `DataSave()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L124) **if_statement** `if ( DataSave())`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L125) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L125) **call_expression** `GetSafeHwnd()`

### CDlgPetEdit::OnBnClickedOk — [L129–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L129-L134)

`void CDlgPetEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L131) **call_expression** `DataSave()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L131) **if_statement** `if ( DataSave())`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L132) **call_expression** `OnOK()`

### CDlgPetEdit::OnBnClickedCancel — [L136–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L136-L139)

`void CDlgPetEdit::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L138) **call_expression** `OnCancel()`

### CDlgPetEdit::DataSave — [L141–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L141-L167)

`BOOL CDlgPetEdit::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L143) **if_statement** `if ( !m_pData )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L143) **unary_expression** `!m_pData`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L144) **return_statement** `return FALSE;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L147) **if_statement** `if ( m_pSheetTab )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L148) **call_expression** `m_pSheetTab->SaveInfo()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L148) **if_statement** `if ( !m_pSheetTab->SaveInfo() )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L148) **unary_expression** `!m_pSheetTab->SaveInfo()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L149) **return_statement** `return FALSE;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L152) **init_declarator** `bONLINE = FALSE`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L153) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L153) **call_expression** `CGMToolOdbcBase::GetInstance()->CharOnlineCheck( m_dwPetCharID, bONLINE )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L154) **if_statement** `if ( bONLINE )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", m_dwPetCharID, m_dwPetID, m_strNAME.c_str() ) != IDYES`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", m_dwPetCharID, m_dwPetID, m_strNAME.c_str() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155) **call_expression** `GetSafeHwnd()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155) **call_expression** `m_strNAME.c_str()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", m_dwPetCharID, m_dwPetID, m_strNAME.c_str() ) != IDYES )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L156) **return_statement** `return FALSE;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L160) **call_expression** `CGMToolOdbcBase::GetInstance()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L160) **call_expression** `CGMToolOdbcBase::GetInstance()->PetDataSave( m_pData )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L160) **init_declarator** `nRETURN = CGMToolOdbcBase::GetInstance()->PetDataSave( m_pData )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L161) **binary_expression** `nRETURN != DB_OK`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L161) **if_statement** `if( nRETURN != DB_OK )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L162) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", m_dwPetCharID, m_dwPetID, m_strNAME.c_str() )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L162) **call_expression** `GetSafeHwnd()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L162) **call_expression** `m_strNAME.c_str()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L163) **return_statement** `return FALSE;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L166) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L16) **call_expression** `IMPLEMENT_DYNAMIC(CDlgPetEdit, CDialog)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L53) **call_expression** `BEGIN_MESSAGE_MAP(CDlgPetEdit, CDialog)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L54) **call_expression** `ON_BN_CLICKED(IDOK2, OnBnClickedOk2)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L55) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L56) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L57) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L53)
- [`CharOnlineCheck`](../../symbols/ce.md#sym-ce80b79bdd4fffb993adcac60608cd909026887a): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L153)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L84)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L124), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L131)
- [`DestroyWindow`](../../symbols/8c.md#sym-8c13ab8d1e1e9cb414fd9695011b4351ec1ad441): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L113), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L119)
- [`DialogDeleteID`](../../symbols/6b.md#sym-6b6e55c23f80862333c893acbbc004b49bbe72d9): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L104)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L49)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L57)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L93)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L75)
- [`GetFont`](../../symbols/f7.md#sym-f72117eec344dfccd4347350f62ee308b21c1630): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L80)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L67), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L153), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L160)
- [`GetLogFont`](../../symbols/b8.md#sym-b8d821b4370e0a0d75b0b5b934144b9f1e0e0276): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L81)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L69), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L125), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L162)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L94)
- [`GetWindowRect`](../../symbols/38.md#sym-3851c543b6c0d0d098e6529865ed42cdb49ef3ae): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L76)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L16)
- [`InitPages`](../../symbols/23.md#sym-23088dfa4bbcc9eef9105b99592e6ded5ee38ad9): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L86)
- [`ModifyStyleEx`](../../symbols/44.md#sym-44b5a1a7af274817f059f26ea3ea6ba29d94a5b8): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L85)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L69), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L125), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L162)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L56)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L138)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L63)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L132)
- [`PetDataGet`](../../symbols/4f.md#sym-4f52a22a35481b58bc31369dade23d3ca6e91f72): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L67)
- [`PetDataSave`](../../symbols/44.md#sym-446b88547080800ef2725d2ee549970ce5e03e49): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L160)
- [`PostNcDestroy`](../../symbols/3f.md#sym-3f7af86059dba3531d827bf3f8832759035d26f2): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L101)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L44)
- [`SaveInfo`](../../symbols/4d.md#sym-4d956374d7e2fa37f6dbe912f8f79c65a98b7660): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L148)
- [`ScreenToClient`](../../symbols/c8.md#sym-c877fea9c93bd11e62daf11f622f5b3c3e93b7a6): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L77)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L89)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L90)
- [`SetWindowText`](../../symbols/20.md#sym-207e720194a279bde6daaf9a65fffc4fe0aa6eda): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L94)
- [`UpdateData`](../../symbols/f0.md#sym-f04017512076a443613226bde3706aaf12b80c17): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L112)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L69), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L90), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L93), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L155), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L162)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L18) `CDlgPetEdit::CDlgPetEdit(CWnd* pParent )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L21) `, m_nDialogID(-1)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L30) `CDlgPetEdit::CDlgPetEdit(int nDialogID, DWORD dwPETCHARID, DWORD dwPETID, std::string strNAME, CWnd* pParent )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L47) `void CDlgPetEdit::DoDataExchange(CDataExchange* pDX)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPetEdit.cpp#L74) `CWnd *pWnd;`
